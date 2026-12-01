# Source for the issue 915 part 2 plan

Read first: `.dev/issues/915/issue-summary.md` (scope, owner decisions D1 to D13, "Decided for this work"), `.dev/issues/915/part2/probe-evidence.md` (probe results of 2026-11-30), `.dev/issues/915/part2/smoke-proxy-window.log` (raw proxy log). Issue: https://github.com/IronbellyOrg/IronClaude/issues/915. Branch `clayphi/issue-915-part2`, from `origin/integration`.

## Situation

Part 1 (pull request 935, merged) shipped the agent-file policy in `tests/skills/test_model_alias_policy.py` and `docs/reference/model-aliases.md`. The closeout of 29 Nov says the issue is NOT done. Left: (a) establish whether an Agent call can carry a ccsession id and build the smallest supported route; (b) agent calls and agent files can name tier ids and named ids the same way for humans and skills; (c) choose the first 3 or 4 models and run role evals with the Decide module of the review engine first (the earlier three-model pilot was invalid and unscored). Pull request 947 (merged) updated model data and shares one check.

## Settled by the probe (do not redo)

- A per-call Agent `model` of `claude-gw-tier2` is refused at run time (`InputValidationError`, only `sonnet|opus|haiku|fable`). Per-call ids stay alias-only.
- Agent files written into a RUNNING session are never discovered, even when `.claude/agents/` already exists. A session started AFTER the files exist discovers them: six scratch files (`base` = `sonnet`, `tier` = `claude-gw-tier2`, `sol` = `claude-gw-gpt-6.1-sol`, `terra` = `claude-gw-gpt-6.1-terra`, `wonder` = `claude-gw-muse-wonder-1.0`, `ember` = `claude-gw-muse-ember-1.0`) all returned receipts through `Agent(subagent_type=...)` with no `model` argument, from a fresh terminal session started with `orca agent launch --surface terminal`.
- The proxy log showed each named request served by the requested model, including `muse-ember-1.0`, which is in no tier. Attribution is by time order only (no request id; log shared with other sessions).
- The six scratch files currently exist in `.claude/agents/` (gitignored, never staged, remove them at the end).

## Deliverables

1. **Docs.** Edit `docs/reference/model-aliases.md` section "Agent-call limit and agent-file route": replace "schema probe, no invalid-schema call was sent, route is documented not proved, fresh launches returned type-not-found" with the verified facts above and the discovery wall (create the file BEFORE the session starts; mid-session files never load). Keep skills and commands alias-only, keep the allow-list and failover sections. Record the no-tier acceptance (Ember, one observation, single user, 2026-11-30). Add a short "Role-eval pilot" section with the chosen models and the result (Deliverable 3).
2. **Test.** Only if code can check a verified fact. Candidate: the policy test already allows tier and named ids in agent files; add a test that every agent file `model:` value that is a gateway id also passes the existing allow-list, only if one is missing. Do not add tests that read documentation text. If none is needed, say so in the plan and add none.
3. **Role-eval pilot (small, valid).**
   - Models (4): baseline alias `sonnet` (resolves to claude-sonnet-5-5 in tier 1b), `claude-gw-gpt-6.1-sol`, `claude-gw-gpt-6.1-terra`, `claude-gw-muse-wonder-1.0`. One role: the grader of Decide (issue 917, not built): given a decision card and nine fixed questions, answer PASS or FAIL per question. One configuration: default effort and context (not set, record as inherited).
   - Fixture: two synthetic public decision cards, one well formed and one flawed in a known way (unexplained internal codes, one option only, bundled decisions), each with nine questions and a gold PASS/FAIL list written before any model call. No private content.
   - Run: scratch agent files (the six above, reused) in a FRESH terminal session started with `orca agent launch --surface terminal`; one call at a time (so no two pilot calls overlap); the child writes each answer to a file with start and end UTC times. No headless `claude -p`, no direct HTTP, no environment remap.
   - Scoring by a small script (stdlib only, asserts): per model, count of answers equal to gold out of 18, plus format validity. A call is VALID only if the proxy log window shows, for named ids, the `REQUEST alias=<id> -> real=<native>` line and a `RESPONSE backend served model=<native>` line in the same window and no other named REQUEST line in the window; for the alias baseline the served `claude-sonnet-5-5` line. Otherwise the call is INVALID and unscored, and new scoring stops (decision D9). The result table keeps requested id, expected native id, observed served id and its source, outcome, score, effort and context as inherited.
   - Artifacts (fixture, scorer, child prompt, raw answers, log windows, results table) go in the plan package `artifacts/` directory, which is staged.
4. **Record.** The model choice and result go in the docs page; the pull request body says what is left of the issue.

## Out of scope

Skill and command frontmatter, the 32 agents without a `model:` line, the 14 alias agents, reflect's default model, `MODEL-TIERS.md`, `review-tiers.default.json`, the Decide module itself, the full model matrix, any headless route, the proxy and launcher code.

## Acceptance of the whole work

- The docs page states the verified route and limits.
- The pilot ran from a fresh session, with a result table whose every row is VALID with a score, or INVALID with the reason.
- `uv run pytest tests/skills/test_model_alias_policy.py`, `make lint`, `make verify-sync` pass; nothing under `.claude/` is staged; the scratch agent files are removed.

## Owner direction (Clay, 2026-11-30, about 3:20 PM Central, relayed in the session; replaces softer wording above)

Every model runs through the gateway; a ccsession id identifies a gateway model. The earlier pilot was skipped because agent types written mid-session were invisible; that must never happen again. Create every file the test needs, put it where a session loads it, start a fresh session that sees it, and prove the call worked with the gateway's own record of the served model (the proxy log line `RESPONSE backend served model=...`) matching the model requested. "INVALID, unscored" is a failure, not a result. Do not push or open a pull request until a local end-to-end test shows it working. Then re-check the route documented in merged pull request 935 against the real result and correct any claim that was wrong. Put the evidence in the pull request. If a test truly cannot run, that is a blocker: tell the supervising session, do not skip it.

## Observation added 2026-11-30 21:26 (supersedes "never discovered" above)

A file written in a turn is not callable in that turn; the harness listed it as available at the next turn of the same running session (`.dev/issues/915/part2/in-session-sol1m.md`). The `[1m]` suffix in an agent file's `model:` was accepted and served as the named model. The pilot still runs from a fresh session as directed.
