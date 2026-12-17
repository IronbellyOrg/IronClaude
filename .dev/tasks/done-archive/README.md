# Archived done packages

Finished task packages from `.dev/tasks/done/` that were older than one week on 2026-12-17, packed by ISO week (`<year>-W<week>.tgz`).
`INDEX.tsv` maps each package id to its archive. Paths inside each archive are relative to the repository root.

Restore one package (run at the repository root; the folder comes back under `.dev/tasks/done/`):

```bash
tar -xzf .dev/tasks/done-archive/2026-W49.tgz .dev/tasks/done/TASK-WF-<id>
```

Package `TASK-WF-planTheFixForIss-20261123-185337` stays unpacked in `.dev/tasks/done/` because `tests/test_precommit_evidence_exclusions.py` requires its files.
