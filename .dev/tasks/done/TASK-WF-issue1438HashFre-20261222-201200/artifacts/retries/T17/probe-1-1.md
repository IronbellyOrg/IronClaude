01aeb8cf2bc2582dda03f8f9a5b39b828afa9673

## families: consumer-env-override, hardcoded-consumer-command
- Defect form: a test that keeps passing when the consumer's own resolve command changes.
- Search: grep -n -E '_in_env\(|command\(\)|load_panel\("@wonsol"\)' on the two test files
- Coupled sites: both leg_f consumer tests and the reflect profile test.
before:
tests/review/test_review_cross_caller.py:460:def _in_env(args: list[str], env: str) -> list[str]:
tests/review/test_review_cross_caller.py:490:    args, _ = command()
tests/review/test_review_cross_caller.py:493:        got = [r["model"] for r in _resolve(_in_env(args, env))["reviewers"]]
tests/review/test_review_cross_caller.py:512:    command()  # the consumer's instruction file still names its command
tests/review/test_review_panel_reflect_profile.py:241:        pnl.load_panel("@wonsol"),
after:
tests/review/test_review_cross_caller.py:93:    marker = "**Panel-mode steps"
tests/review/test_review_cross_caller.py:97:            "'Panel-mode steps' block yet, only the shadow step"
tests/review/test_review_cross_caller.py:100:    args = _resolve_args(block, "the reflect skill, 'Panel-mode steps' block")
tests/review/test_review_cross_caller.py:460:def _in_env(args: list[str], env: str) -> list[str]:
tests/review/test_review_cross_caller.py:490:    args, as_written = command()
tests/review/test_review_cross_caller.py:492:    assert [r["model"] for r in as_written["reviewers"]] == pinned["anthropic-only"]
tests/review/test_review_cross_caller.py:495:        got = [r["model"] for r in _resolve(_in_env(args, env))["reviewers"]]
tests/review/test_review_cross_caller.py:514:    command()  # the consumer's instruction file still names its command
tests/review/test_review_panel_reflect_profile.py:248:        skill[skill.index("**Panel-mode steps") :], "reflect's 'Panel-mode steps' block"
