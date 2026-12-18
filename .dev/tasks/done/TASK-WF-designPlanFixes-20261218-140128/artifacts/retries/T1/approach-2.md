fa39b222e6d79f99aadbeb89aefc557556ba8b13
(implementer claims, not evidence)
Built: three Coder flags and a repeat guard in parse_flags (common.sh), 32 tests in tests/skills/test_release_testing_build_template.py, three moved numbers in docs/testing/release/a6-baseline.md.
Chose: closed-list flags plus per-call SEEN_FLAGS reset, NO_REPEAT default empty so the existing scripts keep last-value-wins.
Believed met: T1.AC1 by the 27-fail red run; T1.AC2 by the 845-pass run; T1.AC3 by a6-baseline.md:27-29; T1.AC4 and T1.AC5 by common.sh.
Weak spot the review found: the three dash-value tests only check exit 2 and an empty stdout, which the old unknown-argument error also gives.
