# CI result (issue 1689, task 12)

The criterion "CI is green" can only be seen after the branch is published. It stays open in this run's
result until the pull request's checks have reported.

The step that watches them: `/sc:pr-submit --monitor 3`, which opens the pull request and waits for its
checks and reviews.
