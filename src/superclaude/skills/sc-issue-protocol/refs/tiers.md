# Model tiers and worker pinning

Loaded before the first worker spawn of either mode.

Spawn workers with `subagent_type: issue-worker-t<N>` and never pass the `model` parameter.

Workers are the agent files `~/.claude/agents/issue-worker-t3.md`, `~/.claude/agents/issue-worker-t2.md` and `~/.claude/agents/issue-worker-t1.md`; Claude Code reads the project `.claude/agents/` copy first when one exists. Workers run `/sc:analyze` by following `~/.claude/commands/sc/analyze.md` (project `.claude/commands/sc/analyze.md` in a checkout).

## Tier map (default D3)

| Tier | Picker ID pinned in agent frontmatter | Agent | Used for |
|---|---|---|---|
| T3 | `claude-gw-tier2b` | `issue-worker-t3` | the first lookup on every claim and create (B13), including the create related-issue scripts (it runs them and records their counts; it never reads an issue body); quick-depth issue body |
| T2 | `claude-gw-tier2` | `issue-worker-t2` | accuracy check and summary on simple and medium claims; flag choice at quick depth when a flag is missing; validation of user-given flags at standard depth; standard-depth body. Next-step chains for simple work (B14) |
| T1 | `claude-gw-tier1b` | `issue-worker-t1` | accuracy check and summary on complex claims; flag choice at standard and deep depth when a flag is missing; the independent flag variant for the deep adversarial check; deep body. Next-step chains for medium and complex work (B14) |
| T2 | `claude-gw-tier2` | `issue-estimator` | the estimate job of claim Wave 4, step 4b. No fallback: a spawn failure is recorded as `estimate job: <failure cause>`, is never `E-TIER-UNAVAILABLE` and never stops the claim |
| none (a named model) | `claude-gw-qwen4-max` | `issue-allowed-files` | the claim-time allowed-files finder (claim Wave 4). No fallback by the skill: a failure is `allowed files unchecked: <cause>`, never `E-TIER-UNAVAILABLE` and never a STOP. The model was chosen by the eval of issue 1616 |

## Screening and judging agents without Bash (create Waves 1a and 1b)

The related-issue screen and judgement read issue text written by other people, so they never run on a worker that holds the Bash tool. They run on one Bash-free agent, `issue-judge-t2` (`tools: Read, Grep, Glob`: no Bash and no Write, because a Write tool cannot be limited to one path), pinned to `claude-gw-tier2` at every depth. The depth does not change the check: every issue is screened and every flagged issue is judged by the same agent and model at quick, standard and deep.

Why one tier: the check was measured on all three tiers on 2026-12-01 (14 real pairs of overlapping issues of this repo, each new issue checked against the other 381; `.dev/issues/963/measure/RESULTS.md` in the issue 963 worktree). Every tier found the existing issue in every finished run. Tier 2 (`claude-gw-tier2`, GPT-6.1 Sol) named the most real overlaps as Overlap (4 of 14, against 1 of 13 for Tier 2b and 2 of 14 for Tier 1b) and never stopped a run; Tier 2b stopped one run of 14 with quotes that were not in the texts, and Tier 1b took about twice the tokens and time of Tier 2 without better rulings. A run on Tier 2 took a median of 83 s and 1.1 M input tokens (most of it the fixed start-up context of its 10 to 13 agent runs).

The agent runs both jobs: "related-issue screen" (one spawn per index part, Wave 1a) and "related-issue judgement" (one spawn per judge group, Wave 1b), with `subagent_type: issue-judge-t2` only, never the `model` parameter, and no fallback. It writes no file: each reply is text that the orchestrator saves and checks with a script (`refs/create.md`, Waves 1a and 1b).

Picker IDs are written without the `[1m]` context suffix (default D19). The worker name `issue-worker-t3` is a label, not the ccsession tier: since the 2026-11-12 owner decision (issue 488) it is pinned to ccsession Tier 2b (GPT-6.1 Terra first), the model order it had before Tier 3 was cut to GLM-5.3 and Qwen3.8 Max.

## Why the pin lives in frontmatter

Verified against the Claude Code subagent docs (`https://code.claude.com/docs/en/sub-agents`, read 2026-11-04):

1. Claude Code resolves a subagent's model in this order: the Agent call's `model` parameter, then the agent file's `model:` frontmatter, then `CLAUDE_CODE_SUBAGENT_MODEL`, then the main session's model.
2. The Agent call's `model` parameter accepts only the aliases `sonnet`, `opus`, `haiku`, `fable`. It cannot carry a picker ID, and if passed it overrides the frontmatter.
3. Frontmatter `model:` accepts an alias, a full model ID (the same values as the `--model` flag) or `inherit`.
4. The `haiku` alias follows `ANTHROPIC_DEFAULT_HAIKU_MODEL`. Inside a ccsession tier workspace the launcher sets that variable to `claude-gw-tier2` when the owner may use tier2 (`docs/reference/model-aliases.md`); otherwise, and outside a tier workspace, it follows the inherited `ANTHROPIC_DEFAULT_HAIKU_MODEL`. Either way, "spawn with haiku" does not guarantee the T3 tier.

So each tier has its own agent file whose `model:` is the picker ID, and the spawn passes only `subagent_type`. The only fallback is from `issue-worker-t1` to `issue-worker-t2` (below): it switches to a sibling agent file with its own pin, so it never uses an alias and never needs the `model` parameter.

An installed mod whose `agent.spawn` hook sets a model overrides the pin (same docs page). The skill does not try to detect this; if a worker is served by the wrong model, look there first.

## `E-TIER-UNAVAILABLE` (default D4)

## T1 -> T2 fallback

Users in the Coder role Member see only tiers 2 to 4, so the ccsession proxy answers a request for `claude-gw-tier1b` with HTTP 400 `invalid_request_error` (message starts `ccsession tier1b:`). If a spawn of `issue-worker-t1` fails because its picker ID (`claude-gw-tier1b`) is not served to this user (the API error says the tier is not available or allowed, or the picker ID is not served), retry the same job exactly once with `subagent_type: issue-worker-t2`: same job, same inputs, same output paths, and still no `model` parameter. The spawn prompt of the retry names the line below and the files to put it in. If that run succeeds, continue as normal. The file the T2 worker writes says in its first lines:

```text
Handled by issue-worker-t2 (tier 2): tier1b is not available to this user.
```

In claim mode the line is also shown in the posted accuracy-check comment (optional line of `templates/accuracy-check-comment.md`) and in `issue-summary.md`; in create mode it goes in `flags.md` or `draft-notes.md`, whichever file the job writes. The fallback runs once per job and only for T1. There is no fallback for T3 or T2.

## `E-TIER-UNAVAILABLE` (default D4)

If a spawn of `issue-worker-t3`, `issue-worker-t2` or `issue-judge-t2` fails because its picker ID is not served (for example, outside a ccsession tier workspace), or the T2 fallback run itself is not served, STOP `E-TIER-UNAVAILABLE`, naming the agent file and the picker ID, for example:

```text
E-TIER-UNAVAILABLE: ~/.claude/agents/issue-worker-t3.md pins claude-gw-tier2b, which this session cannot serve.
```

There is no alias fallback (no retry with the `haiku`, `sonnet` or `opus` alias): a fallback to `haiku` follows `ANTHROPIC_DEFAULT_HAIKU_MODEL` and can land on a model of another tier or family than the pin, which defeats B13.

`tests/skills/test_model_alias_policy.py` enforces these frontmatter `model:` rules (`docs/reference/model-aliases.md`): the three issue workers, the issue judge, the issue estimator and the allowed-files finder pin the exact picker ID of their row above; the two owner exceptions `auggie-reviewer` and `eval-suite-author` name `opus`; `audit-scanner` names `claude-gw-tier1b`; every agent file states an explicit `model:` outcome; skill and command files that have a `model:` line name an alias; and any other agent may name an alias, `inherit`, a known tier picker ID or the picker ID of any non-image gateway model. What is only true today, and is not enforced by that test: the other agents among the 12 that once said `sonnet` (`audit-analyzer`, `audit-comparator`, `audit-consolidator`, `audit-validator`, `confidence-calibrator`, `eval-docs-loader`, `eval-run-reporter`, `evidence-validator`, `reflect-reviewer`, `reuse-auditor` and `workflow-reviser`) also pin `claude-gw-tier1b`, and the remaining agent files say `inherit`.

## Next-step tier (defaults D6 and D25)

The tier for the user's next-step chain is written into `next-steps.md` as its first line: `/model claude-gw-tier2` for simple work, `/model claude-gw-tier1b` for medium and complex work; the line also says to use `claude-gw-tier2` when `claude-gw-tier1b` is not in the user's `/model` list. The user runs the chain in their own session (B2, B14).
