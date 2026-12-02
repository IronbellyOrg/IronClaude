Plan the Decide first slice and the model-team eval layer from the spec .dev/issues/917/decide-spec.md, applying the corrections in .dev/issues/917/accuracy-check.md

## Revision 1 (regenerated after the reflect review of package TASK-WF-planTheDecideFir-20261201-200523)

Review report: .dev/reflect/pre-TASK-WF-planTheDecideFir-20261201-200523-20261201201439/REPORT.md. Merged findings with evidence: .dev/reflect/pre-TASK-WF-planTheDecideFir-20261201-200523-20261201201439/adversarial/adversarial/merged-verdict.md. The routing rule chose regenerate (13 blocking findings). The old package is archived once this plan passes the gate.

### Blocking findings the new plan must fix

- M-01 (Decision, Tasks 21 and 25): the stage-one eval baseline must be a frozen configuration with every non-judge role on claude-sonnet-5-5 (spec l.375), separate from the production baseline of tier picker ids (spec l.369); record which line governs what.
- M-02 (Decision, Tasks 21, 22, 25): a tier-id request gets no REQUEST proxy-log line; define attribution for tier-id requests (a weaker valid state) instead of unknown and INVALID.
- M-03 (Decision, Tasks 21, 22): define the expected native identity separately from the picker id so "served differs from requested" is defined for tier ids.
- M-04 (Safety, Tasks 23, 25): live eval launches through ClaudeProcess default to permission bypass and all tools; name a per-role tool restriction and test the constructed command.
- M-05 (Decision, Tasks 22 to 25): concurrent judge calls cannot be attributed from a shared log; add a decided rule.
- M-06 (Missing, Tasks 1 to 4): the two engine pull requests go before any Decide code; add a stop point.
- M-07 (Missing, Tasks 20, 26): commands/decide.md breaks tests/recommend/test_routing_refresh.py (_POST_REFRESH_ADDITIONS); cover it.
- M-08 (Missing, Tasks 22, 12): record the digest of the exact bytes given to the reader in models.jsonl.
- M-09 (Missing, Tasks 13, 14): the pack must say at the top when no owner-origin source was supplied.
- M-10 (Decision, Task 25): decide "different vendor" from an explicit vendor field, not the tier file classes map.
- M-11 (Missing, Tasks 15, 25): produce the "one real five-card pack" and its replay data.
- M-12 (Decision, Tasks 19, 22): give the skill a CLI subcommand that writes models.jsonl.
- M-13 (Decision, Task 21): after M-01, the Sonnet configuration varies zero roles; fix the "exactly one varied role" check.

### Text the new plan must not repeat (Medium findings that counted toward the route)

- M-14 agent lookup order (agents project copy first, skills installed first; the version guard hashes the copy the launch selects). M-15 evidence quote check must be strict verbatim for Decide while the engine behaviour stays unchanged. M-16 the no-tools agent form must be confirmed and tested. M-17 picker ids must be checked against the launcher generator. M-18 Task 13 size and the call-cap placement. M-19 effort mechanism for claude -p. M-20 Task 24 card fields. M-21 copy register with deletion triggers. M-22 to M-31 (probe items): comment-id evidence locations, panel judge briefs, quotation against rendered card bytes, legend states OPEN and MOOT and qualifiers, a frozen record copy in the first task that reads it, single writer for checks.json and persisted call count, call-cap default formula, a stored contract for the version guard, effort on tier-id agents, skill frontmatter keys and lint-architecture ordering.

## Revision 2

- Replaces package: TASK-WF-planTheDecideFir-20261201-210207 (archived under .dev/tasks/archive/TASK-WF-planTheDecideFir-20261201-210207/)
- Review report: .dev/tasks/archive/TASK-WF-planTheDecideFir-20261201-210207/artifacts/re-review.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
