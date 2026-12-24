review: coordinator changes (not a model review)

# Changes the plan for issue 1717 must take in

Source: coordinator message msg_0b47ddcfe0fb, 2026-12-24 (word for word in `.dev/issues/1717/decisions.md`). It carries Decide's recommendation; it is not an owner decision. The list below is the worker's reading of it, checked against the code where it names code.

## Findings

**C1. Blocking (Decision): the open exception (M1) is now answered.** Replace the "Open exception (M1), not approved yet" bullet in Constraints with the answer: KEEP, for normal work only. The owner's words "yes glm to be used as a last resort" cover a review seat launched as `haiku` (the reflect skill's default panel). The pull request names this limit. It is Decide's recommendation relayed by the coordinator, not an owner decision. Remove the wording that no task starts before the exception is accepted and that the approval request must name it, and remove "(one open exception, M1, in Constraints)" from the Goal line, replacing it with the plain limit for a seat launched as `haiku`.

**C2. Blocking (Decision): "review panels never use GLM" is an engineering choice about picking seats.** The plan's Constraints must say so, and must not give it as the owner's rule. The owner's rule without exception is for tests.

**C3. Blocking (Missing): eval runs can reach GLM through `haiku`, and tests have no exception** (owner: "remove glm 5.4 from all testing"). `src/superclaude/cli/eval/claude_process.py` builds the environment of the child `claude` of an eval run in two places, `ClaudeProcessAdapter._build_process` (lines 280-283) and `ClaudeProcessAdapter.build_env` (lines 251-255). Add the work to Task 4: set `ANTHROPIC_DEFAULT_HAIKU_MODEL` to `claude-haiku-5-5` in both, over the value inherited from the workspace, as `tests/paid/harness.py` line 223 does; a value passed in `extra_env` still wins. The three suites that launch `haiku` are `adversarial_merge_consistency.yaml`, `model_capability_matrix.yaml` and `frontier_vs_cheap_combo.yaml` in `src/superclaude/cli/eval/suites/`. Verified fact the plan must state: today `superclaude eval run` starts no child process (`_resolve_executor_factory` in `src/superclaude/cli/eval/commands.py` returns `_NullLifecycleExecutor`), so the pin protects the launch path for when it is wired. Add a test in `tests/cli/eval/test_claude_process_adapter.py` that fails before the change and passes after it: with the parent environment naming another `haiku` model, both the built environment and the `env_vars` handed to `ClaudeProcess` name `claude-haiku-5-5`. Name both files in the list of files outside the issue's allowed list. That list must name every such file: it also misses `src/superclaude/cli/swarm/commands.py`, where Task 2 changes the `ModelPoolTooSmallError` message.

**C4. Blocking (Decision): Task 5 wording.** The documents say, word for word: "GLM is never chosen as a review seat; a seat launched as haiku can still be answered by GLM when every other Tier 2 model has failed." Task 5 must not otherwise promise that no automatic seat or backup can ever be answered by GLM, nor contradict this sentence.

**C5. Blocking (Decision): Task 6.** The plan must call it an engineering choice, not the owner's rule, that a model called by name never falls back to GLM.

## Findings counts

finding_counts: {blocking: 5, label_high: 0, medium: 0, note: 0}
