d6077307bb7b30248a0c9d6d4712c79f6bdf97ac
Implementer claims (not evidence):
- stub got --anchor/--since through an optional-flag pre-pass; the strict parser still refuses every other flag.
- The tag route carries the stored anchor into the .new pair; finish refuses a tag-route pair whose anchor differs from the stored one and any anchored pair whose anchor is not 40 hex.
- Both templates got the new keys and lines; the new cases are in tests/skills/test_post_release_anchor.py and test_post_release_manifest.py.
- AC1 to AC3 and AC5 believed met by resolve.py and the templates; AC4 believed met by t3-red.log, t3-red-fix.log and t3-green.log.
- Two regression-guard labels were added during fix passes; one of them is wrong (see review-2.md).
