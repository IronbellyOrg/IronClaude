35c6a4f3531bce11b864c61da3b07f266c4220e8
family: reader-pr-state-history
defect form: Block 4 of a reader case file prints, of a pull request's times, only its creation time and its state at the cutoff, so a close and a later reopening before the cutoff cannot be seen
command: grep -n -E -e '"(Created|State at the cutoff|Open from)[: ]' -- .dev/eval-workspaces/exp-claim-preflight/collect.py
before:
1114:        "Created: %s" % record["created"],
1115:        "State at the cutoff: %s" % _state_at(record, cutoff),
coupled sites: .dev/eval-workspaces/exp-claim-preflight/collect.py:1080-1092 (_state_at, the only other reader of the open intervals for a reader file); .dev/eval-workspaces/exp-claim-preflight/collect.py:819-829 (open_intervals, the one place that builds them, not touched); .dev/eval-workspaces/exp-claim-preflight/test_collect.py (the Task 6 tests of Block 4, which get a pull request closed before T and reopened after T).
after:
1124:        "Created: %s" % record["created"],
1125:        "State at the cutoff: %s" % _state_at(record, cutoff),
1130:            lines.append("Open from %s %s" % (start, "to %s" % end if shut else "on"))
family: reader-comment-field
defect form: a timeline event of the kind commented is shown in Block 3 without a check that the reply holds its creation time and its body, so a comment without them is dropped or shown as empty and the read is not flagged
command: grep -n -E -e 'kind == "commented"|not in _USED_KINDS|_quoted\(shown\["body"\]\)' -- .dev/eval-workspaces/exp-claim-preflight/collect.py
before:
387:    if kind not in _USED_KINDS:
1076:            lines.extend(_quoted(shown["body"]))
coupled sites: .dev/eval-workspaces/exp-claim-preflight/collect.py:374-400 (_event, the one place that decides which fields a kind needs; every timeline parser goes through it by _events); .dev/eval-workspaces/exp-claim-preflight/collect.py:1065-1077 (_timeline_block, the only printer of a comment); .dev/eval-workspaces/exp-claim-preflight/collect.py:1338-1347 (_case, which turns a missing field into the timeline flag, not touched); .dev/eval-workspaces/exp-claim-preflight/test_collect.py (the Task 6 tests of Block 3, which get a comment without a creation time and one without a body).
after:
388:    if kind == "commented":
391:    if kind not in _USED_KINDS:
1086:            lines.extend(_quoted(shown["body"]))
