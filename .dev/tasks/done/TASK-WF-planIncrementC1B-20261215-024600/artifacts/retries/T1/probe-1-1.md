68a4ce30f651e14745a11fafa657392dc0721855
family s9-read-notes: defect form: SKILL.md says the rate limit and the read failure are notes at S9, but the S9 listing re-raises them as stops; only the page cap is a note.
command: grep -n -E "S9|note in the result" -- src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md
coupled sites: SKILL.md Error handling row for the read codes; refs/errors.md Steps cells of E-CLK-RATE-LIMITED and E-CLK-READ (S6 to S9); data/error-codes.json meaning and note_in_s9 of E-CLK-RATE-LIMITED, E-CLK-READ (not editable in this task: data other than five told sentences is out of scope; recorded as a known gap)
before:
src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md:3:description: "Behavioral protocol for /sc:iteration-clickup: turns one approved iteration plan into a plain-English ClickUp preview, a return contract and a result block, read only in this version (steps S0 to S4 and S9, and --status)."
src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md:31:| `refs/return-contract.md` | S9, and every stop of a `--plan-run` start |
src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md:42:| `templates/build/receipt.json`, `templates/build/result.md`, `templates/build/status.md` | S9 and `--status`: the receipt, the result block, the status report |
src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md:62:This version is read only: it builds S0 to S4, S9 and `--status`, and it sends no write to ClickUp. S5 to S8 are not built in this version: an approval line, or any ruling but the iteration key, in a message is answered with that sentence and nothing is recorded or written.
src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md:81:| S9 | `finish` | `refs/return-contract.md` | scans for duplicates, writes the receipt and the result block, and on a `--plan-run` start the contract |
src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md:101:`refs/errors.md` holds every code with its exit, kind, steps and the sentence the person is told; the meaning of a code and its plan-run and S9 variants are in `data/error-codes.json`.
src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md:111:| A read of ClickUp fails or does not end | `E-CLK-AUTH`, `E-CLK-RATE-LIMITED`, `E-CLK-READ`, `E-CLK-PAGE-CAP` | Stop and relay; when `read` stops, no `live/` file is written. After `E-CLK-PAGE-CAP` the person raises `max_pages` in the team file and starts a new `--plan-run`. At S9, `E-CLK-RATE-LIMITED`, `E-CLK-READ` and `E-CLK-PAGE-CAP` are a note in the result, not a stop |
src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md:3:The 32 codes. The long sentences (meaning, what the person is told, the plan-run and S9 variants) are in `data/error-codes.json`. Exit "none" means no block is printed.
src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md:20:| `E-CLK-STATE-INVALID` | 4 | stop | S0 to S9 |
src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md:24:| `E-CLK-PAGE-CAP` | 3 | stop | S1, S2, S6, S9 |
src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md:25:| `E-CLK-RATE-LIMITED` | 3 | stop | S0, S1, S6 to S9 |
src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md:26:| `E-CLK-READ` | 3 | stop | S0, S1, S6 to S9 |
src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md:38:| `E-CLK-DUPLICATE-FOUND` | 1 | finding | S9 |
src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md:1:# S9 and the result block
src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md:3:Read at S9, and at every stop of a `--plan-run` start.
after:
src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md:3:description: "Behavioral protocol for /sc:iteration-clickup: turns one approved iteration plan into a plain-English ClickUp preview, a return contract and a result block, read only in this version (steps S0 to S4 and S9, and --status)."
src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md:31:| `refs/return-contract.md` | S9, and every stop of a `--plan-run` start |
src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md:42:| `templates/build/receipt.json`, `templates/build/result.md`, `templates/build/status.md` | S9 and `--status`: the receipt, the result block, the status report |
src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md:62:This version is read only: it builds S0 to S4, S9 and `--status`, and it sends no write to ClickUp. S5 to S8 are not built in this version: an approval line, or any ruling but the iteration key, in a message is answered with that sentence and nothing is recorded or written.
src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md:81:| S9 | `finish` | `refs/return-contract.md` | scans for duplicates, writes the receipt and the result block, and on a `--plan-run` start the contract |
src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md:101:`refs/errors.md` holds every code with its exit, kind, steps and the sentence the person is told; the meaning of a code and its plan-run and S9 variants are in `data/error-codes.json`.
src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md:111:| A read of ClickUp fails or does not end | `E-CLK-AUTH`, `E-CLK-RATE-LIMITED`, `E-CLK-READ`, `E-CLK-PAGE-CAP` | Stop and relay; when `read` stops, no `live/` file is written. After `E-CLK-PAGE-CAP` the person raises `max_pages` in the team file and starts a new `--plan-run`. At S9 only the page cap is a note in the result (the duplicate scan is marked incomplete); a rate limit or a failed read there is a stop |
src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md:3:The 32 codes. The long sentences (meaning, what the person is told, the plan-run and S9 variants) are in `data/error-codes.json`. Exit "none" means no block is printed.
src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md:20:| `E-CLK-STATE-INVALID` | 4 | stop | S0 to S9 |
src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md:24:| `E-CLK-PAGE-CAP` | 3 | stop | S1, S2, S6, S9 |
src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md:25:| `E-CLK-RATE-LIMITED` | 3 | stop | S0, S1, S6 to S9 |
src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md:26:| `E-CLK-READ` | 3 | stop | S0, S1, S6 to S9 |
src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md:38:| `E-CLK-DUPLICATE-FOUND` | 1 | finding | S9 |
src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md:1:# S9 and the result block
src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md:3:Read at S9, and at every stop of a `--plan-run` start.
