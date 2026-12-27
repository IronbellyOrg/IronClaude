# Freeze of the recorder pass rule (issue 1666, part 02)

## In plain words

Background: this fixes the recorder pass rule and its code by file hash before any scored row.
What each answer does: No answer needed.
Risks: it covers this one rule only; the other rules and the 12 packages are not frozen yet.

Frozen at: 2026-12-27T08:33:22Z. The tests passed on these files first (`./t4-tests.md`).

Written again at 2026-12-27T09:17:29Z, before any scored call or row: the review of pull request 1985 asked for a test of copies that name different models. Only `test_savedsum.py` changed (old sha256 b1f2c5b9ab12177220c88b3424f088ac52f4e98aea7d2e9a68680f84e2a4bb6b); 302 tests passed on the files below (`./t5-tests.md`). The rule and its code are unchanged.

## Frozen files

| File | sha256 |
|---|---|
| `.dev/tasks/to-do/TASK-WF-ruleCheck-20261227-080425/artifacts/pass-rule.md` | 236597a60266e7c02c9065165a8d52c623de72464734980ef0dad9b8a0fcfb03 |
| `.dev/eval-workspaces/exp-cost-recording/expcost/savedsum.py` | 6171fd588402d51aecc221acbb4c133715ea9ca260f8dc61d4c59dff903e8732 |
| `.dev/eval-workspaces/exp-cost-recording/expcost/recorderrule.py` | e222822325fa6a0b1adbed341d3a2fdfeb501df999c6eb04daf1fb3730a322b9 |
| `.dev/eval-workspaces/exp-cost-recording/expcost/record.py` | f2974130c47c83aa5aa1b0784041d3d103bf69d78348d74c6a4f509b5a8a1948 |
| `.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py` | d3a33eea5feb19dd4168850cd91492df5c8aeb322b7cfda946ec13ab92dbc956 |
| `.dev/eval-workspaces/exp-cost-recording/tests/test_savedsum.py` | 2ae32813c592ecc3b786a51db12675c6e76b965e65d2cd5a233eb1d231b98712 |
| `.dev/eval-workspaces/exp-cost-recording/tests/test_recorderrule.py` | 185115d8759eb92afc80f30928d17885aa06e27573b8aea2c9b77c31dfd51859 |
| `.dev/tasks/to-do/TASK-WF-ruleCheck-20261227-080425/TASK-WF-ruleCheck-20261227-080425.md` | b5f77537aaf9f42da18a3ee42565d818a72b7ccc77b7244e08650d4348fd4f5f |

Paths are from the checkout root; the package folder moves to `.dev/tasks/done/` when it is archived.

## Stop condition, checked right before the freeze (`./t4-run.md`)

| Session | Changed since the exploration | Result | F differs from R | File refused |
|---|---|---|---|---|
| A 490ea005 | yes (the resume call) | pass | no | no |
| B 33970e3d | no | pass | no | no |
| C 34b1a79e | no | pass | no | no |

## Freeze order

As proposed to the coordinator, whose order was to confirm it as proposed: the plan and all pass rules are frozen, and each saving's own cases and scorer are frozen before that saving's first scored call. No second freeze after the first scored row. No scored row exists.

## Not covered by this freeze

The other five pass rules; the 12 packages' session files, which the part freezes after the eligibility walk; the experiment's own plan (issue text and part files); the reader and scorer copies the part takes with the 12 packages.

If a listed file changes after this freeze and before the first scored call, this record is written again and the new hashes are reported; after the first scored row there is no second freeze.
