41f707fca60b7b6fa9ab06814391a775adef0fad
Family pr-body-evidence-claim: defect form = a sentence of the pull request body that states a log-line pattern or a cause the evidence does not support.
 command: grep -n -E "TIER|wall that made" .dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pr-body.md
 before: pr-body.md:7 (every named request had a TIER line, Ember included) and pr-body.md:6 ("That is the wall that made the earlier pilot invalid")
 coupled sites: docs/reference/model-aliases.md:79 and the corrections table row for the not-found result, which already say no cause was established.
after: pr-body-evidence-claim
6:- **Agent files: yes.** `model: <tier id or named id>` in `.claude/agents/<name>.md`, then `Agent(subagent_type=...)` with no `model`. The
7:- **Served model proved by the gateway's own record.** For each named request the proxy log shows `REQUEST alias=<id> -> real=<native>` an
15:2026-11-30T21:45:10 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0
18:2026-11-30T21:45:25 TIER tier2b: T2bModel01 -> gpt-6.1-terra; answered status=200 count=0
21:2026-11-30T21:45:45 TIER tier2b: T2bModel04 -> muse-wonder-1.0; answered status=200 count=0
24:2026-11-30T21:46:21 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0
27:2026-11-30T21:46:38 TIER tier2b: T2bModel01 -> gpt-6.1-terra; answered status=200 count=0
30:2026-11-30T21:46:56 TIER tier2b: T2bModel04 -> muse-wonder-1.0; answered status=200 count=0
33:2026-11-30T21:47:07 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0
55:- `docs/reference/model-aliases.md` only (no code, no tests, no skill or command frontmatter, no agent files, no `MODEL-TIERS.md`, no `re
74:- **Question:** (1) The route: can an Agent call carry a ccsession id; if not, the smallest route (env remap of the three aliases, genera
76:- **Between people:** #915, #922 and #926 all edit MODEL-TIERS.md and review-tiers.default.json (same owner, Clay): one pull request or r
