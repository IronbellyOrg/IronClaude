41f707fca60b7b6fa9ab06814391a775adef0fad
Review one task for spec compliance.

Task brief: ## Task 4: Record the pilot models and result on the reference page

Depends on: Task 2, Task 3

Add a section "Role-eval pilot (issue 915, 2026-11-30)" to `docs/reference/model-aliases.md` after the failover section. It lists the four models with their requested ids and expected native ids, the one role (Decide's grader stand-in on two synthetic cards, nine questions each, gold fixed before the calls), the one configuration (effort and context inherited, not set), the results table copied from `./artifacts/pilot/results.md`, the validity rule (named REQUEST line plus matching served line in the window; INVALID otherwise and new scoring stops), the limits (8 calls, one run, no request id in the log, shared log, baseline attribution weak, Decide module not built, no decision about final model configuration), and the repository path of the package artifacts as a package-relative description rather than an absolute path. Also write the draft pull request body to `./artifacts/pr-body.md`: what changed, the probe and pilot evidence with proxy log lines and timestamps, the corrections to pull request 935, the statement that the Decide module is not built, and what is left of issue 915 (the Decide module and full matrix in issue 917, the agent migration in issue 916, widening the policy to a model in no tier, owner decision), with `Refs #915` and not `Fixes #915` unless every acceptance box of the issue is met. Run `make lint`, `make verify-sync` and `uv run pytest tests/skills/test_model_alias_policy.py tests/skills/test_implement_launch_alias.py -q`.

Acceptance criteria:
- The new section's table has the same 8 rows and outcomes as `./artifacts/pilot/results.json`. [T4.AC1]
- `make lint`, `make verify-sync` and `uv run pytest tests/skills/test_model_alias_policy.py tests/skills/test_implement_launch_alias.py -q` all exit 0. [T4.AC2]
- `./artifacts/pr-body.md` exists, names the evidence files, states what is left of the issue, and uses `Refs #915`. [T4.AC3]
- The section says plainly that the pilot does not choose a final model and that the full matrix and the Decide module remain for issues 917 and 916. [T4.AC4]
Global constraints: ## Constraints

- Do not change skill or command frontmatter, the 32 agents without a `model:` line, the 14 alias agents, reflect's default model, `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md`, `src/superclaude/cli/review/data/review-tiers.default.json`, the proxy or the launcher.
- No headless `claude -p`, no direct HTTP to the gateway, no environment remap. Pilot calls come only from `Agent(subagent_type=...)` in a fresh terminal session started with `orca agent launch --surface terminal`.
- Scratch agent files `.claude/agents/issue915-probe-{base,tier,sol,terra,wonder,ember,sol1m}.md` are gitignored: never stage them, and remove them at the end of Task 2. Every file a test needs is written BEFORE the fresh session starts; a type that is missing in that session is a defect of the setup to fix and rerun, never a result.
- Owner direction of 2026-11-30 (Clay): every model is called through the gateway, and the proof of a call is the proxy log line `RESPONSE backend served model=<native id>` matching the requested model. "INVALID, unscored" is a failure, not a result: an INVALID row is diagnosed, the cause fixed and the pilot rerun (at most 2 reruns of the whole pilot); if a row is still INVALID after that, stop and report a blocker to the supervising session instead of recording it as a finding. Nothing is pushed and no pull request is opened until Task 2 shows the local end-to-end run working.
- Discovery observed on 2026-11-30: a call in the same turn that wrote an agent file said the type was not found; the type was listed as available at the next turn boundary of the same running session. So the wall is "not visible until the next turn", not "never loads". The pilot still runs from a fresh session as directed, and Task 3 states the observed rule exactly (including the one in-session call in `.dev/issues/915/part2/in-session-sol1m.md`), not the stronger claim.
- The route documented in merged pull request 935 (`docs/reference/model-aliases.md`, section "Agent-call limit and agent-file route", and the allow-list text) is re-checked against the real result in Task 3 and every wrong claim is corrected.
- No test is added: the verified facts are behaviour of Claude Code and the gateway, not of repository code, and the existing policy test already allows tier and named ids in agent files. The existing test file must still pass after the docs edits.
- The Decide module (issue 917) is not built. The pilot uses the grader role of Decide as a stand-in on fixed synthetic cards; the docs and the pull request say so.
Start sha: 41f707fca60b7b6fa9ab06814391a775adef0fad
Diff against the start snapshot: pr-body.md changed in lines 6-7 only since the previous review; the docs diff is unchanged. New untracked file: .dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pr-body.md (read on disk). Checks: .dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/t4-checks.log.

== git diff of docs/reference/model-aliases.md against the start of this task ==
diff --git a/docs/reference/model-aliases.md b/docs/reference/model-aliases.md
index c53b1efe9..7df3d65c2 100644
--- a/docs/reference/model-aliases.md
+++ b/docs/reference/model-aliases.md
@@ -121,6 +121,35 @@ For every evaluation attempt, retain requested picker ID, resolved native reques
 
 The proxy logs `REQUEST alias=... -> real=...` on alias resolution. It separately emits `RESPONSE backend served model=...` only when a model field appears in its bounded initial response sample. There is no shared request identifier or guaranteed pairing: do not match concurrent lines by proximity. Missing metadata, a field outside the sample or absent attribution remains unknown. Frontend resolved-model telemetry is not independent backend proof. Never expose credentials or unrelated request bodies while collecting evidence.
 
+## Role-eval pilot (issue 915, 2026-11-30)
+
+This is a small pilot of the agent-file route, not a model ranking and not a choice of a final model configuration. The Decide module of the review engine (issue #917) is not built, so the pilot used a stand-in for its first role, the grader. The full model matrix and the Decide module remain for [issue #917](https://github.com/IronbellyOrg/IronClaude/issues/917); migrating the production agents remains for [issue #916](https://github.com/IronbellyOrg/IronClaude/issues/916).
+
+- **Models (4).** The `sonnet` alias baseline (a tier request that resolves to `claude-sonnet-5-5`), `claude-gw-gpt-6.1-sol` (native `gpt-6.1-sol`), `claude-gw-gpt-6.1-terra` (native `gpt-6.1-terra`) and `claude-gw-muse-wonder-1.0` (native `muse-wonder-1.0`). They are the baseline plus the three models the earlier, unscored pilot tried (Sol, Terra and Wonder), all served through tiers of this workspace. The other stage-one models the owner listed (Ember, GLM, Qwen and the judge panels) are left to the Decide eval.
+- **Role.** The grader: given a synthetic decision card and nine fixed questions, answer `PASS` or `FAIL` for each. Two synthetic cards (one well formed with one planted defect, one flawed on purpose), 18 gold answers written before any call. Cards, questions, gold answers and the scorer are in the plan package `TASK-WF-issue915Part2-20261130-212020` (`artifacts/pilot/`).
+- **Configuration (1).** Default effort and context, inherited and not set.
+- **How it ran.** Scratch agent files in `.claude/agents/`, called with `Agent(subagent_type=...)` and no `model` argument from a fresh terminal session, one call at a time. No headless `claude -p`, no direct HTTP, no environment remap.
+- **Validity rule.** A named-ID call counts only if its time window holds exactly one `REQUEST alias=... -> real=...` line for the model, a later `RESPONSE backend served model=<native>` line with the requested native model, and, for a tier member, a `TIER ... -> <native>; answered status=200` line. Anything else is INVALID, and new scoring stops. The `sonnet` baseline has no `REQUEST` line, so its rows can be at best `VALID-WEAK` (attributed, not proved).
+
+Run 1 had one INVALID row (wonder, card B) because the scorer's window ran two seconds past the call's end and also held the next call's `REQUEST` line. The window was shortened to the call's end and the whole pilot was rerun; run 1 is kept in `artifacts/pilot/run1/`.
+
+Run 2, accepted result (`artifacts/pilot/run2/`, all nine rows valid; the baseline rows are `VALID-WEAK`):
+
+| Requested ID | Expected native | Observed served ID | Evidence source | Card | Outcome | Score (of 9) |
+|---|---|---|---|---|---|---|
+| `sonnet` (baseline) | `claude-sonnet-5-5` | `claude-sonnet-5-5` | served line only | A | VALID-WEAK | 9 |
+| `claude-gw-gpt-6.1-sol` | `gpt-6.1-sol` | `gpt-6.1-sol` | REQUEST, served, TIER lines | A | VALID | 9 |
+| `claude-gw-gpt-6.1-terra` | `gpt-6.1-terra` | `gpt-6.1-terra` | REQUEST, served, TIER lines | A | VALID | 9 |
+| `claude-gw-muse-wonder-1.0` | `muse-wonder-1.0` | `muse-wonder-1.0` | REQUEST, served, TIER lines | A | VALID | 9 |
+| `sonnet` (baseline) | `claude-sonnet-5-5` | `claude-sonnet-5-5` | served line only | B | VALID-WEAK | 9 |
+| `claude-gw-gpt-6.1-sol` | `gpt-6.1-sol` | `gpt-6.1-sol` | REQUEST, served, TIER lines | B | VALID | 9 |
+| `claude-gw-gpt-6.1-terra` | `gpt-6.1-terra` | `gpt-6.1-terra` | REQUEST, served, TIER lines | B | VALID | 8 |
+| `claude-gw-muse-wonder-1.0` | `muse-wonder-1.0` | `muse-wonder-1.0` | REQUEST, served, TIER lines | B | VALID | 7 |
+
+Totals of 18: baseline 18, Sol 18, Terra 17, Wonder 16. A ninth call, to an agent file with `model: claude-gw-gpt-6.1-sol[1m]`, was served by `gpt-6.1-sol` (see "What was observed on 2026-11-30"). Effort and context were inherited, not set, for every row. The log lines with timestamps are in `artifacts/pilot/run2/proxy-window.log` and the rows in `artifacts/pilot/results.md`.
+
+Limits: 8 scored calls and one accepted run (run 1 gave 16, 17 and 17 for the baseline, Sol and Terra, and 17 for Wonder when its INVALID row was rescored with the fixed window, so differences of one or two points are noise); no request id in the log, a log shared with other sessions, and matching by time order; the baseline rows cannot be told apart from the session's own traffic; synthetic cards and a stand-in role, not the Decide module. This pilot does not choose a final model.
+
 ## Known consequences
 
 - **Reflect reviewer diversity.** [count_model_aliases](../../src/superclaude/cli/reflect/runner.py) counts distinct strings across the three alias environment values, falling back to a built-in alias for a blank/unset value. The three suffixed tier requests above count as three. Overlapping tier contents, silent failover and an alias versus an explicit spelling can still reach the same backend: the count does not prove model/provider independence. This page does not prescribe reflect's default; [issue #927](https://github.com/IronbellyOrg/IronClaude/issues/927) owns that change.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pr-body.md b/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pr-body.md
index 3bd44e2da..233308bbd 100644
--- a/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pr-body.md
+++ b/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pr-body.md
@@ -3,8 +3,8 @@
 Part 2 of #915. It settles by live test whether an Agent call can carry a ccsession id, records the supported route, re-checks what pull request #935 documented about that route, and runs a small role-eval pilot of four models with the proxy log's served-model line as proof.
 
 - **Per-call Agent `model`: no.** `Agent(model: "claude-gw-tier2")` is refused at run time with `InputValidationError ... expected one of "sonnet"|"opus"|"haiku"|"fable"` (2026-11-30). Per-call IDs stay alias-only.
-- **Agent files: yes.** `model: <tier id or named id>` in `.claude/agents/<name>.md`, then `Agent(subagent_type=...)` with no `model`. The type is listed from the turn after the file is written, and always in a session started after it exists (a same-turn call said "not found"). That is the wall that made the earlier pilot invalid.
-- **Served model proved by the gateway's own record.** For each named request the proxy log shows `REQUEST alias=<id> -> real=<native>`, then `RESPONSE backend served model=<native>`, then a `TIER ...` line. This includes a model in no tier (`muse-ember-1.0`) and a `[1m]` id.
+- **Agent files: yes.** `model: <tier id or named id>` in `.claude/agents/<name>.md`, then `Agent(subagent_type=...)` with no `model`. The type is listed from the turn after the file is written, and always in a session started after it exists (a same-turn call said "not found"). The earlier pilot's "not found" results may have been this timing; what caused them was not established.
+- **Served model proved by the gateway's own record.** For each named request the proxy log shows `REQUEST alias=<id> -> real=<native>` and then `RESPONSE backend served model=<native>`; for a model that belongs to a tier it also shows a `TIER ...` line. This includes a `[1m]` id and a model in no tier (`muse-ember-1.0`, which has the `REQUEST` and served lines and no `TIER` line, as expected for a model outside every tier).
 - **Pilot:** 4 models, one role (the Decide grader as a stand-in), one configuration, scored, every row valid in run 2. One run-1 row was INVALID because of my scorer's window; I fixed the window and reran the whole pilot.
 
 ## Proxy log evidence (run 2, `artifacts/pilot/run2/proxy-window.log`, local time = proxy clock)

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=T4.AC3 at=.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pr-body.md:7 anchor=.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/probe/smoke-proxy-window.log:79 chk=n,y,n,n family=pr-body-evidence-claim fix=reword pr-body.md:7 so the TIER line applies to tier-member models only, and say Ember had a REQUEST and a served line and no TIER line first=start origin=new: the PR body says every named request showed a TIER line and includes Ember, which had none.

Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
