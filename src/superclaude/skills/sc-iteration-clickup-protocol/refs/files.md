# Files

Two tables. The first names every file of this skill folder once. The second is the run and state files a run writes, in short form.

## The skill folder

| Files | What they are |
|---|---|
| `SKILL.md` | The router: steps S0 to S9 and the rules. |
| `data/api-surface.json`, `data/error-codes.json`, `data/jargon.json`, `data/vocabulary.json` | Data: the ClickUp calls with their evidence, the 32 codes, the refused words, the closed word lists. |
| `refs/intake.md`, `refs/import.md`, `refs/read.md`, `refs/derive.md`, `refs/texts.md`, `refs/preview.md` | Steps S0 to S4 (intake and import are S0). |
| `refs/rollover.md`, `refs/handmade.md` | The rollover review and hand-made task report text. |
| `refs/approve.md`, `refs/apply.md` | S5 and S6 to S8, not built in this version. |
| `refs/return-contract.md`, `refs/errors.md`, `refs/files.md` | S9 and the result block; the 32 codes as a table; this file. |
| `scripts/iterclick.py` | The one driver, one verb per mechanical step. |
| `scripts/lib/__init__.py`, `scripts/lib/config.py`, `scripts/lib/state.py`, `scripts/lib/inputs.py`, `scripts/lib/journal.py` | Package marker; team file loader; run folder, locks and contract file; planning run reader; journal and mapping. |
| `scripts/lib/clickup_api.py`, `scripts/lib/gh_read.py`, `scripts/lib/rollover.py`, `scripts/lib/texts.py`, `scripts/lib/preview.py`, `scripts/lib/approvals.py` | The one ClickUp client; the read-only GitHub reader; the rollover rules; item text and its checks; the preview rows and owner file text; the approval digest. |
| `templates/record.md`, `templates/texts.md` | Class A (2): stubs filled in place. |
| `templates/prompts/prompt-clickup-text.md` | Class P (1): the worker prompt. |
| `templates/build/item-parent.md`, `templates/build/item-subtask.md` | Class B: a feature item and a task item. |
| `templates/build/preview.md`, `templates/build/rollover.md`, `templates/build/handmade.md` | Class B: the three owner files. |
| `templates/build/close-comment.md`, `templates/build/parent-close-comment.md` | Class B: the close comments. |
| `templates/build/receipt.json`, `templates/build/result.md`, `templates/build/status.md` | Class B: the receipt, the result block, the status report. |
| `templates/build/probe-results.md` | Class B: scaffold for the C-0 write half, not built in this version. |

Class B is eleven templates: ten above and the probe one. Fourteen templates in all.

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
