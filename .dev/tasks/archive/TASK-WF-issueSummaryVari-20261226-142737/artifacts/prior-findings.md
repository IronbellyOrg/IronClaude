review: 2 of 4

## In plain words

Background: issue 1930 (the handoff secret cleaner leaves six common secret forms in the text) has a plan that was revised after review 1. All three faults that blocked review 1 are repaired. One new sentence, added by the repair for the third fault, is false. It tells the implementer to leave a second line-joining helper alone because its output is "shown only", but that output is also saved to files and read back.

What each answer does: No answer needed.

Risks: nothing was run. The statements about what the patterns match and how text moves through the code come from reading it. The false sentence does not make secret removal weaker than today, but it would put a wrong record into the caller table and leave a known gap unexamined.

## Evidence block

The lines below are excerpts from the supplied diff (`/tmp/ic1930-proto/rereviewB1.diff`). `...` marks text left out.

### First prior fault: tests listed as failing before the fix that would pass

```
BEFORE (baseline)
- ... The long-line test, the round-limit test, the `secret={v}` case of the call-count test and the C5 loop fail for the same reason or because a removal they include is not made yet.
- In that run these new cases pass already, ... the "keeps today's result" cases and the two no-hit cases of the call-count test.

AFTER (candidate)
- ... The first long-line test (the one that takes the pattern out of the new list), the round-limit test and the `secret={v}` case of the call-count test fail for the same reason.
- In that run these new cases pass already, ... the two no-hit cases of the call-count test, the C5 loop (on the unchanged code `redact_text` is today's cleaner, so every count equals today's and a cleaned text is stable) and the second long-line test (it measures time only).
- ... The test file reads `safety._LAST_PASS_PATTERNS` only inside test functions, never at module level and never in a parameter list, so that on the unchanged code the file still loads and only the tests that need the new list fail.
```

### Second prior fault: test texts that trip the no-secrets guard test

```
BEFORE (baseline)
- And for the template `pwd=api_key: "{v}"` with a generated value: ...
- Check C1, the H1 text: the template `secret="see password=""private_key": "zzz"{v}` filled with 9 generated letters plus one digit. ...
- ... Four more templates ...: `pwd=ab secret={v}`, `password=x token: "{v}" tail`, `pwd=secret={v}`, `pwd=api_key: "{v}"`. ...

AFTER (candidate)
- ... A text in which one assignment stands inside the value of another (the limit (i) text and the C1 and C2 texts of Task 1) also takes the inner name as a placeholder `{k}`, filled from two string pieces; the three forms given in Task 1 are used exactly as written, ...
- And for the text built as `'pwd={k}: "{v}"'.format(k="api_" + "key", v=value)` with a generated value: ...
- Check C1, the H1 text: the text built as `'{k}="see password=""private_key": "zzz"{v}'.format(k="sec" + "ret", v=value)`, ...
- ... `pwd=ab secret={v}`, `password=x token: "{v}" tail`, `'pwd={k}={v}'.format(k="sec" + "ret", v=value)`, `'pwd={k}: "{v}"'.format(k="api_" + "key", v=value)`. ...
- `./artifacts/t1-guard-precheck.md` records a run, ... of the guard test's own check (`_secrets_in`) over the two edited test files with the pattern text of Task 2 compiled and joined to today's list: 0 matches. ...
```

### Third prior fault: the publish step can refuse text it cleaned itself

```
BEFORE (baseline)
- ... so a caller that cleans a text and later refuses on a hit in the cleaned text (...publish.py:120 and :669) never refuses its own cleaned output. ...
- ... the row states that the text cleaned at line 120 gives no hit at line 669, with the test below as evidence
- `_clean`, ...handoff_cmd.py:195, `_safe`, `:209` (show) and `scan`, `:580` (...)
- If a caller needs a code change to stay correct, make it in that caller's file ...

AFTER (candidate)
- ... so a caller that cleans a text and later refuses on a hit in the same, unchanged text (...) is not refused. A caller that changes a text after cleaning it has no such promise: `_safe` in `src/superclaude/cli/review/handoff/publish.py:123-125` joins the lines ...; Task 3 changes that helper to clean again after the join. ...
- ... the row states that a text which is not changed after the cleaning at line 120 gives no hit at line 669, and that `_safe` (lines 123-125), which joins lines after cleaning, cleans again after the join (the code change of this task), with the two tests below as evidence
- `_clean`, ...handoff_cmd.py:195, `_safe`, `:209` (show); the row for `_safe` records that it cleans and then joins lines, as the publish helper did, and that its result is shown only and never checked for hits, so it is left unchanged and `scan`, `:580` (...)
- ... A third test, on the module's `_safe`: ... `_safe(text)` holds none of the generated letters and `redact_text` of it gives no hits. This test is run before the code change below and fails there; ...
- One caller needs a code change: `_safe` in ...publish.py:123-125 becomes clean, join, clean again (`_redact(" ".join(_redact(value).split()))`), ...
- `git diff` of `src/superclaude/cli/review/handoff/publish.py` shows only the body of `_safe` changed, ...
```

## Prior blocking faults

Code paths below are under `/home/coder/workspaces/worktrees/IronClaude/issue-1930/`.

### M1, tests listed as failing before the fix that would pass: resolved

- The hit-count comparison loop (every text must get at least as many hits as today's cleaner gives) is now listed as passing on unchanged code. That is correct, because `redact_text` there is today's cleaner (`src/superclaude/cli/review/handoff/safety.py:152-156`).
- The timing-only long-line test is now in the passing list.
- The tests still listed as failing need the new pattern list or the second cleaning run, so they do fail today.

### M2, test texts that trip the guard test: resolved

I checked the raw source text by hand against today's patterns and the new pattern.

- In `pwd={k}: "{v}"` and `pwd={k}={v}`, today's password rule sees at most 7 characters, and it needs 8.
- In the `{k}="see password=""private_key"...` text, no listed name stands before a long enough value. The guard's private-key check needs a 16-character key body, and `zzz` is too short.
- The two line-break templates (`secret=\n{v}` and `passphrase: \n{v}`) show only 5 characters in raw source, so they do not match either.

### M3, publish step refusing its own cleaned text: resolved

- Today's `_safe` cleans and then joins lines (`src/superclaude/cli/review/handoff/publish.py:123-125`). On `secret=` or `passphrase:` followed by a line break and 30 letters, the first cleaning finds nothing, even with the new last pass. The joined result still holds the value, so the new test fails before the change.
- With clean, join, clean, the joined line matches the new pattern and the value is removed. The test then passes.
- The claim about the frozen file list (the files whose hashes the evaluation locks) is correct: `safety.py`, `policy.py`, `publish.py` and the briefs are all in `src/superclaude/cli/review/handoff/eval/freeze.py:38-98`.

## New findings

### N1. Blocking (Decision): the second helper's result is not "shown only" (origin=changed)

**What the plan says.** The caller record for `_safe` in `src/superclaude/cli/review/handoff_cmd.py:207-210` must state that "its result is shown only and never checked for hits, so it is left unchanged". The sentence came from the repair text of review 1, and the revision copied it.

**What the code does.**
- The helper is used at `handoff_cmd.py:640` and `:660` to build a "stand-in": the facts-only summary that code writes for a chunk of the log when no model summary was accepted.
- `_write_stand_in` saves it to `summaries/<chunk id>.json` (`handoff_cmd.py:902-903`), with no further cleaning.
- `reviewer_summaries` copies the saved summaries, again without cleaning, into `summaries.json` for the reviewer models (`handoff_cmd.py:1398-1401`).
- In an evaluation run, a reviewer that reads that file puts its text into the call's output stream. The evaluation runner checks that stream for hits and quarantines a file that has one (`src/superclaude/cli/review/handoff/eval/runner.py:1147-1157`).

**What goes wrong.** A person's prompt holding `secret=`, a line break and a value passes the first cleaning. The helper joins it into `secret= <value>` and saves it. The value sits in the run folder and reaches the reviewers. In an evaluation run, the call can then be marked as a leak.

An implementer who follows the stated text as written builds a caller record saying this result is only shown and never checked, and leaves the helper unchanged. That is wrong because the result is saved, handed to reviewer models and checked for hits by the evaluation runner.

This is not a safety block: today's cleaner leaves the same value too.

**Fix, either of two:**
1. Recommended: give this helper the same clean, join, clean order, with the length cut last. Add one test on the stand-in, and add `handoff_cmd.py` to the plan's sentence about frozen files (it is on the list, `freeze.py:70`).
2. Smaller: leave the code alone, but make the row state that the result is saved into the stand-in summaries, reaches reviewers unre-cleaned and can be flagged by the evaluation runner. The plan's known limit about a value on the next line should name this place.

## Follow-up candidates (notes, never blocking)

- **N2, broken sentence (origin=changed).** The inserted text landed in the middle of the site list, so it reads "so it is left unchanged and `scan`, `:580` ...". The `scan` command is a separate site with its own row. A semicolon and a new list item would fix it.
- **N3, rule wider than its examples (origin=changed).** The new template rule says the C2 texts (the "a cleaned text stays cleaned" check) take the inner name as `{k}`. The first C2 text, `pwd=token: "{v}"`, does not. It passes the guard test as written, so only the wording is off.

## What I covered

- **Read:** the supplied diff, the whole candidate, the review 1 report and the plan's source.
- **Code read:** `safety.py`, `publish.py`, the guard test and the existing safety test file in full. Also the relevant parts of `handoff_cmd.py`, `freeze.py`, `credential_scanner.py`, `assemble.py`, `eval/runner.py`, `facts.py` and `intake.py`.
- **Not done:** nothing was run. I did not read the baseline file itself (the diff stood in for it) or the revision log. The Medium and minor faults from review 1 were not rechecked.

verdict: FAIL

## Findings block

```findings-v1
{"id":"N1","severity":"MAJOR","blocking":true,"category":"contradiction","anchor":"its result is shown only and never checked for hits, so it is left unchanged","refs":["REQ-1930004"],"claim":"The required caller record would falsely say the handoff_cmd _safe result is only shown, though it is saved into stand-in summaries, passed to reviewers and checked for hits by the evaluation runner, so the helper is wrongly left unexamined."}
{"id":"N2","severity":"MINOR","blocking":false,"category":"other","anchor":"so it is left unchanged and `scan`, `:580` (prints hit counts, exit 4; raw file text)","refs":[],"claim":"The inserted sentence runs into the next caller site, so the scan command can be read as part of the _safe row."}
{"id":"N3","severity":"MINOR","blocking":false,"category":"other","anchor":"A text in which one assignment stands inside the value of another (the limit (i) text and the C1 and C2 texts of Task 1)","refs":[],"claim":"The template rule says the C2 texts use a split inner name, but the first C2 text is given unsplit."}
{"prior":"M1","status":"resolved"}
{"prior":"M2","status":"resolved"}
{"prior":"M3","status":"resolved"}
```
