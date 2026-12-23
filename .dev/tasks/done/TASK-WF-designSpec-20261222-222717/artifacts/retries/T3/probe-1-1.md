b6bffbe0f97cf82cfd7f33a8395037c286aa52b7
family=drift-allowlist-too-broad
defect form: the allow-list regex exempts a prose line when any one token appears; the Constraints allow a count only when a rule id comes with its section heading, or the 500-line advice comes with its documentation link.
command: grep -nE 'DRIFT_ALLOWED' tests/docs/test_post_release_docs.py
before-output:
570:DRIFT_ALLOWED = re.compile(r"\bWC-\d+\b|code\.claude\.com/docs/en/skills|\b500 lines\b")
609:        and not DRIFT_ALLOWED.search(line)
coupled sites: the comment above DRIFT_ALLOWED (the quoted forms of the Constraints) and the one use inside test_guide_has_no_drifting_counts_or_tag_fact_base.
after:
570:DRIFT_ALLOWED = (
612:        and not any(p.search(line) for p in DRIFT_ALLOWED)
