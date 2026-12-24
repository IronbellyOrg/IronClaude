Implementer claims.
- Added leg F to tests/review/test_review_cross_caller.py: pinned reviewer lists per consumer and environment, grader family checks, an anthropic-only stand-in test, and pinned Decide templates.
- Added one reflect Tier 2 test to tests/review/test_review_panel_reflect_profile.py; the fix pass made it read reflect's own command.
- AC1: believed met through the pins. AC2: tests/review passes, nothing pinned edited.
- Why this way: reused the file's existing _reflect_panel_engine helper, which skips when the Panel-mode block is absent.
