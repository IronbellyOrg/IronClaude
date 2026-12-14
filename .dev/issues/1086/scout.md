# Scout report

- Mode: create
- Repo: IronbellyOrg/IronClaude
- Written by: issue-worker-t3

## Create

### Repo labels

bug
documentation
duplicate
enhancement
good first issue
help wanted
invalid
question
wontfix
issue-watch:trigger

### Repo issue types

lookup failed: `gh api` rejects `--repo` as an unknown flag; the requested call did not reach GitHub.

### Complexity field

- Field id: Not known yet
- Data type: Not known yet
- Options: Not known yet
- Lookup: lookup failed: `gh api` rejects `--repo` as an unknown flag; the requested call did not reach GitHub.

### Possible duplicates

| Issue | Title | State | URL |
|---|---|---|---|
| #992 | Review Panel: one re-usable panel for spec-panel, reflect and workflow (unifies #549 and #520) | OPEN | https://github.com/IronbellyOrg/IronClaude/issues/992 |
| #1001 | [Review Panel RP-4] Unification plan (decision record) | CLOSED | https://github.com/IronbellyOrg/IronClaude/issues/1001 |
| #1007 | [Review Panel RP-10] Reflect `panel` engine, opt-in | OPEN | https://github.com/IronbellyOrg/IronClaude/issues/1007 |
| #1082 | [FEATURE] The coordinator starts the separate Claude process or headless session a guarded worker needs, and the worker monitors it | OPEN | https://github.com/IronbellyOrg/IronClaude/issues/1082 |
| #520 | [FEATURE] Centralized Review Panel | CLOSED | https://github.com/IronbellyOrg/IronClaude/issues/520 |
| #549 | [FEATURE] Review-Panel Merged Efforts | CLOSED | https://github.com/IronbellyOrg/IronClaude/issues/549 |
| #915 | [FEATURE] Allow agent calls to accept ccsession model IDs as well as standard CC model aliases | CLOSED | https://github.com/IronbellyOrg/IronClaude/issues/915 |
| #916 | [FEATURE] Give agent files an explicit model line (tier ids for the 12 sonnet agents, inherit for the rest) | CLOSED | https://github.com/IronbellyOrg/IronClaude/issues/916 |
| #922 | [DOCS] Update docs/reference/model-aliases.md to describe the current model environment | CLOSED | https://github.com/IronbellyOrg/IronClaude/issues/922 |

- #992 tracks review panel unification across reflect and other callers; related program, not an identified duplicate.
- #1001 records the unification plan and the provisional status of the wonsol panel default; it does not request the environment default change.
- #1007 covers reflect's panel engine and G-Q1 quality comparison, which the supplied description identifies as using anthropic-only; related rollout, not the same fix.
- #1082 covers guarded workers' headless-process launch handoff and records a G-Q1 launch failure and separate model-availability problem; related to the launch question, not a duplicate.
- #520 and #549 are earlier shared-panel and unification efforts superseded by #992; they touch panel selection and reflect integration.
- #915 concerns choosing gateway model IDs and verifying served models for evaluations; it references the review tier configuration, but does not request gateway as the panel environment default.
- #916 concerns agent model-line migration and gateway policy; it does not change the review panel environment default.
- #922 documents gateway model aliases, failover and review seat labels; adjacent documentation, not a duplicate.

PR #623, not an issue, made wonsol the provisional default panel and is the directly related historical change cited in the description: https://github.com/IronbellyOrg/IronClaude/pull/623.

The six requested keyword searches returned no exact match for `select_env anthropic-only` or `SUPERCLAUDE_REVIEW_ENV`; search results are limited to 10 per query and may omit other related issues.
