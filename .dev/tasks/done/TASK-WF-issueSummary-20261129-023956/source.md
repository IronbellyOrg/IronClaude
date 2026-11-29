# Summary: #915 [FEATURE] Allow agent calls to accept ccsession model IDs as well as standard CC model aliases

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/915
- Type: feature
- Complexity: medium (rubric: `refs/claim.md`)
- Effort estimate: 15 hours
- spec-route: design — Medium with stated acceptance criteria; the one open route question is settled by the probe in step 1 and recorded in the pull request (design: Simple or Medium with a stated acceptance criterion; brainstorm: anything else, and always for Complex, which then hands off to `/sc:design`)

Sizing note: the first scout guess was complex. With the scope the story file fixes (see below) the work is a probe, one policy-test rule, documentation, and a pilot choice, all in one area (model selection policy), with no change to the proxy or launcher code and no security or data-migration change. The estimate is 15 hours (range 12 to 20). It rises over 16 hours, and the issue becomes complex, if the probe shows that no supported route exists for an Agent call and a generator for per-run agent files has to be built (about 4 more hours). Accuracy verdict: current (see the accuracy check).

## What the issue asks for

Let a ccsession model id (a tier id such as `claude-gw-tier2`, or a named model id such as `claude-gw-<model>`) be used next to the Claude Code aliases, in agent calls and in agent files, by people, skills and agents alike. The work first establishes whether an Agent call can carry such an id and, if not, adopts the smallest supported route. It also records how failover affects a named id (a named id is not a pin) and how the requested versus the served model is recorded, decides the changes to the alias policy test, and picks the first 3 or 4 models and a very small number of configurations for role evals, with the Decide module as first consumer. The full model matrix is out of scope.

Scope fixed by `.dev/iterations/iteration-3/stories/915.md` and the owner comments on the issue (D1 to D13), which this estimate follows:
- The probe comes first and its route is recorded in the pull request; the probe and the policy test are not headless work.
- The policy test gets one allow-list rule naming the folders where tier ids and named ids may appear (agent files, `src/superclaude/cli/review/data/`, and the eval slot-map data), so #916, #917, #487 and #489 follow one rule.
- The route that launches `claude -p --model` per role is not built unless the owner confirms the headless hold does not cover it; until then the pilot uses the agent-file route only. This estimate carries no time for that route.
- Not in this issue: giving the 32 agents without a `model:` line an explicit `model: inherit` (D3, goes to #916), migrating the 14 alias agents (D13, #916), the reflect default model (D11, #927), and the `docs/reference/model-aliases.md` refresh and `[1m]` alias values (#922, which this work builds on). The three `issue-worker` pins stay exact (D10); `opus` stays on `auggie-reviewer` and `eval-suite-author` (D6); `sc-bare-review` keeps its alias (D7); per-call aliases in skills stay as exceptions (D12).
- Owner answer relayed on 2026-11-29: skills and commands stay alias-only; only agent files and the named data folders accept model IDs. In the pull request record: 'recommended answer applied, Clay can change it'.
- Shared files: the story also edits `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md` and `src/superclaude/cli/review/data/review-tiers.default.json` with #922 and #926; #915 goes first, and no open pull request may touch those two files when it starts.
- Production accepts silent failover (D4); an eval run stops when the served model differs from the requested one (D9). Both belong in the recorded failover rules.

Unverified by the accuracy check and left to the probe: whether an Agent call refuses a named or tier id on the current Claude Code build (the only evidence is a second-hand 2026-11-27 note in #917's spec), whether the company gateway serves `glm-5.4`, `qwen4-max` and `muse-ember-1.0` to this user, and whether the gateway accepts a request for a model in no allowed tier.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `tests/skills/test_model_alias_policy.py` | The policy test: `ALIASES` (line 24), the three issue-worker pins (29-33), `TIER_TEXT_ALLOWED` (38-44), the frontmatter test (83-101). The allow-list rule and any new tests go here. |
| `docs/reference/model-aliases.md` | The alias mapping, the documented Agent-call limit (line 48) and probe limits (line 56). Its test line references are stale; #922 owns the main refresh, so keep this issue's edits to the route, failover and allow-list facts. |
| `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` | `named_fallback` (440-457), failover and park (482-502, tunable at 123-126), the forward-as-sent path for models in no tier (706-711), and the `RESPONSE backend served model=` audit line (1048). Read-only for this issue unless the requested-versus-served record needs a proxy change. |
| `src/superclaude/skills/ccsession-tag/ccsession` | Exports the three alias variables as `claude-gw-tier1a[1m]`, `claude-gw-tier1b[1m]`, `claude-gw-tier2[1m]` (lines 1115-1117). |
| `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md` and `ccsession-models.json` | Tier order and windows, used to choose the first 3 or 4 models; a shared file with #922 and #926. |
| `src/superclaude/cli/review/data/review-tiers.default.json` | Tier file that keeps tier ids as data (already allow-listed); the pilot's configurations can read tier lists from it. Shared with #922 and #926. |
| `src/superclaude/agents/*.md` | Agent frontmatter: 49 agents, 17 with a `model:` line (12 `sonnet`, 2 `opus`, 3 tier pins), 32 with none. Where a tier id or named id would be written for the agent-file route; use scratch agent files for the pilot (the #769 A/B uses the real reviewers). |
| `src/superclaude/cli/reflect/commands.py` | `_DEFAULT_MODEL = "opus"` (line 37); owned by #927, not this issue. |
| `src/superclaude/cli/pipeline/process.py` | The `claude -p` launch path that Route C would use; touched only if the owner lifts the headless hold. |
| Related issues | #916 (refactor agents, blocked by this), #917 (Decide skill, blocked by this), #922 (alias doc refresh), #926 (GLM and Qwen data), #927 (reflect default), #487 and #489 (slot-policy data), #520 and #549 (review panel), #572 and #769 (agent front matter). |

## Analysis

None: the accuracy check found the issue current, so no analysis ran. The checks behind this summary are in `.dev/issues/915/accuracy-check.md`. codegraph and auggie were not used; Grep, Read and read-only `gh` calls were.

## Decided for this work (iteration 3)

- **Question:** (1) The route: can an Agent call carry a ccsession id; if not, the smallest route (env remap of the three aliases, generated agent files, or one `claude -p --model` process per eval role). Step 1 is a probe. (2) The policy-test change: which ids agent files and calls may name, and where the text `claude-gw-tier` may appear (`TIER_TEXT_ALLOWED`, test lines 38-44). (3) How failover and the served model are recorded: D4 says production accepts silent failover; D9 says an eval run stops when the served model differs. (4) The pilot: the first 3 or 4 models and few configurations (separate from Decide's own stage one). (5) Open residue: D1 does not say whether skills and commands may carry ids as well as agent files. Already answered by the owner on 2026-11-27: D1 (partial reversal of the alias-only rule), D3, D6, D7, D10, D11, D12, D13. **Decided:** The owner of this story does the probe first and records the route in the pull request. In the same pull request the policy test gets an allow-list rule that names the folders where tier ids and named ids may appear (agent files, `src/superclaude/cli/review/data/`, and the eval slot-map data), so 916, 917 and 487/489 follow one rule. The probe and the policy test are not headless work and can start now. The eval route that launches `claude -p` per role is built only if the owner confirms the headless hold does not cover it; until then the pilot uses the agent-file route only. Where the answer says the issue owner decides, Clay decides at the start of the story: record the answer here and in the pull request.
- **Scope:** Moved from Iteration 4 into Iteration 3 on 28 Nov 2026.
- **Between people:** #915, #922 and #926 all edit MODEL-TIERS.md and review-tiers.default.json (same owner, Clay): one pull request or run in sequence; #926 records the check once.

### Start-of-story owner answer (2026-11-29)

Skills and commands stay alias-only; only agent files and the named data folders accept model IDs. User relayed Clay's answer and directed immediate continuation. Record in the pull request: 'recommended answer applied, Clay can change it'. Headless execution remains held. Open scope questions use the recommended answer, recorded here and in the pull request, and do not stop work; stop only where the story requires plan approval or findings go to Clay.

## Regeneration feedback, cycle 1

This source extends the original source above after the independent pre-review. Counts {blocking:4,label_high:3,medium:2,note:2} selected regenerate through the workflow helper. The original review and full evidence remain in the superseded package TASK-WF-issueSummary-20261129-000145. Repair only these four blockers, keeping the same product scope:

- M1: Task1 and Task3 scratch project agent files must be copied into staged package artifacts, copies confirmed, and their active .claude/agents copies removed after last use and before final sync/tests. Never write scratch to global agent folders. Discovery limitations are evidence, never a reason to lift the headless hold.
- M2: The proposed src/superclaude/cli/eval/slots/ entry is reserved and UNVERIFIED, not a verified shipped location. The draft framework spec .dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md stores campaign slot files outside src, under .dev/evals/<campaign>/slots/. Retain the conditional entry and its boundary fixtures, qualify its reason and docs, require no directory-existence test, infer no replacement shipped location.
- M3: Add the no-allowed-tier gateway acceptance question to Task1 and its t1-probe record. Use only scratch agent files via Agent(subagent_type) without model override. Prefer a permitted smoke ID that in-my-tiers reports outside current tiers; only if none qualifies may one scratch file use one extra gateway-listed routing alias outside tiers, never raw native IDs. No headless, direct HTTP or environment remap. Record observed response and attributable request/served lines, or evidence-backed inability. Make this attempt in Task1; Task3 reuses the result. No scores on unknown/substituted/unserved responses.
- M4: Task2 needs a separate exact-value map for auggie-reviewer and eval-suite-author, each opus, with checks after exact issue-worker pins and before generic allowance, plus own entry-existence checks. Remove an entry when that named agent is removed. Change no agent model in this story.

Do not repeat the HIGH and Medium findings as unqualified claims in the regenerated plan: unsupported shipped-slot reasoning (M2), omitted scratch lifecycle (M1), missing named owner exception (M4); maintained-ID source/order ambiguity (M5, Medium consumer-unknown); fable addition with no source requirement (M6, Medium consumer-unknown). M5 and M6 are follow-up candidates, not independent repair requests. Generation remains governed by the original requirements rather than treating their suggested alternatives as new requirements. No follow-up issue, production migration, new dispatcher, headless runner or future eval framework is authorized. Notes M7 and M8 do not start a fix pass.
