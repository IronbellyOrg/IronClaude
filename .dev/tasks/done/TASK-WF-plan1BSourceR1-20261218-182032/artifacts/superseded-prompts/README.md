# Superseded saved prompts

Moved unchanged on 2026-12-21 by the recovery of `refs/qa.md` ("Defective saved prompt (recovery)"), after the `FINAL:` line at line 52 of `progress.md` (state 1af70befc8ee...) flagged them: each differed from the reviewer template in its last lines (a changed "You are not given..." line and a missing "The prior-findings slot above..." line).

| Moved file | Old path | Replacing prompt |
|---|---|---|
| T17-prompt-3-1.md | artifacts/retries/T17/prompt-3-1.md | artifacts/retries/T17/prompt-3-2.md |
| T18-prompt-1-1.md | artifacts/retries/T18/prompt-1-1.md | artifacts/retries/T18/prompt-1-2.md |
| T19-prompt-1-1.md | artifacts/retries/T19/prompt-1-1.md | artifacts/retries/T19/prompt-1-2.md |
| T19-prompt-2-1.md | artifacts/retries/T19/prompt-2-1.md | artifacts/retries/T19/prompt-2-2.md |
| T19-prompt-3-1.md | artifacts/retries/T19/prompt-3-1.md | artifacts/retries/T19/prompt-3-2.md |
| T20-prompt-1-1.md | artifacts/retries/T20/prompt-1-1.md | artifacts/retries/T20/prompt-1-2.md |
| T20-prompt-2-1.md | artifacts/retries/T20/prompt-2-1.md | artifacts/retries/T20/prompt-2-2.md |

One template-exact re-review per task (T17, T18, T19, T20) replaces all flagged prompts of that task: the replacing prompt is one text, saved under the next unused `j` of each affected `k` (T19 has three `k` values and T20 two, so one review is saved under three and two names). The delta, earlier-findings and re-check slots are empty, as the recovery basis says.
The T19 re-review ran twice (the first returned a false pointer in study1-outcome.md line 9, repaired; the second passed); the saved T19 prompt is the second one. A further one-clause note was added to study1-outcome.md line 32 after that review.
