bd1d11e29e92308515ceeb21314b601354d91963
family: lost-after-merge-skip
defect form: the "lost for this case" test counts merge commits, which are skipped afterwards, so a list left empty by the skip keeps the state ok
command: grep -n -E -e 'if not (dated|used)|len\(c\["parents"\]\)' -- .dev/eval-workspaces/exp-claim-preflight/collect.py
before:
848:    if not dated:
850:    files = {path for c in dated if len(c["parents"]) <= 1 for path in c["files"]}
coupled sites: .dev/eval-workspaces/exp-claim-preflight/collect.py:838-851 (the function files_for_case, the only place that skips merge commits); .dev/eval-workspaces/exp-claim-preflight/test_collect.py:1164-1181 (its tests, which get the new case). files_state counts commits read against the reported count and does not skip any, so it is not coupled.
after:
850:        if len(c["parents"]) <= 1 and parse_time(c["author_date"]) <= moment
852:    if not used:
