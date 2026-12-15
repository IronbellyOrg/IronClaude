# Files

One table: the run and state files a run writes, in short form. The files of the skill folder itself are in the table `## Files of this skill` of `SKILL.md`.

## Run and state files

`<state>` is the state root, `<run>` is the run folder. One writer verb each, except the record and the state file.

| File | Writer | What it holds |
|---|---|---|
| `<state>/writer.lock`, `<run>/run.lock` | each writing verb | The two locks. |
| `<state>/iterations.jsonl` | `intake` | The iteration keys. |
| `<state>/<key>/journal.jsonl`, `<state>/<key>/mapping.json` | the journal only | Append-only events; the mapping rebuilt from them. |
| `<state>/<key>/rulings.tsv` | `ruling add` | The person's rulings. |
| `<run>/state.json` | every verb | Hashes and step ends. |
| `<run>/record.md` | `intake`, then every verb | Class A record; first line `Status: incomplete` until the end. |
| `<run>/config.lock.json`, `<run>/facts.json`, `<run>/inputs/` | `intake` | The team file copy, the run facts, the plan projections. |
| `<run>/live/` | `read` | The ClickUp and GitHub reads, numbered. |
| `<run>/desired.json`, `<run>/rollover.json`, `<run>/handmade.json` | `derive` | Items, story rows, hand-made offers. |
| `<run>/prompts/clickup-text.md`, `<run>/texts.md` | `texts` | The worker prompt and the filled stub. |
| `<run>/preview.md`, `<run>/rollover.md`, `<run>/handmade.md` | `preview` | The owner files, each with its approval-lines block. |
| `<run>/preview.json`, `<run>/changes.json` | `preview` | The bound machine files. |
| `<run>/approvals.tsv`, `<run>/apply-log.md` | `ruling approve`, `apply` | Not built in this version. |
| `<run>/receipt.json`, `<run>/result.md` | `finish` | The receipt and the result block. |
| `<run>/status/` | `status` | One report per call. |
| `<plan run>/clickup/return-contract.yaml` | `finish` | The one file written in a planning run folder. |
| `<state>/_probe/` | `probe` | The C-0 probe files, not built in this version. |
