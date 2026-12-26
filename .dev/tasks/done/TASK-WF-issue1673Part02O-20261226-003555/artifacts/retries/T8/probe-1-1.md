2a0812031bcd23bb4f83f827dd5714b8650a21d9
family: round2-commit-count
defect form: the number of commits a pull request reports is taken from the saved read of round 1 when round 1 read that pull request, so a round 2 field rests on a round 1 file
command: grep -n -E -e '_reported_commits\(' -- .dev/eval-workspaces/exp-claim-preflight/collect.py
before:
1481:def _reported_commits(raw, key):
1539:            state = files_state(listed, len(commits or []), _reported_commits(raw, key), states)
coupled sites: .dev/eval-workspaces/exp-claim-preflight/collect.py _round2_records (the only caller of _reported_commits); .dev/eval-workspaces/exp-claim-preflight/collect.py round2 (the reads of round 2, which gains one read of a round 1 pull request under a round2- key); .dev/eval-workspaces/exp-claim-preflight/collect.py files_state (the rule, not touched); .dev/eval-workspaces/exp-claim-preflight/test_collect.py two_round_world and the Task 8 tests.
after:
1481:def _reported_commits(raw, key):
1538:            reported = _reported_commits(raw, "%spr-%d" % (ROUND2_PREFIX, number))
family: round1-leftover-folder
defect form: round2 says a pull request was read in round 1 when a folder raw/pr-N exists, while derive says so when a claim of the collection names it, so the two can disagree
command: grep -n -E -e 'end\.json"\)\.is_file|if number in records|pull_listing\(raw\)' -- .dev/eval-workspaces/exp-claim-preflight/collect.py
before:
1313:def pull_listing(raw):
1524:            if number in records:  # read in round 1
1566:    listing, list_ok = pull_listing(raw)
1696:    listing, _ = pull_listing(raw)
1851:    listing, _ = pull_listing(raw)
1859:        if not (raw / ("pr-%d" % number) / "end.json").is_file():  # not read in round 1
coupled sites: .dev/eval-workspaces/exp-claim-preflight/collect.py derive (the round 1 records, moved into one function both use); .dev/eval-workspaces/exp-claim-preflight/collect.py _round2_records (the same test on the records); .dev/eval-workspaces/exp-claim-preflight/collect.py round2 (the folder test, replaced); .dev/eval-workspaces/exp-claim-preflight/collect.py _collect_round1 (reads the pull requests it finds, not touched); .dev/eval-workspaces/exp-claim-preflight/test_collect.py Task 8 tests.
after:
1313:def pull_listing(raw):
1523:            if number in records:  # read in round 1, or added below for an earlier case
1563:    listing, list_ok = pull_listing(raw)
1708:    listing, _ = pull_listing(raw)
1871:        if number in records:  # read in round 1, by the rule of derive
1879:        if number in records:
