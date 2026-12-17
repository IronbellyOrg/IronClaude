# Description given to /sc:issue --create

The review panel's environment (the `--env` option of `superclaude review panel resolve` and the variable `SUPERCLAUDE_REVIEW_ENV`) does not default to `gateway` everywhere. The owner's rule, 2026-12-02: gateway must ALWAYS be the environment unless someone explicitly asks for another, and the review panel must never default to Anthropic-only or Claude stand-in models.

Evidence: the audit `.dev/issues/review-env-audit.md` (copied to `audit-source.md` in this folder). Verdict: DEFAULT IS GATEWAY EVERYWHERE: no.
- `select_env` in `src/superclaude/cli/review/panel.py:505-514` falls back to the literal "anthropic-only" unless the unrelated variable `T3Model01` is set.
- `src/superclaude/skills/sc-reflect-protocol/SKILL.md:340` (and the panel-engine step at about line 362) hard-code `--env anthropic-only`.
- `review-tiers.default.json`: the anthropic-only block defines Haiku stand-ins for tier5b and tier5c, and the alias tier5a falls back to claude-sonnet-5-5 in every environment. These entered together in commit 7f93c0d9f on 2026-11-17 (pull request 623, the change that made wonsol the provisional default panel). Because of this, `@wonsol` resolves to sonnet and haiku (third seat skipped) in the default path, but to muse-wonder-1.0, gpt-6.1-sol and muse-ember-1.0 under gateway.
- Tests pin the old default: `tests/review/test_review_panel.py:331-341`, `tests/review/test_review_cli.py:103-109`, `tests/cli/reflect/test_shadow_skill_contract.py:246`, `tests/cli/reflect/test_shadow_exit_script.py:27`.
- Also: panel descriptions and `docs/reference/review-panel-live7.md` treat anthropic-only as the reference case; the G-Q1 runner of issue 1007 uses anthropic-only.

Required: make gateway the default everywhere; keep anthropic-only only as an explicit opt-in; decide the tier5a Claude fallback with the owner. Open technical question for the plan: in the gateway environment the launch map is empty, so reflect's panel engine may not be able to launch non-Claude reviewers; the plan must establish how reviewers on muse-wonder-1.0, gpt-6.1-sol and muse-ember-1.0 are launched and how the served model is proven (the gateway accepts those names directly; probe 2026-12-02: each served under its own name).

Flags: --mode bug --type cli --depth quick.
