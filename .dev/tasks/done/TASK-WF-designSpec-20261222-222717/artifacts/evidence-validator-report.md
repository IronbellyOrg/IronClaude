# Evidence validator report

## In plain words

Background: three read-only `evidence-validator` agents re-read every `file:line` citation in the claim ledger and the corrections table on 2026-12-23.
What each answer does: No answer needed.
Risks: the citation counts are pattern-match totals, so they are approximate; shell commands, web pages and old-guide line numbers quoted as evidence were not re-run by these agents.

## Coverage

| Rows | Ledger rows read | Citations checked | Dropped | Drifted (row kept) |
|---|---|---|---|---|
| R05 to R08 | 294 | 367 | 0 | 2 |
| R09 to R12 | 410 | 599 | 1 | 1 |
| R13 to R15 and the corrections table | 489 (386 ledger rows and 103 corrections rows) | 775 | 0 | 3 |

## Dropped row and what was done

- R10.104. The guide said many commands and skills name their MCP servers in a `mcp-servers:` frontmatter line. That is false for skills: only one skill has the line in its frontmatter and 22 keep it in an HTML comment. The guide sentence in section 7.2 was rewritten, the row was rewritten, and an independent reader re-read it (./artifacts/readers/T16-recheck3.md).

## Drifted citations, corrected in the ledger

| Row | Was | Now |
|---|---|---|
| R05.20 | ccsession-tag/SKILL.md:11-12 | SKILL.md:3, 8 and 11-13 |
| R07.34 | test_worker_contract.py:1498-1510 | :1503-1511 |
| R10.103 | recommend.md:56-59 | :56-60 |
| R15.95 | reflect-reviewer.md:1-8 | :1-9 |
| R15.108 | sc-adversarial-protocol/SKILL.md:1009 | :1011 |
| Correction 32 | iterplan-worker.md:5 | :5 and 7 |
