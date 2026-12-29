# Files for the new `.dev` repository

Templates only. They are copied into the `.dev` repository when it is created (issue 1442);
nothing here runs in this repository.

| File here | Copy to, in the `.dev` repository |
|---|---|
| `gitignore` | `.gitignore` |
| `pre-commit-config.yaml` | `.pre-commit-config.yaml` |
| `evidence-guard.yml` | `.github/workflows/evidence-guard.yml` |

The guard command is `superclaude evidence check --dev-root`: it judges the repository root
the way `.dev/` is judged in the code repository.

The workflow runs IronClaude at a pinned commit. To update it, review the newer commits, then
replace the `ref:` value with the full commit SHA (`git rev-parse origin/integration`), never a branch.
