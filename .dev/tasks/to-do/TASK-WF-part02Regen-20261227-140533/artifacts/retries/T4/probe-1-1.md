038828e66b67e5597ab3d2757d90fba1f27d0ce8
family secret-hook-scope: a template hook that does not run on .dev files today
command: grep -n -E 'detect-secrets|secrets.baseline' docs/developer-guide/dev-repository/pre-commit-config.yaml docs/developer-guide/dev-repository/README.md tests/evidence/test_dev_repository.py
docs/developer-guide/dev-repository/pre-commit-config.yaml:1:# Copy to .pre-commit-config.yaml in the .dev repository, with secrets.baseline
docs/developer-guide/dev-repository/pre-commit-config.yaml:2:# as .secrets.baseline. The hooks the code repository runs on .dev files.
docs/developer-guide/dev-repository/pre-commit-config.yaml:5:  - repo: https://github.com/Yelp/detect-secrets
docs/developer-guide/dev-repository/pre-commit-config.yaml:8:      - id: detect-secrets
docs/developer-guide/dev-repository/pre-commit-config.yaml:11:          - '.secrets.baseline'
docs/developer-guide/dev-repository/README.md:10:| `secrets.baseline` | `.secrets.baseline` |
tests/evidence/test_dev_repository.py:104:    assert set(hooks) == {"detect-secrets", "detect-private-key", "hardcoded-secrets"}
tests/evidence/test_dev_repository.py:105:    assert hooks["detect-secrets"]["args"] == ["--baseline", ".secrets.baseline"]
family push-whole-tree: the guard judging files the push did not change
command: grep -n -E 'ls-files|--files' docs/developer-guide/dev-repository/evidence-guard.yml
55:            git ls-files -z | xargs -0 superclaude evidence check --dev-root --files
after:
docs/developer-guide/dev-repository/pre-commit-config.yaml:2:# the code repository runs on .dev files (its detect-secrets baseline leaves .dev/ out).
tests/evidence/test_dev_repository.py:129:    # detect-secrets is left out: the code repository's baseline skips .dev/
49:          DEFAULT_BRANCH: ${{ github.event.repository.default_branch }}
57:            superclaude evidence check --dev-root --range "origin/$DEFAULT_BRANCH...HEAD"
