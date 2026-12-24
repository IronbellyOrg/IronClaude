# CI result (issue 1689, task 12)

The criterion "CI is green" can only be seen after the branch is published. It stays open in this run's
result until the pull request's checks have reported.

The step that watches them: `/sc:pr-submit --monitor 3`, which opens the pull request and waits for its
checks and reviews.

## Reported (2026-12-24, added after the pull request's checks finished)

Pull request 1756, commit `0391790ee87763ff4596e4ed0b1b9a3060a25491`: the run concluded `success`,
every job included (`t12-ci-run.txt`).
https://github.com/IronbellyOrg/IronClaude/actions/runs/51686462163
