099f3ce64a05509ad65f68a096a553d4e5cdaecc
family=preview-wording
defect form: a sentence says what the preview prints, and the code prints something else
command: grep -n 'legacy prompt wording' docs/testing/release/guides/D12-reflect.md
before:
23:- `reflect run --print-command` and `--dry-run` print the composed `claude` command line and `/sc:reflect` prompt and write nothing. `--depth`, `--promote` / `--no-promote`, `--reachability` / `--no-reachability` and `--max-fix-iterations` have no effect on a real run, and a run prints a note when you type one (the preview's first lines still show the legacy prompt wording); `--fix` prints a warning on stderr that nothing will be fixed; `--depth` accepts only `standard` and `deep`. On the current review route (every CLI run) a reviewer's regression or drift finding halts the check, but no remediation plan is written there, so `--fix` only prints a warning and nothing is fixed.
coupled sites: none; a search of docs, README.md and CHANGELOG.md for the same wording finds only this line
after:
(no hits)
