review: 2 of 4

# Re-review of the revised plan for issue 1717 (stop choosing GLM automatically)

Candidate: `/home/coder/workspaces/worktrees/IronClaude/issue-1717/.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261224-192903/TASK-WF-issueSummaryR2-20261224-192903.md`

All five required changes are in the plan. One of them (C3) added an instruction that, followed as written, makes a test fail that the plan itself requires to pass. That is the only blocking finding, and the fix is one sentence.

## Step 1: evidence block

These lines come from the supplied `diff -w` output. I compared them by eye with full reads of both files and found no swapped roles.

**BEFORE (baseline)**

```
< slug: TASK-WF-issueSummaryR2-20261224-192212
< Goal: No automatic review seat or review backup is a GLM model (one open exception, M1, in Constraints), no panel seats a large model twice, an ordinary tier request reaches GLM only as the last resort, and GLM still works when someone names it.
< - Open exception (M1), not approved yet: the `haiku` reflect reviewer in the known limits above can be answered by GLM, although review panels must never use GLM, as a seat or as a backup (`.dev/issues/1717/decisions.md`). Only the approval of this plan accepts it; no task starts before that approval. The approval request names this exception and says that refusing it sends the plan back for work that closes it (R1:F1).
< Update `docs/reference/review-panel-live7.md`: the `tier3` stand-ins and the `stand_in: true` mark; a panel needing two Tier 3 seats fills the second from Tier 2; no automatic seat or backup of a panel is a GLM model; no large model is seated twice and which may repeat; the stop message, and that an older custom tier file needs `environments.gateway.stand_ins.tier3`; only seats are guaranteed distinct, and a seated Qwen 4 Max can have no backup; and the section on seating models in tests and evals, which today says the panel code does not refuse a doubled seat. Give the owner's rule as his rule "in tests and evals", and call the refusal in normal work an engineering choice.
< Update `docs/reference/model-aliases.md`: GLM is never picked automatically for a review seat, and naming it still works.
< - No sentence attributes the normal-work refusal to the owner, and no sentence promises that no review can ever reach GLM.
< - `named_fallback`, the backup list of a model requested by name, leaves GLM out unless the requested model is a GLM model. Review seats are called by name, so this is what keeps GLM from backing one up.
```

**AFTER (candidate)**

```
> slug: TASK-WF-issueSummaryR2-20261224-192903
> Goal: No automatic review seat or review backup is chosen as a GLM model (a seat launched as `haiku` can still be answered by GLM when every other Tier 2 model has failed; C1), no panel seats a large model twice, an ordinary tier request reaches GLM only as the last resort, and GLM still works when someone names it.
> - Exception (M1), answered KEEP, for normal work only: the owner's words "yes glm to be used as a last resort" cover a review seat launched as `haiku` (the reflect skill's default panel). The pull request names this limit. This is Decide's recommendation relayed by the coordinator, not an owner decision (C1).
> - "Review panels never use GLM" is an engineering choice about picking seats, not the owner's rule. The owner's rule without exception is for tests (C2).
> - `src/superclaude/cli/swarm/commands.py`: the `ModelPoolTooSmallError` message (C3).
> - `src/superclaude/cli/eval/claude_process.py` and `tests/cli/eval/test_claude_process_adapter.py`: the `haiku` model of an eval run (C3).
> Eval runs can reach GLM through `haiku`. In `src/superclaude/cli/eval/claude_process.py`, set `ANTHROPIC_DEFAULT_HAIKU_MODEL` to `claude-haiku-5-5` in both `ClaudeProcessAdapter._build_process` and `ClaudeProcessAdapter.build_env`, over the value inherited from the workspace, as `tests/paid/harness.py` line 223 does; a value passed in `extra_env` still wins. The three suites that launch `haiku` are `adversarial_merge_consistency.yaml`, `model_capability_matrix.yaml` and `frontier_vs_cheap_combo.yaml` in `src/superclaude/cli/eval/suites/`. Today `superclaude eval run` starts no child process (`_resolve_executor_factory` in `src/superclaude/cli/eval/commands.py` returns `_NullLifecycleExecutor`), so the pin protects the launch path for when it is wired (C3).
> 
> - A test in `tests/cli/eval/test_claude_process_adapter.py` fails before the change and passes after it: with the parent environment naming another `haiku` model, both the built environment and the `env_vars` handed to `ClaudeProcess` name `claude-haiku-5-5`, and `uv run pytest tests/cli/eval/test_claude_process_adapter.py` passes (C3).
> - Start state: none, reads no runtime id at start: src/superclaude/cli/eval/claude_process.py:284
> Both documents say, word for word: "GLM is never chosen as a review seat; a seat launched as haiku can still be answered by GLM when every other Tier 2 model has failed." (C4)
> 
> Update `docs/reference/review-panel-live7.md`: the `tier3` stand-ins and the `stand_in: true` mark; a panel needing two Tier 3 seats fills the second from Tier 2; no large model is seated twice and which may repeat; the stop message, and that an older custom tier file needs `environments.gateway.stand_ins.tier3`; only seats are guaranteed distinct, and a seated Qwen 4 Max can have no backup; and the section on seating models in tests and evals, which today says the panel code does not refuse a doubled seat. Give the owner's rule as his rule "in tests and evals", and call the refusal in normal work an engineering choice.
> Update `docs/reference/model-aliases.md`: naming GLM still works (C4).
> - No sentence attributes the normal-work refusal to the owner.
> - Both documents hold the sentence quoted above word for word, and no other sentence promises that no automatic seat or backup can ever be answered by GLM, or contradicts it (C4).
> - `named_fallback`, the backup list of a model requested by name, leaves GLM out unless the requested model is a GLM model. Review seats are called by name, so this is what keeps GLM from backing one up. That a model called by name never falls back to GLM is an engineering choice, not the owner's rule (C5).
```

## Prior findings

- **C1 (the open exception is answered): resolved.** Constraints now gives KEEP for normal work only, quotes the owner, says the pull request names the limit, and marks it as Decide's recommendation. The "no task starts before approval" text is gone, and the Goal line gives the plain limit.
- **C2 (engineering choice, not the owner's rule): resolved.** Constraints says so and keeps the owner's rule for tests.
- **C3 (the `haiku` model of eval runs): resolved as asked.** The change, the three suites, the "starts no child process" fact, the test and the file list entries are all there. The added text brings in F1 and F2 below.
- **C4 (document wording): resolved.** The sentence matches word for word. The two broader promises are gone, and a criterion forbids contradicting text.
- **C5 (a model called by name never falls back to GLM): resolved.** Task 6 calls it an engineering choice.

## Findings

**F1. Blocking (Decision): Task 4's new model name breaks a test that Task 5 requires to pass. origin=changed**

- **What the plan says:** Task 4 says to set the variable to `claude-haiku-5-5` in `src/superclaude/cli/eval/claude_process.py`, "as `tests/paid/harness.py` line 223 does". That line writes the name directly as text in the code.
- **What fails:** `test_python_selection_constants_are_not_full_model_ids` (`/home/coder/workspaces/worktrees/IronClaude/issue-1717/tests/skills/test_model_alias_policy.py:332-354`) scans every Python file under `src/superclaude`. It rejects any string starting with `claude-haiku-` and a digit.
- **Why nothing exempts it:** the exception list (lines 136-138) holds only `case_audit.py`. The harness is not affected because it is under `tests/`.
- **Affected check:** Task 5's criterion "`uv run pytest tests/review/ tests/skills/test_model_alias_policy.py` passes", and the full suite before the commit. Task 4's own test commands do not run this test, so Task 4 would look finished.
- **Why blocking:** the text as written cannot pass a check the plan states. The previous round graded the same fault in Task 3 as Medium (R2:M4), and Task 3 now avoids it with "so no new model literal". Task 4 has no such words.
- **Fix, either one:**
  - Reuse `case_audit.READER_MODEL`, as Task 3 does. I found no import from the review code back into `superclaude.cli.eval`, so a circular import looks unlikely.
  - Add `claude_process.py` to the exception list with a reason, and add `tests/skills/test_model_alias_policy.py` to the plan's list of outside files.

**F2. Medium: the pin does not clearly cover the three suites the plan names. origin=changed**

- **The claim:** Task 4 says "the pin protects the launch path for when it is wired".
- **What the code says:** all three suites are marked `no_pty: skip`, and two say outright that they drive `claude` through the terminal harness (`adversarial_merge_consistency.yaml:50-53`, `frontier_vs_cheap_combo.yaml:28-29`). That harness is `PtyDriver`, a separate way to start `claude` (`claude_process.py:45-63`).
- **The gap:** `PtyDriver` takes its own environment, and its documentation tells callers to pass `HomeIsolation.env()` (`pty_driver.py:108-111`), which would not hold the pin.
- **Why not blocking:** nothing launches today, and the future launcher could still use the adapter's `build_env()`. The change is also in the exact place the coordinator asked for.
- **Fix:** narrow the sentence to the `ClaudeProcessAdapter` path, and say that the terminal path must take its environment from `ClaudeProcessAdapter.build_env()` when it is wired.

**F3. Note: "a value passed in `extra_env` still wins" has no test. origin=changed**
The new criterion covers only the inherited value. One more assertion in the same test would cover it.

**F4. Note: `source.md` still holds the old wording. origin=unchanged**
Line 91 of the candidate's `source.md` says "Tests and review panels never use GLM, as a seat or as a backup". The changed Constraints line "is an engineering choice about picking seats, not the owner's rule" corrects it, and so does `decisions.md`, so no one is misled about what to build.

## What I checked

- **The eval change works in both places.** `ClaudeProcess.build_env` copies the parent environment and then applies the values it is given (`src/superclaude/cli/pipeline/process.py:178-183`). A pin placed before `extra_env` therefore beats the workspace value and loses to `extra_env`. Both edits are needed, because each method builds its own set of values.
- **The new test would fail before the change.** Today `build_env()` returns the parent's `haiku` value, and the values handed to `ClaudeProcess` have no such key. The test can read them from `_extra_env_vars` (`process.py:117`) or by replacing the class.
- **The facts quoted in Task 4 are correct:** harness line 223, exactly three suites that launch `haiku`, `_resolve_executor_factory` returning `_NullLifecycleExecutor`, and line 284 of `claude_process.py`.
- **The file list additions are correct.** `ModelPoolTooSmallError` is in `src/superclaude/cli/swarm/commands.py:618`. None of the three added files is in the issue's allowed list.

I had read-only tools, so I ran no tests, did not recompute the file hash and did not run the `grep` self-check. F1 comes from reading the test's code, not from seeing it fail.

## Findings block

```findings-v1
{"prior": "C1", "status": "resolved"}
{"prior": "C2", "status": "resolved"}
{"prior": "C3", "status": "resolved"}
{"prior": "C4", "status": "resolved"}
{"prior": "C5", "status": "resolved"}
{"id": "F1", "severity": "CRITICAL", "blocking": true, "category": "unpassable-check", "anchor": "set `ANTHROPIC_DEFAULT_HAIKU_MODEL` to `claude-haiku-5-5` in both `ClaudeProcessAdapter._build_process` and `ClaudeProcessAdapter.build_env`", "anchor2": "`uv run pytest tests/review/ tests/skills/test_model_alias_policy.py` passes.", "refs": ["C3", "Task 4", "Task 5"], "claim": "origin=changed; Decision: writing the model name directly in claude_process.py, as the cited harness line does, makes test_python_selection_constants_are_not_full_model_ids fail, so Task 5's acceptance check and the full suite cannot pass."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "so the pin protects the launch path for when it is wired (C3)", "refs": ["C3", "Task 4"], "claim": "origin=changed; the three named suites are marked for the terminal harness (PtyDriver), which takes its own environment, so a pin in ClaudeProcessAdapter alone does not clearly protect them."}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "a value passed in `extra_env` still wins", "refs": ["C3", "Task 4"], "claim": "origin=changed; no acceptance criterion tests that a value passed in extra_env still wins over the pin."}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "is an engineering choice about picking seats, not the owner's rule", "refs": ["C2", "source.md"], "claim": "origin=unchanged; line 91 of source.md still says review panels never use GLM as a seat or backup, which this changed Constraints line corrects."}
```

verdict: FAIL
