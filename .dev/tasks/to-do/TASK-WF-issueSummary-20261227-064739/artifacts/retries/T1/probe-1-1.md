9b2d2281e1f0f873a31ec75d9b32a8592b128c0f
family stale-twin-comment: comment copied between workflows that is false in one.
search: grep -n "the shards do not depend" .github/workflows/test.yml .github/workflows/ci-trial.yml
after: .github/workflows/test.yml:79:        # The `dev` extra holds pytest-xdist; it is named here too so the shards do not depend on that.
after: .github/workflows/ci-trial.yml:46:        # The `dev` extra holds pytest-xdist; it is named here too so this step stays equal to the install step of test.yml.
