"""Grader evaluation study (issue 1438): batches, arms, scoring, freeze and the live runner.

New code only imports from `superclaude.cli.review.decide`; it never edits that package, whose
scorer modules are hash-frozen for issue 917's studies. No full model id string lives in this
package: model ids come from `tests/review/grader_eval/arms.json` and the tier file.
"""
