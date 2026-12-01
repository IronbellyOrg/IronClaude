persona: analyzer
model_class: sonnet
reviewer_confidence_self_reported: 0.85

# Reviewer 1 (analyzer): plan audit for issue 916

## Verdict

FAIL. F1 is a Blocking (Decision) finding. The rest are Medium or Note.

## Findings

F1. Blocking (Decision). The "only `merge-executor` can be overridden" claim is false, and Task 1 makes it an acceptance check.

- Where the claim sits: plan Task 1 acceptance ("The file states that only `merge-executor` among the 32 has a caller that can override the new `inherit` line"); `artifacts/codegraph-grounding.md:22-26`; the review brief.
- Counterexample 1, `implement-retry-adviser` (one of the 32, Task 5): `src/superclaude/skills/sc-implement-protocol/refs/retry.md:187` says "On the fallback ladder the call's `model` is the rung's own alias. On the primary ladder the call's `model` is `opus` for every adviser". Line 189 says `launch` "is the Agent `model` value actually passed". A per-call model beats frontmatter `inherit`.
- Counterexample 2, `troubleshoot-analyst` (one of the 32, Task 5): `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:406` spawns it via `Task` and says "preserve its artifact identity and model override"; line 414 says "If `--models` overrides per-tier, apply (e.g. `hypothesis:opus` forces all hypothesis agents to opus)"; `SKILL.md:39`; `src/superclaude/commands/troubleshoot.md:55` documents `--models` as a "Per-tier model override".
- Why missed: the Grep covered only literal `model: "<alias>"` text; these callers pass the model as a computed value.
- Consequence: Task 1 writes a false inventory file; the spec's item (5) deliverable is wrong; the acceptance criterion would pass while stating something false. Correcting it changes a required acceptance check.
- Fix: Task 1 lists at least these two callers with file and line, and its acceptance criterion says `merge-executor`, `implement-retry-adviser` and `troubleshoot-analyst` have override paths and the list may be incomplete.

F2. Medium. The inventory scope is wider than the plan admits: the 32 agents were not each swept for callers. `src/superclaude/cli/` has `model=` hits only in `eval/claude_process.py`, `reflect/*`, `swarm/commands.py`, which spawn `claude` subprocesses, not named agents. Whether `sc-adversarial` `--agents` or the `sc-brainstorm` model rotation dispatch named agents such as `debate-orchestrator` is not established [INFERRED]. Task 1 should require a per-agent caller check, not a pattern Grep.

F3. Note. Task 9 (`.md:108`) says `Depends on: Task 6` but names `test_every_agent_has_an_explicit_model_outcome`, which Task 8 creates. Practical effect small; the dependency should name Task 8.

F4. Note. `docs/reference/model-aliases.md:3`, `:50`, `:150` also say issue 916 owns migration; they stay true after the change. Task 9's acceptance wording "no longer says issue 916 'owns migration'" should be pinned to line 33.

## What I checked

Agent counts (17 with a model line: 12 sonnet, 2 opus, 3 pins; 50 files minus README minus 17 = 32; task groups 9+7+4+4+8 = 32, every name matches a file); frontmatter shapes of nine sample agents; `test_task_workspace_lifecycle.py:919-923`; helpers and tests in `tests/skills/test_model_alias_policy.py` (line 302 pin test); `inherit` is in `ALIASES`; `sc-adversarial-protocol/SKILL.md:1972` and `sc-recommend/SKILL.md:73` match; `--revagent` concerns `auggie-reviewer` only; `docs/reference/model-aliases.md:33`; `.gitignore` does not ignore `.dev/issues/`. Not checked: issue 932 state and the HTTP 400 claim (outside the repository) [INFERRED].

reviewer_model_self_report: sonnet-class
