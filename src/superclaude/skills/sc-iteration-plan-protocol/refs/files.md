# Files of this skill

Every file of the first build, grouped, with what uses it. A test compares this table with the folder in both directions: a file on disk that is not named here, or named here and missing, fails it. Paths are relative to `<skill base>`.

| Files | Used by |
|---|---|
| `SKILL.md` | the router, loaded first |
| `refs/intake.md` `refs/snapshot.md` `refs/cards.md` `refs/themes.md` `refs/dependencies.md` `refs/links.md` `refs/select.md` `refs/assign.md` `refs/map.md` | waves 0 to 7, each read only when its wave starts |
| `refs/review.md` `refs/approve.md` `refs/return-contract.md` | the review loop of waves 4 and 9, wave 10, wave 13 |
| `refs/errors.md` `refs/files.md` | the error table (equal to `data/error-codes.json`) and this table |
| `refs/apply.md` | wave 11, built: the board write, the journal states, the count rule and the ready check |
| `refs/handoffs.md` `refs/publish.md` `refs/refresh.md` | waves 8, 12 and R: scaffolding, not built in this version |
| `scripts/iterplan.py` | the one driver, a verb per mechanical step |
| `scripts/lib/__init__.py` `scripts/lib/config.py` `scripts/lib/keys.py` `scripts/lib/gh.py` `scripts/lib/state.py` `scripts/lib/tables.py` | config loader, keys, the read-only `gh` wrapper, the run folder and its state, TSV files |
| `scripts/lib/rulings.py` `scripts/lib/branches.py` `scripts/lib/render.py` `scripts/lib/workers.py` | rulings, branch roles, owner-facing text, worker preflight and wave-end check |
| `scripts/lib/intake.py` `scripts/lib/snapshot.py` `scripts/lib/cards.py` `scripts/lib/themes.py` `scripts/lib/links.py` | waves 0 to 4 |
| `scripts/lib/selection.py` `scripts/lib/assignment.py` `scripts/lib/workmap.py` `scripts/lib/mapcheck.py` `scripts/lib/planrecord.py` | waves 5 to 7 |
| `scripts/lib/qa.py` `scripts/lib/review.py` | the review rounds and the ledger gate of waves 4 and 9 |
| `scripts/lib/live.py` `scripts/lib/writeplan.py` `scripts/lib/brief.py` `scripts/lib/closeout.py` | wave 10 and wave 13 |
| `scripts/lib/journal.py` `scripts/lib/apply.py` `scripts/lib/readycheck.py` | wave 11: the action journal (the only writer of `apply-journal.tsv`), `apply` with its checks and rows, and the read-only `ready-check` |
| `data/vocabulary.json` `data/thresholds.json` `data/tsv-schemas.json` `data/qa-reads.json` `data/release-pieces.json` | the closed lists, numbers, table columns, live reads per review target and release vocabularies the scripts read |
| `data/error-codes.json` | the 37 error codes |
| `templates/record.md` `templates/card-file.md` `templates/buckets.md` `templates/links-report.md` `templates/qa-report.md` | class A: stub-first run files that a worker or the session fills in place (wave 0, 2, 3, 4, 4 and 9) |
| `templates/prompts/prompt-card.md` `templates/prompts/prompt-merge.md` `templates/prompts/prompt-links.md` `templates/prompts/prompt-qa.md` | class P: worker prompts the driver fills first (`@@NAME@@`) |
| `templates/prompts/qa-checks/links.txt` `templates/prompts/qa-checks/plan.txt` | the check lists of the two review targets, one check per line |
| `templates/build/plan-record.md` `templates/build/overview.md` `templates/build/fixmap.md` | class B, built whole: the plan record and overviews (wave 7), the fix map (waves 4 and 9) |
| `templates/build/approval-brief.md` `templates/build/result.md` `templates/build/status.md` | class B: the brief (wave 10), the result block and the status report (wave 13) |
| `templates/team.example.json` | the shipped example team file; refused as it stands |

Run files of wave 11 (in the run folder, not in this skill), each with its one writer verb: `apply-dry.md` (`apply` without `--approved`), `apply-journal.tsv` (`apply --approved`, through `scripts/lib/journal.py` only), `apply-log.md` and `restricted-writes.md` (`apply --approved`), `ready-check.md` (`ready-check`).
