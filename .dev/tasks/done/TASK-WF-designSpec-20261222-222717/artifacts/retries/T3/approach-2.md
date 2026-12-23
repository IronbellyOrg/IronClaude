Implementer claims (attempt 2, the one fix pass after the A1 review):
- Built four tests in tests/docs/test_post_release_docs.py: drift counts and tag fact base, size ranges, old wrong sentences, allowed-tools as pre-approval.
- Chose a line-level allow-list (DRIFT_ALLOWED) because the Constraints let a count stand only when a worker-contract rule id comes with its section heading, or the 500-line advice comes with its skills-page link.
- A1 flagged an allow-list that exempted a line on any one token. The fix pass made each exemption a pair of lookaheads: a WC rule id plus the word "section", or "500 lines" plus the skills URL.
- I believed T3.AC1 (four named functions), T3.AC2 (they fail on the old guide with the expected hits) and T3.AC3 (pinned tests untouched, guide unchanged) were met.
- Not caught: the word "section" is also supplied by the guide's own "[section 7.7](#...)" links, so the first pair is still too broad.
