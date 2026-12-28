09e50d65707f5c369e420f886ea8bb37c91ee397

## spare-case-trigger, first-call-failure-stops

defect: a failed outside call changes what the pilot does next (spare run; identifier stop).
search: grep -n -E 'disproved\(|identifiers' .dev/eval-workspaces/exp-find-then-disprove/ftd/pilot.py
coupled: tests/test_pilot.py call-order and identifier tests
before:
pilot.py: disproved() reads row calls; the stop checks only the second row's reason
after:
60:    """The rows of one pilot, saved after each repeat, and the reply identifiers seen so far."""
82:def disproved(private, cases):
91:    """Make the pilot's calls and return (its rows, the fixed-cost call, the two reply identifiers)."""
123:            identifiers = [_identifier(first), _identifier(again)]
124:            # two replies must carry two identifiers; a call that failed otherwise is left to the report
126:            same = identifiers[0] is not None and identifiers[0] == identifiers[1]
127:            if same or (answered and None in identifiers):
128:                raise Stopped(f"the identical prompt did not get two reply identifiers: {identifiers}")
129:            if not disproved(private, pilots):
135:    return made.rows, fixed, identifiers
