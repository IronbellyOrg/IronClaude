d6077307bb7b30248a0c9d6d4712c79f6bdf97ac
family=unlabelled-regression-guard
defect form: a new test case that already passes on the start code is not labelled as a regression guard
search: grep -n -F -e anchor-bad-ref -e anchor-version-unknown -e 'regression guard' -e 'Regression guard' tests/skills/test_post_release_manifest.py
before:
783:        id="anchor-bad-ref",
789:        id="anchor-version-unknown",
coupled sites: the two anchor shape params in the _SHAPE_CASES list of tests/skills/test_post_release_manifest.py; the labelled guards in tests/skills/test_post_release_anchor.py
after:
779:    # Regression guards: the two `anchor` cases below already hold on the code before this task
785:        id="anchor-bad-ref-regression-guard",
791:        id="anchor-version-unknown-regression-guard",
