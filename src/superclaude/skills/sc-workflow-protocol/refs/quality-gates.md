# Quality gates + plan schema

The tasklist `<id>.md` (filename = full package directory basename + `.md`, including any collision suffix) frontmatter MUST include:

```yaml
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic|agile|enterprise
depth: quick|standard|deep
slug: <id>
version: "1"
priority: High|Medium|Low
created_date: "YYYY-MM-DD"
```

Field rules (outside the machine example; write values bare, never with trailing `#` comments): `source` is the package-relative snapshot, never the original absolute path. `slug` equals the package directory name, e.g. `TASK-WF-authLogin-20261001-063000`. `priority` is the source's own priority, else `Medium`; never inferred. `created_date` is today (UTC) from the session date; never invented.

Body = `00_mdtm_template_simple_task.md` shape: `# <title>`, `Source: ./source.md`, `Goal:`, optional `## Constraints`, `## Phase N:` group headings, `## Task N:` items with `Acceptance criteria:`, and an optional last `## After merge` of plain bullets.

Operational lookup fields and links are package-relative (`./…`) or repo-relative; none may embed an absolute path or an old `.dev/tasks/to-do/` prefix (the package later moves to `done/`). Quoting source text or forensic paths in prose is fine.

Delivery files named by tasks are repo-relative and canonical (`src/…`, `tests/…`). Task-owned evidence and generated outputs are written under `./artifacts/…` inside the package. Task-owned evidence, launch evidence included, is a Markdown summary, so an acceptance criterion names it with a `.md` ending (e.g. `./artifacts/t2-test.md`); the summary of a command's output is written by `superclaude evidence capture`, and raw output (full logs, transcripts) is never placed under `./artifacts/`. Final verification belongs to the executor: no status field, no checkbox, no verification-only task. One exception, a final task that runs the shipped command unchanged in a named start state and changes no file outside `./artifacts/`, is delivery evidence; it is defined in the task template's authoring comment.

## Schema-min (quick)

- frontmatter keys present; `schema` is exactly `workflow-plan/1.2`; `slug` equals the package directory name and matches `TASK-WF-<subject>-<YYYYMMDD>-<HHMMSS>[-2..-9]` with `<subject>` = `[a-z][A-Za-z0-9]{0,15}` (lower camelCase, max 16, no hyphens); the file is named exactly `<slug>.md`; `source` is `./source.md`; `priority` in enum; `created_date` is `YYYY-MM-DD`; `version` is a positive integer
- template comment and template 00 `[...]` placeholders removed
- ≥1 `## Task N:`; every Task has `Acceptance criteria:` with ≥1 bullet
- no checkbox (`- [ ]`, `- [x]`, `* [ ]`) or numbered (`1.`, `1)`) lines anywhere, fenced code included — `/sc:implement` enumerates them as tasks
- when `source.md` holds an `sc:issue:criteria` block with `items` above 0, every `REQ-` ID that block defines appears on a `Covers:` line inside a `## Task N:` body, and no block ID appears on any other plan line
- every `- Set:` bullet that exists has a `source:` and a `unit:` that are not empty, and a command in it is `grep` or `git grep` with only `-n`, `-E`, `-F`, `-i`, `-w`, `-e` and `--`, over listed files (the probe command rule of `~/.claude/skills/sc-implement-protocol/refs/qa.md`, section "Family probe"). This checks form only: it does not look for a group that has no `Set:` bullet, or for a missing member.
- Launch contexts:
  (a) A `## Task N:` that adds or changes a CLI command or flag, an automation or its prompt, a hook, or a rule an agent reads at session start holds at least one `- Start state:` bullet in its `Acceptance criteria:`, whether or not `source.md` holds a Launch contexts block. The only opt-outs are `- Start state: none, reads no runtime id at start: <file:line>` and `- Start state: none, launch path unchanged: <file:line>`; any other `none` text is a STOP `E-GATE`.
  (b) When the block holds at least one `| LC-` row, every row whose Id source is not `withdrawn:` is on exactly one `Start state:` bullet inside the `Acceptance criteria:` of a `## Task N:` body; that bullet's Trigger, Session, Binding, Runtime id and Id source values equal the row's cells; `<N>` in the evidence path is that task's number; no `LC-` id appears on any other plan line. With no `| LC-` row the clause does nothing (clause (a) still applies).
  (c) When the file passed to `/sc:workflow` sits in a folder that also holds `merged-requirements.md`, and that file holds an `sc:launch-contexts` block or a `Launch contexts: not applicable` line, then `source.md` must hold the same: either the same not-applicable line, or a block holding every `LC-` id of that file that is not marked `withdrawn:` there. Otherwise STOP `E-GATE` and name the missing ids. When there is no such neighbour file, apply the same check to the file named on `source.md`'s `Source:` line, if it has one. List, without stopping, each row withdrawn in `source.md` but not in that file and each shared row whose cells differ.
  (d) If `source.md` holds `Launch contexts: not applicable` and also an angle-bracket placeholder whose text names an id or a Run, session, dispatch or automation, STOP `E-GATE`.

## Full (standard/deep)

Schema-min plus:

- every `## Phase N:` has ≥1 Task before the next Phase
- Task numbers unique and contiguous from 1; `Depends on: Task K` only names a lower K
- phase count within depth cap
- output paths not under `.claude/skills|agents|commands`
- every source requirement is covered by at least one task (none silently dropped)

Fail any check → STOP `E-GATE`. A plan that fails the gate is deleted (the draft this run wrote, nothing else) and the package keeps `source.md` plus a `failed` contract; a failed package is never executable. Do not leave a partial `<id>.md` claimed as success.
