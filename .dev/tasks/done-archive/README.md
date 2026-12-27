# Archived done packages

Finished task packages from `.dev/tasks/done/` that were older than one week on 2026-12-17, packed by ISO week (`<year>-W<week>.tgz`).
`INDEX.tsv` maps each package id to its archive. Paths inside each archive are relative to the repository root.

Restore one package (run at the repository root; the folder comes back under `.dev/tasks/done/`):

```bash
tar -xzf .dev/tasks/done-archive/2026-W49.tgz .dev/tasks/done/TASK-WF-<id>
```

Package `TASK-WF-planTheFixForIss-20261123-185337` stays unpacked in `.dev/tasks/done/` because `tests/test_precommit_evidence_exclusions.py` requires its files.

Since 2026-12-27 the command `superclaude dev-archive` packs old folders of `.dev/` into weekly `.zip` parts in this folder (`<year>-W<week>.zip`, then `<year>-W<week>-2.zip` and so on). Each week has an index, `<year>-W<week>.index.tsv`, with one row per packed item: its path, the part that holds it, the part's sha256, the item's digest, its file count, its bytes and its age date. `superclaude dev-archive list`, `read`, `search` and `restore` work on the `.zip` parts and on the `.tgz` files above; the usage page is `docs/developer-guide/dev-archive.md`.
