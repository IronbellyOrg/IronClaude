review: 3 of 3

# Reflect review 3 of 3: revised plan for issue 770

Reviewer: reflect-reviewer agent, opus class. Candidate: `.dev/tasks/to-do/TASK-WF-designSpec-20261204-064630/TASK-WF-designSpec-20261204-064630.md` (sha256 30496ac6ab27460821a6dcb708873214aa3debf0ba6c02216c2fbfc46ba90b76); baseline: `.dev/tasks/archive/TASK-WF-designSpec-20261204-063851/TASK-WF-designSpec-20261204-063851.md` (sha256 436a0f2455065fa97fb3d943b86cbc50aa41de62cad65603267b656a054be1b2); prior: `rereview/review-2.md`.

**Verdict: PASS with notes. F1 is resolved and nothing blocks.** The revision applies the new value check only to `next-steps.md`, so invalid entry prompts are again `launch-prompt-invalid` everywhere in Task 4. It adds one Medium finding (G1) and one Note (G2), both from the new sentence. B1 is still closed.

## Step 1: Evidence block (from `rereview/plan2.diff-w.txt`)

Hunk 6c6 (front matter): BEFORE `slug: TASK-WF-designSpec-20261204-063851`; AFTER `slug: TASK-WF-designSpec-20261204-064630`.

Hunk 60c60 (Task 4 body, changed sentences only)
- BEFORE: "Before any classification or adoption lookup, and for every source (entry prompt, kept line and `next-steps.md`), check the stage against `research`, `spec`, `plan`, `implement`, `debug` and the level against ..."
- AFTER: "Before any classification or adoption lookup, check, for values read from `next-steps.md` only, the stage against `research`, `spec`, `plan`, `implement`, `debug` and the level against ..."
- AFTER (new sentence): "An entry prompt that `launch.parse_prompt` rejects stays `launch-prompt-invalid`, and a kept line it rejects is skipped, so the resolution falls through to `next-steps.md`."

Hunk 64c64 (Task 4 test bullet, changed text only)
- BEFORE: "an unknown, a blank and an upper-case stage and level (each in the entry prompt, the kept line and `next-steps.md`) are `level-unknown` and never reach `adopt_show`;"
- AFTER: "an unknown, a blank and an upper-case stage and level in `next-steps.md` are `level-unknown` and never reach `adopt_show`; an invalid entry prompt is `launch-prompt-invalid`, and an unparsable kept line falls through to `next-steps.md`;"

Nothing else changed.

## F1, checked against the AFTER text only: resolved

- Task 4 is now consistent: three places agree that a set but invalid entry prompt is `launch-prompt-invalid` (the resolution order, the new sentence, the test bullet, which says it twice; see G2). No text asks for `level-unknown` on an entry prompt any more.
- Task 2 supports it: `parse_prompt` returns `None` for an unknown level or stage (candidate:43). `PROMPT_PATTERN` and `NO_STAGE_PROMPT_PATTERN` accept only lower-case closed words (`launch.py:33-43`), so a bad, blank or upper-case word fails `prompt_allowed` and gives `launch-prompt-invalid`. Nothing needs a second parser.
- The spec agrees: step 3.1 says "A set but invalid prompt gives `launch-prompt-invalid`" (`source.md:111`); step 4 sends only non-`implement` stages to `adopt_show` (`source.md:115`); the candidate sends only `research`, `spec`, `plan` and `debug`.
- Section 4.1 and the seven-word limit hold: `unadopted` still means a known stage with a brief row and agreeing evidence (`source.md:97`); no word was added (candidate:23; `source.md:99`).
- Tasks 5 and 6 need no change: they only carry `report` rows and refusal words (candidate:72, 86).

## B1 re-check: each source traced to its final word

1. Entry prompt: if set and valid, `parse_prompt` returns only closed lower-case words (level `none` always comes with a stage; `none` with `implement` gives `stage-no-brief`; `none` with `research`, `spec`, `plan` or `debug` goes to `adopt_show`, which gives unadopted, adopted or `adoption-row-invalid`; governed levels are counted only). If set but invalid: `launch-prompt-invalid`. No unsupported value can reach `adopt_show`.
2. Kept line: parsed by the same function, so only closed words get through; agreeing or no `Stage:`/`Level:` lines in `next-steps.md`: classified as for the entry prompt; disagreeing: `level-conflict`; unparsable: skipped, falls to source 3 (see G1).
3. `next-steps.md`: `declared` takes the raw text after `Stage:` and `Level:` (`stage_steps.py:68-69`); `normalize_level` does not change upper case (`stage_steps.py:73-76`). So `Stage: Spec`, `Stage: bogus` or a blank `Stage:` line is outside the closed list and gives `level-unknown` before any `adopt_show` call; a missing stage at level `none` gives `level-unknown`; an unreadable file that the resolution needs gives `next-steps-unreadable`.
4. Errors from `adopt_show`: the `bad-stage` rule (to `level-unknown`) and the per-item-exception rule (to a report row) are separate clauses after the narrowed check and still apply to every source; the test bullet still requires that "the rest of the listing still prints".

B1 stays closed. Review 2's F3 is narrower now because only `next-steps.md` values are checked; it is not worse and is not re-reported.

## Deviations

| # | Category | Location | What diverged | Evidence (file:line) | Severity |
|---|---|---|---|---|---|
| G1 | Drift (introduced by this revision, from review 2's own suggested fix) | candidate:60, 64 | **Medium.** Before: an unknown or blank value in the kept line gave a `level-unknown` report row. Now: an unparsable kept line is dropped without a report row, and the claim may be listed as `unadopted` from `next-steps.md`. Under one reading this goes against the spec's "Per-item trouble is a `report` row, never a silent skip". Not Blocking, because the contract says that "When no launch prompt exists, the coordinator uses that copy" (`next-steps.md`), `read_prompts` already drops bad values without a word (`cycle.py:1993-2001`), and the claim itself is still classified. It only occurs if the file is corrupted or edited by hand, because `_remember_prompt` stores only prompts built by the watcher (`cycle.py:2004-2014`). | `source.md:104`, `source.md:112`, `WORKER-CONTRACT.md:420`, `cycle.py:1993-2014` | MEDIUM |
| G2 | Drift (wording, introduced by this revision) | candidate:60, 64 | **Note.** "An entry prompt that `launch.parse_prompt` rejects" does not say "set". `parse_prompt(None)` is rejected (candidate:43), so read literally, an older entry with no prompt would be `launch-prompt-invalid` instead of moving on to the kept line. The earlier "a set but invalid prompt" wording rules that reading out, and the tests "the entry prompt beats the kept line" and "no prompt and no `next-steps.md` is `level-unknown`" would fail it. The test bullet also lists the invalid-entry-prompt case twice. | candidate:43, 60, 64 | LOW |

## Adherence summary

- Checked: Constraints line 23; Task 2 (lines 39, 43); Task 4 (lines 60, 64); Task 5 (lines 72, 76); Task 6 (lines 86, 90); SPEC sections 4.1 (`source.md:97-104`) and 5, steps 3 and 4 (`source.md:110-115`); the contract's adopt bullet (`WORKER-CONTRACT.md:420`); `launch.py:33-52`, `stage_steps.py:14-15` and `68-76`, `cycle.py:1985-2016`.
- Prior blocking finding F1: resolved. B1 traced again and not reopened.
- New findings: 0 Blocking, 1 Medium (G1), 1 Note (G2). F2 to F5, M1 to M6, N1 and N2 were not re-reported.
- Not checked: whether "before any classification" puts the `next-steps.md` value check ahead of the kept-line agreement check (either order gives a report row and never an `adopt_show` call, and this revision did not change that wording). Nothing was run.

## Findings block

```findings-v1
{"id": "G1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "a kept line it rejects is skipped, so the resolution falls through to `next-steps.md`", "refs": ["source.md:104", "source.md:112", "src/superclaude/core/WORKER-CONTRACT.md:420", "src/superclaude/cli/issue_watch/cycle.py:1993-2014"], "claim": "An unparsable kept line, which the baseline reported as level-unknown, is now dropped without a report row and the claim can be listed as unadopted from next-steps.md, which conflicts with the spec's 'never a silent skip' under one reading."}
{"id": "G2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "An entry prompt that `launch.parse_prompt` rejects stays `launch-prompt-invalid`", "refs": ["TASK-WF-designSpec-20261204-064630.md:43", "TASK-WF-designSpec-20261204-064630.md:64"], "claim": "The new sentence does not say 'set', so read literally an older entry with no prompt (which parse_prompt also rejects) would be launch-prompt-invalid instead of moving on to the kept line, and the test bullet repeats the invalid-entry-prompt case."}
{"prior": "F1", "status": "resolved"}
```
