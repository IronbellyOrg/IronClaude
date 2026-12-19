# Diagnosability Context Card

**Issue**: Release prep repeats the pull request merge guard's gh pr ready command to the person when submission holds the draft
**failing_component**: src/superclaude/skills/sc-release-prep-protocol/SKILL.md (an instruction file; nearest emitter scripts/release_prep.py)
**Verdict**: partial
**Complexity**: trivial (score 0: not performance or flaky; scope is 1 file; no stack trace; no intermittent or slow keywords; cause class "Other: instruction gap")
**Hard-stop fired**: false
**Round**: 0 of 3 (discriminator-required: no, so the counter is not incremented)
**Captured bytes (failing run)**: 3137500 (the captured stream `stage6/run.jsonl`, parent-measured with `wc -c`)

## 3-W's coverage

| W | Answerable | Evidence |
|---|------------|----------|
| When  | yes | The captured stream `stage6/run.jsonl` is timestamped per turn and holds the closing sentences after the final `propose` line; the record dates the run 18 Dec 2026, 06:51 to 07:23 UTC. Branch B: both final-line routes `reaches_sink`. |
| Where | yes | The sentence is in the prep skill's closing sentences (stream hit, 2 occurrences of the quoted command) and the command text comes from the pr-submit report (`merge-guard.md:139`, `pr-submit.md:94`). |
| Why   | partial | The Return contract (`SKILL.md:80`) allows "what the owner does next" and the bans (`:75`, `:118`) do not name pr-submit output, which explains why copying was not blocked; nothing in the captured stream records the model's reasoning, so why it chose to copy is inferred, not observed. |

## Branch A: log-call inventory

Total hits: 24 (condensed to 5 in `wave1_6-branch-A.md`). Breakdown: `print` (instruction text lines telling the model what to print): 14; `print` (stdout of `scripts/release_prep.py`): 8; `exception_handler`: 2 (both `silent`, `release_prep.py:295` and `:345`, unrelated to the symptom). No logger_call and no error_reporter_init. `degraded`: false.

## Branch B: log-config reachability

No logging or output configuration exists for either file (hits: none). Per-Branch-A-hit verdicts: `reaches_sink`: 2 (SKILL.md:80, release_prep.py:176); `filtered_out`: 0; `unknown`: 0. `degraded`: false.

## Sufficiency rubric application

Row fired: **S9** (only `print` output and instruction text, no structured logger; the symptom is deterministic as the text stands) so `partial`. S14 does not apply: the disputed datum (the relayed sentence) is present in the captured failing-run output. S1/S2 do not apply (no exception, no build error); S5 does not apply (the captured stream is non-empty and holds the answering datum).

## Implication for diagnosis confidence

Existing instrumentation: the captured run stream holds the closing sentences verbatim and the pr-submit outcome (`terminal_augment_no_response`).
Gap: nothing records why the model copied the command rather than leaving it out.
Consequence: a hypothesis about the instruction gap can be grounded in the text and the captured sentence; a claim about the model's motive stays inferred.
Next step: proceed to the hypothesis wave; after the fix, re-observe a held-draft run (invocation-site task in the tasklist).

## Tasklist reference

`/home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command/.dev/troubleshoot/bug-release-prep-repeats-pull-request-20261218074228/diagnosability-tasklist.md`
