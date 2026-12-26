```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.84
citations_total: 130
citations_revalidated: 130
citations_dropped: 5
citations_inferred: 0
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

> **Citation budget: sampled mode**
> - `citations_revalidated: 130` (the validator was asked to re-read every citation, so the sample is the whole set).
> - `citations_dropped: 5`.
> - `citations_dropped_extrapolated: 5`.
>
> The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined; the extrapolation is what it would have found if the budget had permitted a full re-Read.

## In plain words

Background: This is the first review of the new plan for issue 1930 (the handoff secret cleaner leaves six common secret forms in the text). The plan keeps today's cleaner as it is and adds a last pass after it. Two reviewers on different models read the plan against its source, a debate merged their cards, and a separate check re-read the cited lines. The plan is `.dev/tasks/to-do/TASK-WF-issueSummaryVari-20261226-132351/TASK-WF-issueSummaryVari-20261226-132351.md` ("plan"); its source is `source.md` in the same folder ("source").
What each answer does: No answer needed. The plan fails this review. The planning step that asked for the review repairs the three blocking findings on a copy of the plan, using the repair text in this report, and the repaired plan is reviewed again before anyone is asked to approve it.
Risks: The repair text was run in memory by the review orchestrator, not by an independent party, and the tests the plan adds do not exist yet. One repair adds a one-line code change to the publish step (`src/superclaude/cli/review/handoff/publish.py`), a file outside the cleaner; whoever approves the plan must be told. Reviewer 2 was asked for on one model and served by another, so the reviewers' independence is not proven.

## Verdict

FAIL. Three blocking findings (M1 to M3), three Medium (M4, M5, M7) and one Note (M6). The design itself was found sound: today's cleaner runs first and unchanged, and no reviewer found a text that the design cleans less than today. The blocking findings are two acceptance checks that cannot pass as written and one required record that would be false.

"Observed" below means the review orchestrator ran the design in memory with made-up values; the record is `artifacts/review-check.md` in this review folder. No repository file was changed.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | "Fix the shared handoff text cleaner so it removes values in `api_key = "value"`, `"api_key": "value"`, `AWS_SECRET_ACCESS_KEY=value`, `secret=value`, `passphrase=value` and `token: "value"`." | source.md:31 | matched Task 1 (0.692) |
| INF-002 | "Cover password, passwd, pwd, token, api-key and apikey, both separators, quoted and unquoted names or values, spacing and prefixed names, while keeping existing placeholders and ordinary prose intact." | source.md:31 | no match by the word-overlap rule (0.571) |
| INF-003 | "Add tests that demonstrate the failures before the fix, then check every caller, including command output and the evaluation runner." | source.md:31 | matched Task 3 (0.667) |
| INF-004 | "Do not scan previously saved handoffs or add an outside secret scanner." | source.md:31 | no match by the word-overlap rule (0.5) |
| INF-005 | "Add failing-first cases for all six reported secret forms and the requested names, separators, quoting, spaces and prefixes; cover preserved placeholders and ordinary prose." | source.md:20 | no match by the word-overlap rule (0.579) |
| INF-006 | "Extend handoff assignment removal while retaining per-match placeholder checks and boundaries; assume the fix can stay in the handoff wrapper without changing shared audit scanner rules or the candidate filter." | source.md:21 | no match by the word-overlap rule (0.318) |
| INF-007 | "Check every listed caller for effects and add command and evaluation runner regression cases; assume caller interfaces remain unchanged and existing test files can cover the affected behavior." | source.md:22 | matched Task 3 (0.619) |
| INF-008 | "Run the focused safety and caller checks, full test suite, lint and sync verification; exclude scanning saved handoffs and adding an outside scanner." | source.md:23 | no match by the word-overlap rule (0.444) |
| INF-009 | "is not changed." | source.md:116 | matched Task 1 (1.0) |
| INF-010 | "After it, the new pattern (named `secret_assignment`) runs as a last pass on the text today's cleaner returned, with three per-match tests" | source.md:117 | matched Task 2 (0.882) |
| INF-011 | "The pair (today's cleaner, then the last pass) repeats until nothing matches, at most 3 rounds." | source.md:118 | matched Task 1 (0.615) |
| INF-012 | "The plan and the pull request text say so and claim no more." | source.md:119 | no match by the word-overlap rule (0.571) |
| INF-013 | "must still see the new pattern; the plan says how." | source.md:120 | matched Task 1 (0.875) |
| INF-014 | "The key word list `KEY_DENY_WORDS` gains `passphrase`, `passwd`, `pwd`, `apikey` and `api-key`" | source.md:121 | matched Task 2 (1.0) |
| INF-015 | "The marker rule never skips a value that holds no marker." | source.md:133 | matched Task 1 (0.833) |
| INF-016 | "The result must be exactly today's result." | source.md:137 | matched Task 1 (1.0) |
| INF-017 | "The value is removed, and a second cleaning of the cleaned text reports no hit and changes nothing." | source.md:138 | matched Task 1 (0.8) |
| INF-018 | "The six reported forms and the 504 variations" | source.md:139 | matched Task 1 (1.0) |
| INF-019 | "The 18 placeholder texts unchanged with no hit, and the 9 texts with a made-up value removed." | source.md:140 | matched Task 2 (1.0) |
| INF-020 | "No text of the trial set with fewer hits than today's cleaner gives, for any pattern name." | source.md:141 | matched Task 1 (0.909) |
| INF-021 | "Timing on lines of 200,000 characters not worse than today within noise." | source.md:142 | no match by the word-overlap rule (0.556) |
| INF-022 | "A bullet of that kind may only cover the cases that expect no hit." | source.md:163 | matched Task 1 (0.75) |
| INF-023 | "each test text whose raw source line would match is built at test time from a `{v}` template in which the whole value part is the placeholder" | source.md:170 | matched Task 1 (1.0) |
| INF-024 | "made-up values only, never a real secret, in the plan, the tests and the evidence; the full test run needs the coordinator's word; the pull request names issue 1930 on one `Refs` line with no closing word." | source.md:171 | matched Task 4 (0.731) |

Parsed requirements: 5 of 5 mapped to a task (REQ-1930001 to REQ-1930005). Over parsed and inferred rows together: 22 of 29 (0.7586). The seven unmatched rows fail the word-overlap rule only, which reads the tasks and not the plan's Constraints section; the first line of `artifacts/coverage-matrix.yaml` says so. The reviewers' coverage table in the merged card finds each requirement covered, apart from the findings below.

## Deviations

Source of every finding: the merged card `.dev/reflect/pre-issueSummaryVari-20261226134030/adversarial/merged-reviewer-card.md`. "plan:N" is line N of the plan; "source:N" is line N of `source.md`. In pre mode a deviation is a place where the plan departs from its source or from the code it names. The text that repairs each finding is in the section "Repair text".

### M1. Blocking (Decision): a test the plan says must fail before the fix passes

- **Location:** plan:70, plan:82, plan:87, plan:88
- **Evidence:** plan:87 says "The long-line test, the round-limit test, the `secret={v}` case of the call-count test and the C5 loop fail". The C5 loop of plan:70 asserts only that no count is lower than today's, that a value absent today is absent, and that a second cleaning changes nothing. On the unchanged code `redact_text` is today's cleaner (`src/superclaude/cli/review/handoff/safety.py:152-156`), which repeats until nothing matches (`src/superclaude/cli/review/handoff/safety.py:136-149`), so all three hold and the loop passes. The second long-line test of plan:82 measures time only and passes too; it is in neither list.
- **Consequence:** The acceptance check of Task 1 on which tests fail first cannot be met as written. Correcting it changes plan:87 and plan:88.
- **Reviewer label:** HIGH (reviewer 1, F1); MAJOR (reviewer 2, F1).

### M2. Blocking (Decision): three test texts, written as the plan gives them, make the guard test fail

- **Location:** plan:38, plan:66, plan:68, plan:69, plan:89, plan:137
- **Evidence:** The guard test reads the raw text of the handoff test files (`tests/review/test_review_handoff_no_secret_files.py:56`) and applies each pattern of the list to it (`tests/review/test_review_handoff_no_secret_files.py:35`). Observed: the source lines of `pwd=secret={v}` and `pwd=api_key: "{v}"` match today's `generic_password` pattern, so plan:89 (the guard test passes in Task 1) fails. The C1 text of plan:68 matches only the new pattern, so it fails in Task 2, whose changed-files check (plan:137) does not allow an edit of the safety test file. The three texts also break the plan's own template rule (plan:38).
- **Consequence:** Two acceptance checks (plan:89 and the guard part of plan:136) cannot pass with the texts as written. Correcting them changes the three texts and the template rule.
- **Reviewer label:** HIGH (reviewer 1, F2); MAJOR (reviewer 2, F2).

### M3. Blocking (Decision): the publish step can refuse text it cleaned itself, and a required record would say it cannot

- **Location:** plan:22, plan:155, plan:167, plan:173
- **Evidence:** plan:22 says a caller that cleans a text and later refuses on a hit "never refuses its own cleaned output", and plan:155 orders a caller row that says so, which plan:173 requires. `_safe` (`src/superclaude/cli/review/handoff/publish.py:123-125`) cleans first and then joins the lines of the value into one. Observed: for `secret` or `passphrase` with the value on the line after the name, the first cleaning leaves the value (name and value are on two lines, as today); after the join, the final check (`src/superclaude/cli/review/handoff/publish.py:669`) reports a hit and the publish step stops with exit 4. Today the same value would be published. The final check reads only the header, the resume checks, the draft and the gaps section (`src/superclaude/cli/review/handoff/publish.py:572-576`), so the case is limited to a few header and gaps values that hold a line break. The planned test (plan:167) covers the plain cleaning function only.
- **Consequence:** A record the plan requires would be false, and a publish run can stop on text its own helper produced. Correcting it changes plan:22, the row of plan:155 and adds one code change and one test to Task 3.
- **Reviewer label:** MINOR (reviewer 1, F4); raised to blocking in the debate (points X-002 and A-003).

### M4. Medium: "no pattern name ever has a lower count" is true for plain text only

- **Location:** plan:22, plan:32
- **Evidence:** Observed: a JSON record whose key is one of the five new key words has its value replaced whole and counted once as `key_deny_list` (`src/superclaude/cli/review/handoff/safety.py:174-179`), in place of the pattern hits the value had. The value is removed in both cases.
- **Consequence:** A sentence of the plan is too wide. No planned check fails.
- **Reviewer label:** MINOR (reviewer 1, F5).

### M5. Medium: an unquoted value written straight after a marker stays, and no known limit says so

- **Location:** plan:28, plan:29
- **Evidence:** plan:29 says an unquoted value that starts with `[REDACTED` is not matched, and also that a real value written after a marker is a hit. Observed: `secret=`, the marker and 30 letters come back unchanged with no hit, today and with the design.
- **Consequence:** The list of known limits is incomplete. Not weaker than today.
- **Reviewer label:** MINOR (reviewer 1, F3).

### M6. Note: the time figure is not labelled as the one-round case

- **Location:** plan:35, plan:200
- **Evidence:** plan:35 says "at most 3 more" runs and "about twice today's time (measured 33.5 against 15.9 seconds)". The measurement is the case with one extra round. No larger factor was measured.
- **Consequence:** Wording only.
- **Reviewer label:** MINOR (reviewer 1, F6).

### M7. Medium: the sentence for the model briefs misses one way a reply is refused

- **Location:** plan:34, plan:193
- **Evidence:** plan:34 says the briefs are updated "so that a model does not write such text", and names the closing quote that is read as an opening quote. The sentence of plan:193 does not warn about it.
- **Consequence:** A model that follows the brief can still have a reply refused for that shape.
- **Reviewer label:** MINOR (reviewer 1, F7).

## Findings block

```findings-v2
{"id":"M1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 1 says the hit-count comparison loop fails on unchanged code, but it passes there, so the red-run check cannot pass as written. The timing-only long-line test also passes and is in neither list.","refs":["C5","REQ-1930002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryVari-20261226-132351/TASK-WF-issueSummaryVari-20261226-132351.md","line_start":70,"line_end":70},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryVari-20261226-132351/TASK-WF-issueSummaryVari-20261226-132351.md","line_start":82,"line_end":82},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryVari-20261226-132351/TASK-WF-issueSummaryVari-20261226-132351.md","line_start":86,"line_end":88}]}
{"id":"M2","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Test texts pwd=secret={v}, pwd=api_key: \"{v}\" and the C1 text match the guard test as raw lines: two fail Task 1's guard check, C1 fails Task 2's, whose diff check forbids the test-file fix.","refs":["C1","C2","D5"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryVari-20261226-132351/TASK-WF-issueSummaryVari-20261226-132351.md","line_start":38,"line_end":38},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryVari-20261226-132351/TASK-WF-issueSummaryVari-20261226-132351.md","line_start":66,"line_end":69},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryVari-20261226-132351/TASK-WF-issueSummaryVari-20261226-132351.md","line_start":89,"line_end":89},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryVari-20261226-132351/TASK-WF-issueSummaryVari-20261226-132351.md","line_start":136,"line_end":137},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummaryVari-20261226-132351/source.md","line_start":170,"line_end":170}]}
{"id":"M3","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"The plan and its required caller record say cleaned text gets no later hit at publish. _safe joins lines after cleaning, so secret or passphrase with the value on the next line stops publish with exit 4.","refs":["REQ-1930004","C2"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryVari-20261226-132351/TASK-WF-issueSummaryVari-20261226-132351.md","line_start":22,"line_end":22},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryVari-20261226-132351/TASK-WF-issueSummaryVari-20261226-132351.md","line_start":155,"line_end":155},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryVari-20261226-132351/TASK-WF-issueSummaryVari-20261226-132351.md","line_start":167,"line_end":167},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryVari-20261226-132351/TASK-WF-issueSummaryVari-20261226-132351.md","line_start":173,"line_end":173}]}
{"id":"M4","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"'No pattern name ever has a lower count' is false for JSON records: the widened key words replace the value before patterns scan it (the value is still removed).","refs":["C5","D6"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryVari-20261226-132351/TASK-WF-issueSummaryVari-20261226-132351.md","line_start":22,"line_end":22},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryVari-20261226-132351/TASK-WF-issueSummaryVari-20261226-132351.md","line_start":32,"line_end":32}]}
{"id":"M5","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Plan says a real value after a marker is a hit, but an unquoted value starting [REDACTED is never matched, so it stays. The known limits omit this.","refs":["D4"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryVari-20261226-132351/TASK-WF-issueSummaryVari-20261226-132351.md","line_start":28,"line_end":29}]}
{"id":"M6","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"'About twice today's time' is the measured one-round case but is not labelled so; up to 3 more cleaner runs are allowed, and the pull request text carries this note.","refs":["C6"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryVari-20261226-132351/TASK-WF-issueSummaryVari-20261226-132351.md","line_start":35,"line_end":35},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryVari-20261226-132351/TASK-WF-issueSummaryVari-20261226-132351.md","line_start":200,"line_end":200},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummaryVari-20261226-132351/source.md","line_start":155,"line_end":155}]}
{"id":"M7","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The brief sentence does not warn about the closing-quote over-match, although the plan says the briefs stop a model writing such text; the reply check then refuses the reply.","refs":["REQ-1930004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryVari-20261226-132351/TASK-WF-issueSummaryVari-20261226-132351.md","line_start":34,"line_end":34},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummaryVari-20261226-132351/TASK-WF-issueSummaryVari-20261226-132351.md","line_start":193,"line_end":193}]}
```

## Repair text

This section is written for the step that repairs the plan. Every item names the plan line it changes and, in brackets, the finding it serves. The texts and the code order were run in memory; the results are in `artifacts/review-check.md` and in the closing section of this report. Plan lines that are not named here stay as they are. R1 to R3 serve the blocking findings; R4, R5 and R7 serve the Medium findings and belong to the Medium pass. M6 is a Note and gets no repair.

### R1. The lists of tests that fail and pass before the fix [M1]

In plan:87 replace the last sentence ("The long-line test, the round-limit test, the `secret={v}` case of the call-count test and the C5 loop fail for the same reason or because a removal they include is not made yet.") with:

```text
The first long-line test (the one that takes the pattern out of the new list), the round-limit test and the `secret={v}` case of the call-count test fail for the same reason.
```

In plan:88, at the end of the list, before the full stop, add:

```text
, the C5 loop (on the unchanged code `redact_text` is today's cleaner, so every count equals today's and a cleaned text is stable) and the second long-line test (it measures time only)
```

At the end of plan:55 add:

```text
The test file reads `safety._LAST_PASS_PATTERNS` only inside test functions, never at module level and never in a parameter list, so that on the unchanged code the file still loads and only the tests that need the new list fail.
```

### R2. The three test texts and the template rule [M2]

In plan:38, after the sentence that ends "(for example `'Client(api_key={v})'.format(v="settings." + "API_KEY")` and `'token: "{v}"'.format(v="Bearer " + REDACTION_MARKER)`).", add:

```text
A text in which one assignment stands inside the value of another (the limit (i) text and the C1 and C2 texts of Task 1) also takes the inner name as a placeholder `{k}`, filled from two string pieces; the three forms given in Task 1 are used exactly as written, because a longer placeholder name can make the line match again.
```

In plan:66 replace "And for the template `pwd=api_key: "{v}"` with a generated value" with:

```text
And for the text built as `'pwd={k}: "{v}"'.format(k="api_" + "key", v=value)` with a generated value
```

In plan:68 replace "the template `secret="see password=""private_key": "zzz"{v}` filled with 9 generated letters plus one digit" with:

```text
the text built as `'{k}="see password=""private_key": "zzz"{v}'.format(k="sec" + "ret", v=value)`, where the value is 9 generated letters plus one digit
```

In plan:69 replace "`pwd=secret={v}`, `pwd=api_key: "{v}"`" with:

```text
`'pwd={k}={v}'.format(k="sec" + "ret", v=value)`, `'pwd={k}: "{v}"'.format(k="api_" + "key", v=value)`
```

After plan:89 add one acceptance line:

```text
- `./artifacts/t1-guard-precheck.md` records a run, from a scratch script outside the repository and with no repository file changed, of the guard test's own check (`_secrets_in`) over the two edited test files with the pattern text of Task 2 compiled and joined to today's list: 0 matches. It holds counts only and is written with `superclaude evidence capture`.
```

### R3. The publish helper that joins lines after cleaning [M3]

In plan:22 replace "so a caller that cleans a text and later refuses on a hit in the cleaned text (`src/superclaude/cli/review/handoff/publish.py:120` and `:669`) never refuses its own cleaned output." with:

```text
so a caller that cleans a text and later refuses on a hit in the same, unchanged text (`src/superclaude/cli/review/handoff/publish.py:120` and `:669`) is not refused. A caller that changes a text after cleaning it has no such promise: `_safe` in `src/superclaude/cli/review/handoff/publish.py:123-125` joins the lines of a cleaned value into one, which can bring a name and a value from the next line together; Task 3 changes that helper to clean again after the join.
```

In plan:28, before the sentence "The pull request text states limit (i) and claims no more than this list allows.", add:

```text
(j) After a name that today's rules do not cover (such as `secret` and `passphrase`), a value written on the line after its name and separator stays: the last pass wants the separator and the value on one line, and today's cleaner leaves such a value too. Where the publish step joins the lines of a header or gaps value, the helper change of Task 3 removes it; everywhere else it stays.
```

In plan:36 replace "`safety.py` and the three briefs are in the frozen file list (`src/superclaude/cli/review/handoff/eval/freeze.py:38-57`)" with "`safety.py`, `policy.py`, `publish.py` and the three briefs are in the frozen file list (`src/superclaude/cli/review/handoff/eval/freeze.py:38-84`)".

In plan:65, at the end, add:

```text
Limit (j): the texts built from the templates `secret=\n{v}` and `passphrase: \n{v}` (a line break before the value) with 30 generated letters come back unchanged with no hits.
```

In plan:155 replace "the row states that the text cleaned at line 120 gives no hit at line 669, with the test below as evidence" with:

```text
the row states that a text which is not changed after the cleaning at line 120 gives no hit at line 669, and that `_safe` (lines 123-125), which joins lines after cleaning, cleans again after the join (the code change of this task), with the two tests below as evidence
```

In plan:157, after "`_safe`, `:209` (show)", add:

```text
; the row for `_safe` records that it cleans and then joins lines, as the publish helper did, and that its result is shown only and never checked for hits, so it is left unchanged
```

In plan:167, at the end, add:

```text
A third test, on the module's `_safe`: for the texts built from the templates `secret=\n{v}` and `passphrase: \n{v}` with 30 generated letters, `_safe(text)` holds none of the generated letters and `redact_text` of it gives no hits. This test is run before the code change below and fails there; that run is saved as `./artifacts/t3-safe-red.md`.
```

Replace plan:170 with:

```text
One caller needs a code change: `_safe` in `src/superclaude/cli/review/handoff/publish.py:123-125` becomes clean, join, clean again (`_redact(" ".join(_redact(value).split()))`), because joining lines after cleaning can bring a name and its value together (the plan review ran this order in memory on 168 texts: no hit at the final check). Record the file and the reason in `./artifacts/t3-callers.md`. If another caller needs a code change to stay correct, make it in that caller's file and record it the same way; a caller that needs none is recorded as unchanged.
```

After plan:176 add one acceptance line:

```text
- `git diff` of `src/superclaude/cli/review/handoff/publish.py` shows only the body of `_safe` changed, and `./artifacts/t3-safe-red.md` shows the `_safe` test failing before that change.
```

In plan:200 replace "and the time note of the Constraints; it names issue 1930" with:

```text
the time note of the Constraints, and one sentence that a handoff run whose draft was accepted before this change can stop at the publish step with exit 4 when the draft holds a form the wider scan now finds; it names issue 1930
```

In plan:208 replace "the three statements the pull request text must carry (the design, limit (i), the time note)" with "the four statements the pull request text must carry (the design, limit (i), the time note, the note on drafts accepted before the change)".

### R4. The count sentence [M4]

In plan:22 replace "so no pattern name ever has a lower count than today" with:

```text
so for plain text no pattern name ever has a lower count than today (in a JSON record, a value under one of the five new key words of design D6 is replaced whole and counted once as `key_deny_list`, in place of the pattern hits it had; the value is removed either way)
```

### R5. The unquoted value after a marker [M5]

In plan:29 replace "and a real value written before or after a marker is." with:

```text
and a real value written before or after a marker inside the same quotes is. An unquoted value written straight after a marker is not matched by the last pass and stays unless one of today's rules removes it (known limit (k)).
```

In plan:28, after the text of limit (j), add:

```text
(k) After a name other than `password`, `passwd` and `pwd`, an unquoted value written straight after a marker (`secret=`, the marker, then more characters); after those three names today's password rule removes it.
```

In plan:65, at the end, add:

```text
Limit (k): the template `secret={v}` filled with `REDACTION_MARKER` and 30 generated letters comes back unchanged with no hits.
```

### R7. The brief sentence [M7]

In the sentence of plan:193, after "write no value there, and no identifier, file path or number either." and before "After a name other than", insert:

```text
Do not end a quoted phrase with one of these names and a separator, because the closing quote can be read as the start of a value.
```

## Checks behind the repair text

Run in memory by the review orchestrator on 2026-12-26 with the design patched in and made-up values; names and counts only.

- The guard test's own check on the source lines of the three split-name forms of R2, of the two limit (j) templates and of the limit (k) template: no match, with today's patterns and with the new pattern joined.
- Limit (j) texts: unchanged with no hit. After the join, a second cleaning removes the value with one `secret_assignment` hit, and a third cleaning has no hit.
- Limit (k) texts for `secret`, `passphrase` and `token`: unchanged with no hit.
- The whole brief sentence with the insert of R7: no hit, unchanged.
- The clean, join, clean order of R3 on 168 texts: 0 hits at the final check. In 49 of them the value stays; all 49 have a quote that is opened and never closed on the value's line, a shape with no hit today and none with the design.

## Open after the debate

- Nothing is disputed between the two sides: all 11 points of difference were settled. The grade of M3 was settled as blocking by the debate orchestrator because the plan requires a record that would be false.
- The fault-finding round listed 11 further points, none high (`adversarial/adversarial/invariant-probe.md`). They are folded into the repair conditions of M1 to M5, except the three that the probe itself marks as needing no action (line 37 of that file).
- Seen at the merge and folded into R3: `policy.py`, which Task 2 edits, is also on the frozen file list (`src/superclaude/cli/review/handoff/eval/freeze.py:71-83`).
- Not shown by anyone: the tests the plan adds, the caller table, the full test suite, lint and the sync check. They are tasks of the plan.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 130` = 0.00

## Recommendations

### Recommendation R-001: Repair the three blocking findings on a copy of the plan

- **File:** `.dev/tasks/to-do/TASK-WF-issueSummaryVari-20261226-132351/TASK-WF-issueSummaryVari-20261226-132351.md` (a copy; the reviewed plan is archived by the planning step)
- **Change:** Apply the items R1 to R3 of the section "Repair text" and nothing else.
- **Verifier:** A re-review of the repaired plan reports no blocking finding.
- **Linked deviation(s):** M1, M2, M3
- **Priority:** P0

### Recommendation R-002: Repair the Medium findings in the one Medium pass

- **File:** the repaired plan
- **Change:** Apply the items R4, R5 and R7.
- **Verifier:** The final review reports no blocking finding.
- **Linked deviation(s):** M4, M5, M7
- **Priority:** P1

### Recommendation R-003: Tell the approver about the publish helper change and the known limits

- **File:** the approval request
- **Change:** None to the plan. The request names the one-line change of `publish.py`, the alternative (no change there: the plan then states that publish can stop with exit 4 for that shape), the known limits (a) to (k) and the time note.
- **Verifier:** The approval request names them.
- **Linked deviation(s):** M3, M5, M6
- **Priority:** P1
