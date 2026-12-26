```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.84
citations_total: 128
citations_revalidated: 128
citations_dropped: 3
citations_inferred: 0
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

> **Citation budget: sampled mode**
> - `citations_revalidated: 128` (the validator was asked to re-read every citation, so the sample is the whole set).
> - `citations_dropped: 3` (the source line for the passphrase form in M1, the origin of the traced cases in M2, and the placing of one fault-finding point; all three sentences were corrected before publication).
> - `citations_dropped_extrapolated: 3`.
>
> The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined; the extrapolation is what it would have found if the budget had permitted a full re-Read.

## In plain words

Background: This is the review of the second plan for issue 1930 (the handoff secret cleaner leaves six common secret forms in the text). The first plan failed its review and was rebuilt once; this is the rebuilt plan. Two reviewers on different models read it against its source, a debate merged their cards, and a separate check re-read the cited lines. The plan is `.dev/tasks/to-do/TASK-WF-issueSummaryRege-20261226-110426/TASK-WF-issueSummaryRege-20261226-110426.md` ("plan"); its source is `source.md` in the same folder ("source").
What each answer does: No answer needed. The plan fails this review. The planning step that asked for the review repairs the six blocking findings on a copy of the plan, using the repair text in this report, and the repaired plan is reviewed again before anyone is asked to approve it.
Risks: The repair text below was run in memory by the review orchestrator, not by an independent party, and only the tests that exist today were run with it; the tests the plan adds do not exist yet. A pattern of this kind always leaves some values in the text: the five limits that remain are listed in the repair text and must be accepted by whoever approves the plan. Reviewer 2 was asked for on one model and served by another, so the reviewers' independence is not proven.

## Verdict

FAIL. Six blocking findings (M1 to M6) and one Note (M7). No Medium finding. The plan must not run as written: its pattern leaves secret values in the text in three ways, is slow on one kind of long line, and states a marker rule that is not true.

"Observed" below means the review orchestrator ran the pattern in memory with random values; the records are `artifacts/pattern-check.md` (the planned pattern), `artifacts/timing-check.md` and `artifacts/pattern-check-3.md` (the repair) in this review folder. No repository file was changed.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | "Fix the shared handoff text cleaner so it removes values in `api_key = "value"`, `"api_key": "value"`, `AWS_SECRET_ACCESS_KEY=value`, `secret=value`, `passphrase=value` and `token: "value"`." | source.md:31 | matched Task 4 (0.615) |
| INF-002 | "Cover password, passwd, pwd, token, api-key and apikey, both separators, quoted and unquoted names or values, spacing and prefixed names, while keeping existing placeholders and ordinary prose intact." | source.md:31 | no match by the word-overlap rule (0.571) |
| INF-003 | "Add tests that demonstrate the failures before the fix, then check every caller, including command output and the evaluation runner." | source.md:31 | matched Task 3 (0.667) |
| INF-004 | "Do not scan previously saved handoffs or add an outside secret scanner." | source.md:31 | no match by the word-overlap rule (0.5) |
| INF-005 | "Add failing-first cases for all six reported secret forms and the requested names, separators, quoting, spaces and prefixes; cover preserved placeholders and ordinary prose." | source.md:20 | no match by the word-overlap rule (0.579) |
| INF-006 | "Extend handoff assignment removal while retaining per-match placeholder checks and boundaries; assume the fix can stay in the handoff wrapper without changing shared audit scanner rules or the candidate filter." | source.md:21 | no match by the word-overlap rule (0.227) |
| INF-007 | "Check every listed caller for effects and add command and evaluation runner regression cases; assume caller interfaces remain unchanged and existing test files can cover the affected behavior." | source.md:22 | no match by the word-overlap rule (0.571) |
| INF-008 | "Run the focused safety and caller checks, full test suite, lint and sync verification; exclude scanning saved handoffs and adding an outside scanner." | source.md:23 | no match by the word-overlap rule (0.389) |
| INF-009 | "The new plan must say how the fixture line and every new test line pass the guard." | source.md:111 | matched Task 1 (0.8) |
| INF-010 | "The marker must never count as a value." | source.md:112 | matched Task 4 (0.6) |
| INF-011 | "The new plan must name its repair, apply it to every raw-text site (`handoff_cmd.py:577-580`, `eval/runner.py:299-301`, `intake.py:378-381`) or say why not, and test it at the reply check itself, paired with M2: a reply with a secret name and a quoted marker is accepted, the same reply with a generated value is refused." | source.md:113 | matched Task 3 (0.611) |
| INF-012 | "The new plan must state the rule that separates a short secret from an ordinary word after a colon, and test both sides of it." | source.md:114 | matched Task 1 (0.786) |
| INF-013 | "The test that asserts no handoff brief trips the secret scan is `tests/skills/test_handoff_protocol_skill.py:489-492`; the task that edits the briefs must run it." | source.md:115 | matched Task 4 (0.778) |
| INF-014 | "The new plan needs a full run on unchanged code and a full run after the change, plus lint and the sync check." | source.md:116 | matched Task 3 (0.692) |
| INF-015 | "The new plan must either widen the key word list or record structured JSON as out of scope with the reason, for each of the two sites." | source.md:117 | matched Task 1 (0.667) |
| INF-016 | "The wording follows from the M4 rule and must cover every shape the scan refuses." | source.md:121 | no match by the word-overlap rule (0.444) |
| INF-017 | "It needs string content that comes close to a match." | source.md:122 | matched Task 3 (0.667) |
| INF-018 | "The new plan must state its decision." | source.md:123 | matched Task 1 (0.8) |
| INF-019 | "The rule must not remove ordinary settings of that kind, and a test must pin it." | source.md:124 | matched Task 1 (0.625) |
| INF-020 | "The new plan must state what the edit means for a frozen study, not only for the policy hash." | source.md:125 | no match by the word-overlap rule (0.583) |
| INF-021 | "The new plan must state it so that only one reading is possible." | source.md:129 | matched Task 1 (0.75) |
| INF-022 | "The new plan must rest on one confirming run of its pattern over the reported forms and the prose cases, and one timing check on a long line." | source.md:130 | matched Task 1 (0.688) |
| INF-023 | "A new test line that holds a quoted placeholder of exactly 8 characters can trip the guard test of M1." | source.md:131 | matched Task 1 (0.769) |

Parsed requirements: 5 of 5 mapped to a task (REQ-1930001 to REQ-1930005). Over parsed and inferred rows together: 20 of 28 (0.7143). The eight unmatched rows fail the word-overlap rule only, which reads the tasks and not the plan's Constraints section; by reading, each is met by a named plan line (`artifacts/coverage-matrix.yaml`, closing note), except INF-016 (the brief wording), which is finding M6.

## Deviations

Source of every finding: the merged card `.dev/reflect/pre-issueSummaryRege-20261226111055/adversarial/merged-reviewer-card.md`. "plan:N" is line N of the plan; "source:N" is line N of `source.md`. In pre mode a deviation is a place where the plan departs from its source or from the code it names. The text that repairs each finding is in the section "Repair text".

### M1. Blocking (Missing, also Safety): a quoted value that holds the other quote character stays

- **Location:** plan:24, plan:83, plan:90
- **Evidence:** plan:24 decides "a quoted value counts from 8 characters after either separator". The quoted shape of plan:83 allows neither quote character inside the value and accepts a closing quote of the other kind. Observed: `passphrase = "it's a long passphrase here"` comes back unchanged with no hit, and `secret: "correct horse's battery"` loses only the part before the apostrophe. The variation test of plan:51 uses only letters and digits, so it passes all the same.
- **Consequence:** A secret in quotes that holds an apostrophe stays in saved or shown text, in whole or in part; in the second case a marker suggests it was removed. `passphrase` is one of the six reported forms (source:31).
- **Reviewer label:** MAJOR (reviewer 1, F1).

### M2. Blocking (Missing, also Safety): an unquoted value stays when a bracket, a backtick or another sign stands next to it

- **Location:** plan:83, plan:91
- **Evidence:** plan:91 requires white space, a quote, a comma, a semicolon, a backslash or the end of the text after an unquoted value. Observed on the planned pattern: `connect(secret=abc12345xyz)`, `{token: abc12345xyz}` and a backticked `token: abc12345def` come back unchanged. The same family, traced on the planned pattern by the debate's fault-finding round and not run: a value wrapped in backticks and a name in backticks or in bold are not matched, and a value that holds `,` or `\` after 8 or more characters keeps its tail.
- **Consequence:** Secrets written in code or Markdown form, the usual form of handoff text, stay in the text. plan:91 gives `get_token()` as the reason; keeping that text only needs a rule for a call, not a rule about what follows a value.
- **Reviewer label:** MAJOR (reviewer 1, F2); widened by the debate's fault-finding round (INV-001, INV-002, INV-004).

### M3. Blocking (Missing, also Safety): after a colon an unquoted value with a sign such as `!` or `&` stays

- **Location:** plan:24, plan:92
- **Evidence:** plan:24 allows only letters, digits and `_ - . / + =` in an unquoted value after a colon. Observed: `secret: S3cr3t!Passw0rd` and `passphrase: Tr0ub4dor&3xyz` come back unchanged, while the same value after `=` is removed. source:65 asks for removal "using either `=` or `:`". The "known limit" of plan:24 names only short values without a digit.
- **Consequence:** A typical strong password after a colon stays in the text for the names other than `password`, `passwd` and `pwd`, and no planned test would show it.
- **Reviewer label:** MAJOR (reviewer 1, F3).

### M4. Blocking (Decision): the planned pattern is slow on a line of repeated names, and the timing test does not hold such a line

- **Location:** plan:60, plan:83, plan:97
- **Evidence:** Observed (`artifacts/timing-check.md`): the unquoted shape after `=` of plan:83 takes 5.292 seconds on a 40,000-character line of `pwd=` repeated and closed by `(`, and the time grows with the square of the length. plan:60 sets the bound "under 5 seconds" at 200,000 characters and tests three other kinds of line. The skip rule of plan:97 compares each match with every span found so far, which is a second source of slow runs on a line with thousands of matches. source:130 asks for a timing check on a long line.
- **Consequence:** The plan's own bound is broken by its own pattern, and the planned test cannot show it. Correcting this changes the pattern text, the test of plan:60 and the wording of plan:97.
- **Reviewer label:** MAJOR (reviewer 2, F1); MAJOR, graded Medium (reviewer 1, F4), raised in the debate.

### M5. Blocking (Decision): the JSON reply test is not a pair and can pass for the wrong reason

- **Location:** plan:135, plan:145
- **Evidence:** source:113 asks that "a reply with a secret name and a quoted marker is accepted, the same reply with a generated value is refused", tested at the reply check. plan:135 uses `api_key = ` for the refused case and `token: ` for the marker case, and asserts only that the marker case "does not get `scan_hit`". A second, different reply under the same attempt number is answered `identity_conflict` before the result of the scan is used (`src/superclaude/cli/review/handoff_cmd.py:1218-1225`), and a settled chunk is answered `chunk_settled` before the hit is read (`src/superclaude/cli/review/handoff_cmd.py:933-934`, `:943-944`). In both cases the assertion holds whatever the pattern does. plan:145 claims "accepted" and "in the same place".
- **Consequence:** The test that the source names can pass with a broken marker rule. Correcting plan:135 changes what an acceptance check asserts.
- **Reviewer label:** MAJOR (reviewer 2, F2).

### M6. Blocking (Decision): the marker rule is stated wrongly in three places, and the pattern skips a real value after a marker

- **Location:** plan:25, plan:83, plan:164, plan:172
- **Evidence:** plan:25 ends "A reply that keeps a marker after one of these names is not refused by the new pattern", and plan:164 dictates for three model briefs "After a name other than `password`, `passwd` and `pwd`, a `[REDACTED]` marker is not refused"; plan:172 makes that sentence an acceptance check. Observed: `token: "Bearer [REDACTED]"` and `token: " [REDACTED]"` each give a `secret_assignment` hit, because plan:83 exempts only a quoted value that starts with `[REDACTED`. For the same reason a real value written after a marker in the same quotes is not matched (traced). source:112 says "The marker must never count as a value"; source:121 requires the brief wording to cover every shape the scan refuses. The cleaner has a second marker, `[REDACTED: unscannable]` (`src/superclaude/cli/review/handoff/safety.py:27`), which a repair must keep exempt.
- **Consequence:** A model that follows the brief can have its whole reply refused, and a false sentence would be written into three briefs and checked as correct.
- **Reviewer label:** MAJOR, graded Medium (reviewer 1, F5), raised to blocking by both advocates in the debate; widened by the fault-finding round (INV-003).

### M7. Note: one requirement line is missing from the review's own coverage record

- **Location:** source:75
- **Evidence:** source:75 (a change outside the suggested file list is recorded with the file and the reason) is in neither the labelled nor the inferred rows of `artifacts/coverage-matrix.yaml`. The plan meets it at plan:46 and plan:141.
- **Consequence:** None for the plan. The coverage numbers above are slightly too kind.
- **Reviewer label:** MINOR (reviewer 2, F3).

## Findings block

```findings-v2
{"id":"M1","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"The planned quoted shape bans both quote characters inside a value and accepts a mismatched close, so a quoted value holding the other quote character stays in the text or keeps its tail.","refs":["REQ-1930001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryRege-20261226-110426/TASK-WF-issueSummaryRege-20261226-110426.md","line_start":24,"line_end":24},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryRege-20261226-110426/TASK-WF-issueSummaryRege-20261226-110426.md","line_start":83,"line_end":83},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryRege-20261226-110426/TASK-WF-issueSummaryRege-20261226-110426.md","line_start":90,"line_end":90},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummaryRege-20261226-110426/source.md","line_start":65,"line_end":65}]}
{"id":"M2","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Brackets, backticks, bold marks or a comma or backslash around or inside an unquoted value can leave the value or its tail in the text.","refs":["REQ-1930001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryRege-20261226-110426/TASK-WF-issueSummaryRege-20261226-110426.md","line_start":83,"line_end":83},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryRege-20261226-110426/TASK-WF-issueSummaryRege-20261226-110426.md","line_start":91,"line_end":91},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummaryRege-20261226-110426/source.md","line_start":65,"line_end":65}]}
{"id":"M3","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"After a colon, an unquoted value holding characters such as an exclamation mark or an ampersand is left whole, and the plan's stated known limit does not say so.","refs":["REQ-1930001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryRege-20261226-110426/TASK-WF-issueSummaryRege-20261226-110426.md","line_start":24,"line_end":24},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryRege-20261226-110426/TASK-WF-issueSummaryRege-20261226-110426.md","line_start":92,"line_end":92},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummaryRege-20261226-110426/source.md","line_start":65,"line_end":65}]}
{"id":"M4","severity":"MAJOR","blocking":true,"category":"other","lens":"reflect-pre","claim":"The planned pattern's scan time grows with the square of the length on a run of repeated names, the long-line test holds no such line, and the skip rule compares each match with every earlier span.","refs":["REQ-1930004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryRege-20261226-110426/TASK-WF-issueSummaryRege-20261226-110426.md","line_start":60,"line_end":60},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryRege-20261226-110426/TASK-WF-issueSummaryRege-20261226-110426.md","line_start":83,"line_end":83},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryRege-20261226-110426/TASK-WF-issueSummaryRege-20261226-110426.md","line_start":97,"line_end":97},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummaryRege-20261226-110426/source.md","line_start":130,"line_end":130}]}
{"id":"M5","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"The JSON reply tests change the assignment shape between the two cases and assert only the absence of scan_hit, so they do not show that a marker is accepted and a value in the same place is refused.","refs":["REQ-1930004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryRege-20261226-110426/TASK-WF-issueSummaryRege-20261226-110426.md","line_start":135,"line_end":135},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryRege-20261226-110426/TASK-WF-issueSummaryRege-20261226-110426.md","line_start":145,"line_end":145},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummaryRege-20261226-110426/source.md","line_start":113,"line_end":113}]}
{"id":"M6","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"The plan says a kept marker is not refused, but a quoted value that does not start with the marker is refused, and a real value after a leading marker is skipped.","refs":["REQ-1930003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryRege-20261226-110426/TASK-WF-issueSummaryRege-20261226-110426.md","line_start":25,"line_end":25},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryRege-20261226-110426/TASK-WF-issueSummaryRege-20261226-110426.md","line_start":83,"line_end":83},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryRege-20261226-110426/TASK-WF-issueSummaryRege-20261226-110426.md","line_start":164,"line_end":164},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryRege-20261226-110426/TASK-WF-issueSummaryRege-20261226-110426.md","line_start":172,"line_end":172},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummaryRege-20261226-110426/source.md","line_start":112,"line_end":112},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummaryRege-20261226-110426/source.md","line_start":121,"line_end":121}]}
{"id":"M7","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The coverage slice omits the requirement to record a file and reason for changes outside the suggested file list, which the plan already meets.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryRege-20261226-110426/TASK-WF-issueSummaryRege-20261226-110426.md","line_start":46,"line_end":46},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryRege-20261226-110426/TASK-WF-issueSummaryRege-20261226-110426.md","line_start":141,"line_end":141},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummaryRege-20261226-110426/source.md","line_start":75,"line_end":75}]}
```

## Repair text

This section is written for the step that repairs the plan. Every item names the plan line it replaces or follows and, in brackets, the findings it serves. The pattern, the two code rules and the brief sentence were run in memory; the results are in `artifacts/pattern-check-3.md`. Plan lines that are not named here stay as they are.

### R1. The pattern text (plan:80, plan:83) [M1, M2, M3, M4, M6]

In plan:80 write "four capture groups (double-quoted value, single-quoted value, unquoted value after `=`, unquoted value after `:`)" in place of "three capture groups, one per value shape". Replace the pattern text of plan:83 with:

```text
(?:pass(?:word|wd|phrase)|pwd|secret(?:(?:[_-]access)?[_-]key)?|token|api[_-]?key)(?:\\?["'`]|\*\*)?[ \t]*(?:[=:][ \t]*(?:\*\*[ \t]*)?\\?"(?!(?:\[REDACTED(?:: unscannable)?\]|[ \t])+\\?")((?:[^"\n\\]|\\[^"\n]){8,})(?=\\?")|[=:][ \t]*(?:\*\*[ \t]*)?\\?'(?!(?:\[REDACTED(?:: unscannable)?\]|[ \t])+\\?')((?:[^'\n\\]|\\[^'\n]){8,})(?=\\?')|=[ \t]*(?:\*\*[ \t]*)?`?(?![=>~]|\[REDACTED)(?![A-Za-z_][\w.]*\()([^\s"'`]{8,})|:[ \t]*(?:\*\*[ \t]*)?`?(?![=>~]|\[REDACTED)(?![A-Za-z_][\w.]*\()(?![^\s"'`:]*:)(?=[^\s"'`:]{0,18}[0-9]|[^\s"'`:]{20})([^\s"'`:]{8,}))
```

### R2. What each part does (plan:88 to plan:92) [M1, M2, M3, M6]

Replace the five bullets with:

- Name: one keyword; then, optionally, the closing quote or backtick of a quoted name (a backslash may stand before a quote) or the `**` that closes a bold name. Nothing is required before the keyword, so a prefix of any kind is allowed and stays in the text (`DB_[REDACTED]`, as today's password rule leaves it).
- Separator: `=` or `:` with optional spaces or tabs on both sides, on one line; a `**` may follow it, as in a bold label.
- Quoted value (groups 1 and 2), either separator: one shape per quote character. An opening quote, 8 or more characters with no line break, and a closing quote of the same kind on the same line; the other quote character may stand inside the value; a backslash may stand before each quote. A quoted value made only of markers and spaces is not matched.
- Unquoted value after `=` (group 3): an optional opening backtick, then 8 or more characters up to the next white space, quote or backtick, as today's password rule reads a value; brackets, commas and other signs are part of the value. It is not matched when it starts with `=`, `>`, `~` or `[REDACTED`, or when it has the form of a call: a name of letters, digits, `_` and `.` directly followed by `(`, such as `get_token()`.
- Unquoted value after `:` (group 4): the same, and it may hold no `:` and may not be directly followed by `:`; it counts only under the short-value rule of the Constraints (it holds a digit or is 20 or more characters long).

### R3. Constraints: the short-value rule (plan:24) [M1, M3]

Replace plan:24 with:

- Decision, the short-value rule: a quoted value counts from 8 characters after either separator, in double or in single quotes; it is closed by the same quote character on the same line, and the other quote character may stand inside it. An unquoted value runs to the next white space, quote or backtick, as today's password rule reads it, so a bracket, a comma, `&`, `!` and other signs are part of the value. After `=` it counts from 8 characters. After `:` it counts only when it has 8 or more characters, holds no further `:`, is not directly followed by `:`, and either holds a digit or is 20 or more characters long, because `name: word` is ordinary prose (`the token: authentication is checked first` stays) and a file reference or a time (`token: src/auth.py:42`, `token: 12:30:45`) is not a secret. Tests pin both sides of this rule.

Add directly after it [M2, M3]:

- Known limits, values that stay in the text; each is pinned by a test so that a later change is seen, and for the names `password`, `passwd` and `pwd` today's password rule still removes the first three: (a) an unquoted secret of 8 to 19 characters with no digit after a colon; (b) after a colon, an unquoted value that holds a colon or is directly followed by one; (c) an unquoted value in the form of a call, a name directly followed by `(`, which is the price of keeping `token = get_token()`; (d) a quoted value that holds an escaped or doubled quote of its own kind within its first 7 characters; (e) a value under 8 characters.

### R4. Constraints: the marker (plan:25) [M6]

Replace plan:25 with:

- Decision, the marker: the cleaner's markers `[REDACTED]` and `[REDACTED: unscannable]` never count as a value. A quoted value made only of markers and spaces is not matched by the pattern, and an unquoted value that starts with `[REDACTED` is not matched. In code, a `secret_assignment` match whose value holds a marker counts only when 8 or more characters are left once the markers and all white space are taken out of the value; so a marker with a short word beside it, such as a scheme word before it, is not a hit, and a real value written before or after a marker is. A value that holds no marker always counts. A reply that keeps a marker after one of these names is not refused by the new pattern.

### R5. Constraints: accepted over-removal (plan:29) [M2, M3]

Replace plan:29 with:

- Accepted over-removal: after `=`, an unquoted run of 8 or more characters is removed even when it is an identifier or a path (`token=auth_token,`, an argument such as `api_key=settings.API_KEY`, a default such as `token=DEFAULT_TOKEN`, a file reference after `token=`), as today's rule already does for `password=`; a closing bracket or a comma directly after the value goes with it. After `:`, a word of 8 or more characters that holds a digit, or any run of 20 or more characters, is removed (an issue reference, a file path with a digit in it, a row of 20 `*`). A single-quoted value may run across double quotes on one line, so raw JSON text that holds a name, a separator and an opening apostrophe can be cut up to a later apostrophe. Tests pin one example of each. The briefs are updated in Task 4 so that a model does not write such text.

### R6. Constraints: the trial record (plan:21) [M4]

Replace plan:21 with:

- The pattern text of Task 2 is not a draft: the plan review ran it in memory on 2026-12-26 with random values (the six forms, the variations, the texts that must stay, the short-value rule, the marker forms, the limits and over-removals named below, the guard test's files, timing on lines of 200,000 characters, and the related test folders). The section "Trial run" of `./artifacts/codegraph-grounding.md` records an earlier pattern text and does not describe this one. Task 2 repeats the trial with the final code and records it in `./artifacts/t2-trial.md`. A task that finds the pattern must differ from the text of Task 2 records the difference and the reason in its evidence file.

### R7. Constraints: test source lines (plan:32) [M2]

Append to plan:32:

 The guard test applies the raw pattern only, without the marker rule and the skip rule of the code, so a source line that holds a name, a separator and 8 or more value characters fails it even when the cleaner would leave that text alone. In every test text of a removal, an over-removal, a limit or a marker with other words beside it, the whole value part is therefore the `{v}` placeholder, filled at test time; inside quotes the whole quoted content is the placeholder (for example `'Client(api_key={v})'.format(v="settings." + "API_KEY")` and `'token: "{v}"'.format(v="Bearer " + REDACTION_MARKER)`).

### R8. Task 1: tests (plan:56, plan:60, plan:66, and new bullets after plan:53) [M1, M2, M3, M4, M6]

Add these bullets after plan:53. Every text is built as R7 says:

- Quote characters [M1]: a double-quoted value with an apostrophe as its third character, a double-quoted value with an apostrophe in its middle, and a single-quoted value that holds a double quote, each for `passphrase` with `=` and `secret` with `:`. No part of the generated value is left in the result text, and `hits == {"secret_assignment": 1}`. One more case: a double-quoted and a single-quoted passphrase of four generated words of 5 letters with spaces between them is removed whole.
- What stands next to an unquoted value [M2], each after `secret=` and, where a colon allows it, after `token: `: the value directly followed by `)`, by `}`, by `]`, by a backtick; the value followed by `)`, `,` or a backslash and four more letters; the value wrapped in backticks; the name wrapped in backticks; the name in bold with the colon inside and with the colon outside the bold marks; the value followed by nine `&name=value` pairs. The generated value is absent from the result text, and so are the four letters.
- Signs after a colon [M3]: a value of 6 letters, `!`, 5 letters and a digit, and the same with `&`, after `secret: ` and after `passphrase: `; the value is absent.
- Markers [M6]: these come back unchanged with no hits: a quoted marker with one space before it, two markers in one pair of quotes, a quoted marker with the word `Bearer` before it, the same with a full stop after it, a quoted `[REDACTED: unscannable]`, `secret=[REDACTED: unscannable]`, and the raw JSON text (`json.dumps`) of an object whose value is a marker with `Bearer` before it. A generated value of 14 characters written before a marker, and one written after it, inside the same quotes, gives one `secret_assignment` hit and the value is absent.
- Known limits [M2, M3]: one text for each of the limits (b), (c) and (d) of the Constraints, with a generated value, comes back unchanged with no hits (limit (a) is pinned by the short-value bullet above). The value of the call-form text starts with a letter, since a name cannot start with a digit.
- Accepted over-removal [M2, M3]: one text for each example of the Constraints gives one `secret_assignment` hit.
- A text cut in part today [M4]: `token=` followed by 24 letters, `!` and two more letters gives one `generic_token` hit and one `secret_assignment` hit, and no letter of the value is left.

Add to the list of plan:56 [M2, M3]: `token: src/auth.py:42`, `token: 12:30:45`, `see the token: https://auth.example.com/docs/v2 for details`, `token = os.environ.get(NAME1234)`, a backticked `get_token()` after `token=`, `Token::new(something1)`, `token := abcdefgh1`, `**Token:** see the notes`.

Replace plan:60 with [M4]:

- Long lines: one test takes the compiled `secret_assignment` pattern out of `safety._PATTERNS` and runs `finditer` to the end on lines of 200,000 characters: `a.` repeated; `token: ` followed by letters and a closing `!`; `token: "` followed by backslash-letter pairs; `token=` repeated and closed by `(`; `pwd=` repeated and closed by `(`; `token:` repeated and closed by `(`; `token='` repeated; a `secret=` assignment of 9 characters and `&`, repeated and closed by `)`. Each finishes in under 5 seconds (the plan review measured 0.03 seconds or less). A second test calls `redact_text` on a 200,000-character line made of a `secret=` assignment of 8 letters and a space, repeated (about 12,500 matches), and finishes in under 5 seconds (measured 0.45 seconds). The whole cleaner is not timed on a long line without white space: today's `url_credentials` pattern alone takes 17 to 34 seconds there, which is older than this plan and not part of it.

In plan:66, after "the placeholder cases", add ", the marker cases, the known-limit cases" [M2, M6].

### R9. Task 2: the code rules (plan:97, plan:100, and one acceptance line) [M4, M6]

Replace plan:97 with:

- `_find_spans` (line 107): two tests, for a `secret_assignment` match only, in this order. First, the marker rule, only for a value group that holds `[REDACTED]` or `[REDACTED: unscannable]`: take those markers and all white space out of the value, and skip the match when fewer than 8 characters are left; a value that holds no marker is never skipped by this rule. Second, the skip rule: take the span of the value group, `match.span(match.lastindex)`; if one single span found by an earlier pattern in this call starts at or before the value's start and ends at or after the value's end, skip the match; in every other case add it. Do not compare each match with every earlier span, because one line can hold more than 10,000 matches: before the `secret_assignment` pattern runs, sort the earlier spans by start, keep the running maximum of their ends, and look up the last start at or before the value's start with `bisect`. Because the new entry is last in `_PATTERNS`, the private-key spans and every other pattern's spans are known when it runs. A text whose value lies wholly inside an earlier span keeps its hit names and its output. A text that an earlier pattern cuts only in part gains one `secret_assignment` hit and loses the rest of its value.

Replace the first sentence of plan:100 with: "Add no dependency, no file read and no call outside this module; the only new imports are `bisect` and `itertools.accumulate` from the standard library."

Add one acceptance line after plan:106: "`./artifacts/t2-trial.md` records a run of the final code over the six forms, the variations, the texts that must stay, the marker forms, the known limits, the accepted over-removals and the long lines, with the number of misses and the measured times, written with `superclaude evidence capture`."

### R10. Task 3: the reply test (plan:135) [M5]

Replace the first sentence of plan:135 (up to "does not get `scan_hit`.") with:

- `tests/review/test_review_handoff_accept.py`, next to `test_a_reply_with_a_secret_fails_the_attempt_and_leaves_no_trace` (line 394), through the `accept` command with a staged chunk reply, three cases. Each case uses its own freshly prepared run, so that none is answered `identity_conflict` or `chunk_settled`. (1) A reply whose `goal_signals` string is the filled template `token: "{v}"` with a generated value gets `accepted is False` and `code == "scan_hit"`. (2) The same reply with the marker in the same place (`token: "[REDACTED]"`) is accepted: `accepted is True` and `code == "ok"`. (3) The same reply with `Bearer` and the marker as the value, filled into the template at test time, is accepted in the same way.

### R11. Task 4: the brief sentence (plan:164, plan:167) [M6]

Replace the sentence of plan:164 with:

```text
The same scan can refuse the reply when one of the names `password`, `passwd`, `pwd`, `passphrase`, `secret`, `secret_key`, `secret_access_key`, `token`, `api_key`, `api-key` or `apikey` (bare, in quotes, in backticks or in bold, also as the end of a longer name, and with `-` in place of `_`) is followed by `=` or `:` and a value of 8 or more characters, quoted or not: write no value there, and no identifier, file path or number either. After a name other than `password`, `passwd` and `pwd`, a `[REDACTED]` marker that stands alone, bare or in quotes, is not refused.
```

In plan:167 replace "because the short-value rule and the placeholder rule let some such values pass" with "because the short-value rule, the known limits and the placeholder rule let some such values pass".

## Open after the debate

- Nothing is disputed between the two sides: all 11 points of difference were settled, and both advocates grade the six findings as blocking.
- The fault-finding round listed 14 further points (`adversarial/adversarial/invariant-probe.md`). Its four high points were settled by running code: two are folded into M2 and one into M6, and the fourth (the related test folders had not been run with the repair) is answered by the run recorded in the last section of `artifacts/pattern-check-3.md`. The lower points are folded in the same way, or are named as limits and over-removals in R3 and R5.
- Follow-up candidate, outside the plan: today's `url_credentials` pattern (`src/superclaude/cli/review/handoff/safety.py:56`) makes the unchanged cleaner take 17 to 34 seconds on a 200,000-character line without white space (observed, `artifacts/pattern-check-3.md`). It is older than issue 1930.
- Not shown by anyone: the tests the plan adds, the caller table, the full test suite, lint and the sync check with the repaired pattern. They are tasks of the plan.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 128` = 0.00

## Recommendations

### Recommendation R-001: Repair the six blocking findings on a copy of the plan

- **File:** `.dev/tasks/to-do/TASK-WF-issueSummaryRege-20261226-110426/TASK-WF-issueSummaryRege-20261226-110426.md` (a copy; the reviewed plan is archived by the planning step)
- **Change:** Apply the items R1 to R11 of the section "Repair text" and nothing else.
- **Verifier:** A re-review of the repaired plan reports no blocking finding.
- **Linked deviation(s):** M1, M2, M3, M4, M5, M6
- **Priority:** P0

### Recommendation R-002: Have the approver accept the five known limits

- **File:** the repaired plan, Constraints
- **Change:** None to the text. The person who approves the plan is told that the limits (a) to (e) of R3 leave some values in the text.
- **Verifier:** The approval request names the limits.
- **Linked deviation(s):** M2, M3
- **Priority:** P1

### Recommendation R-003: Add source line 75 to the coverage record of the next review

- **File:** the next review's `artifacts/coverage-matrix.yaml`
- **Change:** List source:75 as a requirement row, met at plan:46 and plan:141.
- **Verifier:** The row exists.
- **Linked deviation(s):** M7
- **Priority:** P2
