# Candidate fixes (Wave 3 index)

All three Tier 2 cards share one diagnosis (calibrated 0.92 each) and one repair place. The variable they converge on (`sys.modules["models"]` replaced by a temporary copy) was observed in this run (tier1-observation.md, captured runs 1 and 2). No two cards assert different mechanisms for the same line, so there is no `split-pending` cluster.

| # | Fix proposal | Supporting cards (calibrated) | Verdict |
|---|---|---|---|
| 1 | Fixture only: in `tests/skills/test_issue_research_runner.py` the always-on fixture `default_config_dir` remembers `sys.modules.get("models")`, yields, then restores it (or removes the entry if there was none). No other change. | tier2-root-cause-analyst (0.92), tier2-refactoring-expert (0.92), tier1 (0.92) | consensus on the mechanism; competing with 2 on scope |
| 2 | Fixture plus guard test: the same fixture change, plus one new test at the end of the same file asserting that `sys.modules.get("models")` is absent or is the repository file. | tier2-quality-engineer (0.92) | competing with 1 on scope (same mechanism) |

Rejected by every card (not debated): a proxy-side change; an always-on pin in the two victim files; restoring every changed `sys.modules` entry.

Wave 4 eligibility: `--depth deep` and two distinct proposals, so the debate runs (quick depth: same diagnosis, the proposals differ only in whether a guard test is added).
