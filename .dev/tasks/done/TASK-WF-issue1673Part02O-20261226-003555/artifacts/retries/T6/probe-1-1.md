35c6a4f3531bce11b864c61da3b07f266c4220e8
family: pr-claim-read-flag
defect form: the title and body of the claimed item are read before the test for a pull request, while the query asks a pull request only for its number, so a complete read of a claimed pull request is flagged as a failed issue read
command: grep -n -E -e 'on PullRequest|text = \(_field\(node, "title"\), _field\(node, "body"\)\)' -- .dev/eval-workspaces/exp-claim-preflight/collect.py
before:
49:        " ... on PullRequest { number }"
1352:        text = (_field(node, "title"), _field(node, "body"))
1405:        text = (_field(node, "title"), _field(node, "body"))
coupled sites: .dev/eval-workspaces/exp-claim-preflight/collect.py:41-51 (the query text "issue", the only place that names the fields asked of the claimed item); .dev/eval-workspaces/exp-claim-preflight/collect.py:1349-1360 (the issue part of _case, the only reader of that reply); .dev/eval-workspaces/exp-claim-preflight/collect.py:1389-1396 (the pull request node, read from another query and not touched); .dev/eval-workspaces/exp-claim-preflight/test_collect.py (the made-up issue replies of World.add_issue, which get a pull request case in a new test).
after:
49:        " ... on PullRequest { number title body }"
1352:        text = (_field(node, "title"), _field(node, "body"))
1405:        text = (_field(node, "title"), _field(node, "body"))
