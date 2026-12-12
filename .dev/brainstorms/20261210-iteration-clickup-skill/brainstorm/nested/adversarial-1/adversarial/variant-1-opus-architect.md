Status: complete

# Variant 1 (architect lens): design specification of the iteration ClickUp skill (`/sc:iteration-clickup`)

Type: spec. Written 10 December 2026 for the adversarial debate of `.dev/brainstorms/20261210-iteration-clickup-skill/`. Design only: no skill file, no ClickUp call, no GitHub write, no push, no commit. Lens: maintainability and extension scaffolding (clear layers, one owner per file, one module per outside system, closed vocabularies in data files, schema versions, and named seams for the next build).

## 1. Purpose, name, place and invocation

**Purpose.** Turn one approved iteration plan made by the planning skill (design `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, revision 3, called PLAN-DESIGN below) into ClickUp items of the fixed two-level shape (PLAN-DESIGN section 11.3: one feature item per feature, one task item per person and feature), and settle the previous iteration's ClickUp items against the new plan (close, comment, reassign, or leave and list). It is the only ClickUp writer of the iteration family: PLAN-DESIGN D20 and section 11 ("Never written: ... ClickUp") keep the planning skill off ClickUp.

**Name.** Keep `iteration-clickup`: command `/sc:iteration-clickup`, protocol skill `sc-iteration-clickup-protocol`, frontmatter `name: sc:iteration-clickup-protocol`. Reasons: it pairs with `/sc:iteration-plan` (PLAN-DESIGN D1), it equals the default value of the planning config field `clickup_skill` (PLAN-DESIGN section 6, line 225), and it names the one outside system it writes. Rejected: `iteration-sync` (does not say where to), `iteration-tracker` (promises a second tracker nobody asked for).

**Layout** (following PLAN-DESIGN section 4; nothing here exists yet):

```text
src/superclaude/commands/iteration-clickup.md          thin command, at most 100 lines
src/superclaude/skills/sc-iteration-clickup-protocol/
  SKILL.md              router, at most 127 lines (file table pointer, step table, waits, codes, result block, Will Do, Will Not Do)
  refs/                 one ref per step group, at most 60 lines each: intake.md read.md derive.md texts.md preview.md
                        approve.md apply.md rollover.md handmade.md import.md return-contract.md errors.md files.md
  scripts/iterclick.py  the one driver; one verb per mechanical step
  scripts/lib/          clickup_api.py gh_read.py inputs.py journal.py rollover.py texts.py approvals.py config.py state.py
  templates/            class A stubs (record.md, texts.md); prompts/prompt-clickup-text.md (class P);
                        build/ (class B: preview.md, rollover.md, handmade.md, close-comment.md, receipt.json, result.md)
  data/                 vocabulary.json jargon.json error-codes.json api-surface.json
docs/designs/sc-iteration-clickup.md
tests/commands/test_iteration_clickup_command.py
tests/skills/test_iteration_clickup_protocol.py, test_iteration_clickup_return_contract.py
tests/skills/iteration_clickup/                        one test file per library module (section 13)
```

**Layers, one owner per outside system** (the maintainability core of this variant). Each module is the only code that touches its system or format, so a change in ClickUp, GitHub or a planning file shape is a change in one file plus its contract test:

| Module | The only code that | Seam it gives the next build |
|---|---|---|
| `lib/clickup_api.py` | sends an HTTP request to ClickUp; reads the token; maps HTTP statuses to closed error reasons | a fake transport for every test; a new ClickUp call is one function plus one row in `data/api-surface.json` |
| `lib/gh_read.py` | reads GitHub (`gh api` GET only, every path spelled `repos/<owner>/<name>/...`) | a fake `gh` for tests |
| `lib/inputs.py` | knows outside file shapes: the planning run folder (current plan) and a published handoff folder plus a receipt (previous iteration) | one adapter per source, each with a contract test against a recorded fixture |
| `lib/journal.py` | writes the mapping file and its journal, and runs the reconcile | schema version `iteration-clickup-map/1`; a later schema gets a reader for both |
| `lib/rollover.py` | decides each previous story's outcome and each old item's action (pure, no I/O) | closed vocabularies in `data/vocabulary.json`; a new outcome is one rule, one row, one test |
| `lib/texts.py`, `lib/approvals.py`, `lib/config.py`, `lib/state.py` | text checks and rendering; approval lines and hashes; the team file; run folder, lock and hashes | as in PLAN-DESIGN section 8 |

No "tracker adapter" interface is built: there is one tracker. Skipped on purpose: a generic board abstraction, a second tracker, a sync daemon.

**The shared skill parameter.** The planning team file carries `clickup_skill` (PLAN-DESIGN section 6, line 225: string, default `iteration-clickup`, `none` or `^[a-z][a-z0-9-]{0,63}$`; a change to it marks wave 13 only, line 233; the config test pins it, line 799). Wave 13 of the planning skill resolves the value `v` to the protocol skill `sc:<v>-protocol`, looked up at `~/.claude/skills/sc-<v>-protocol/SKILL.md` first and at the project copy `.claude/skills/sc-<v>-protocol/SKILL.md` second (the dual-surface rule of the project `CLAUDE.md`). The planning skill's steps never name `iteration-clickup`. PLAN-DESIGN line 225 points at a section 12 subsection "Wave 13 and the ClickUp skill" that is not in the file (Grep of `design-spec.md` finds `clickup_skill` only at lines 225, 233, 799 and 827); this design treats the field as decided and writes that subsection's text in section 9.

**Flags of `/sc:iteration-clickup`** (exactly one start form):

| Form | What it does |
|---|---|
| `--plan-run <dir> [--previous <mapping or receipt>] [--previous-handoff <dir>] [--list <id>] [--due YYYY-MM-DD] [--config <path>]` | starts a run from a finished planning run folder; reads live state, writes the preview, waits for approval |
| `--resume <run id> [--take-over]` | continues a run at its first unfinished step (an approval line given in the same message is recorded first) |
| `--status <run id>` | read only: rereads live state, writes `status/<stamp>.md`, prints the result block |
| `--import-receipt <path> --handoff <dir> --iteration "<title>" [--default-repo <owner/name>]` | builds a mapping file from a receipt made by hand (the Iteration 3 and 4 receipts); read only on ClickUp |
| `--caller <name> --output-dir <dir>` added to `--plan-run` | nested mode (section 9): stops after the preview, never waits, writes `<dir>/return-contract.yaml` |

Any other flag, two start forms, or `--take-over` without `--resume` prints usage and stops with no write (the usage stop PLAN-DESIGN section 3 copies from `coordinator.md`). There is no `--unattended` and no step flag: resume recomputes where to start from recorded hashes (PLAN-DESIGN D2, D17).

**Who runs it.** A person, or a coordinator session carrying the person's quoted words under `WORKER-CONTRACT.md` WC-3 clause (c) (read at `~/.claude/WORKER-CONTRACT.md` line 60, "A person's confirmation"). Never a worker: it joins the never-as-worker list (`~/.claude/WORKER-CONTRACT.md` line 24) as PLAN-DESIGN D3 does; started as a worker it stops with `E-CLK-NOT-A-PERSON-SESSION` and prints no block.

**What it never does.** Delete a ClickUp task, comment, list or time entry (the transport has no DELETE method and no time-entry path, section 10); create, close, move or reassign anything before the matching approval line is recorded; change a hand-made task without a named approval; write to GitHub, push, commit or open a pull request; print, log, store or put the token in a prompt; create a ClickUp list, status, tag, custom field or option; touch any list but the target list and the lists named by the mapping files it reads; call Orca; write inside the planning run folder except `<output-dir>/return-contract.yaml` in nested mode.

## 2. Inputs, run folder and every file written

**Inputs, all read through `lib/inputs.py`, `lib/clickup_api.py` or `lib/gh_read.py`:**

| Input | What is read | Refused when |
|---|---|---|
| The planning run folder (`--plan-run`), PLAN-DESIGN section 11 | `record.md` (first line), `approvals.tsv` (an approval row for the current plan hash, PLAN-DESIGN section 10), `config.lock.json` (people's `id` and `name`, the approver, `clickup_skill`), `facts.json` (the iteration title and its dates; which key holds the dates is UNVERIFIED because the file is not built), `plan/map.json` (features with id, name and `meaning`; tasks with id `<feature id>-<person id>`, person, stories and `merged_from`, PLAN-DESIGN section 7.2 and MAP-25), and `handoff/features/<feature id>.md` (context for the text worker) | record not `Status: complete`, no approval row for the plan hash, or a shape the adapter's contract test does not know (`E-CLK-PLAN-SHAPE`) |
| The ClickUp team file (section 11) | list, workspace, field ids, status words, tags, people's ClickUp user ids keyed by planning person id | any rule of section 11 broken (`E-CLK-CONFIG-INVALID`) |
| The previous iteration | its mapping file under the state root (made by this skill or by `--import-receipt`), and its published handoff folder (`.dev/iterations/iteration-<n>/stories.json`, read only) for the previous owner of each story | no mapping and no `--previous`: the rollover step reports `no previous iteration` and plans no change |
| Live ClickUp | the token's own user, the target list, every task of the target list and of each list a read mapping names, with subtasks and closed tasks, every page | section 8 |
| Live GitHub | state, state reason, repository and assignees of every story of the new plan and of the previous iteration | a failed read makes that story `unreadable` (section 5), never a guess |
| Environment | `CLICKUP_API_TOKEN` (presence checked by the driver; value read only inside `lib/clickup_api.py`) | missing: section 8 |

**Where files live.** Two kinds of state, kept apart on purpose: the per-iteration proof, which must outlive every run, and the per-run working files.

```text
<state_root>/<iteration key>/                 iteration key = <team slug>-<slug(iteration title)>, e.g. ironclaude-iteration-4
  journal.jsonl                               append-only events for every item of this iteration (the write-ahead record)
  mapping.json                                derived from journal.jsonl; the mapping file (GitHub issue to ClickUp item)
  runs/<run id>/                              run id = icu-<iteration key>-<yyyymmdd-hhmm>
    run.lock  state.json  record.md  config.lock.json  facts.json
    inputs/plan-projection.json  inputs/previous-projection.json
    live/clickup-<n>.json  live/github-<n>.json
    desired.json  rollover.json  handmade.json
    prompts/clickup-text.md  texts.md
    preview.md  preview.json  changes.json  rollover.md  handmade.md
    approvals.tsv  rulings.tsv  apply-log.md  receipt.json  status/<stamp>.md  result.md
```

`state_root` defaults to `~/.local/state/superclaude/iteration-clickup` and is a team file field, for the same reason PLAN-DESIGN makes `run_root` one (a workspace rebuild may reset the home folder, PLAN-DESIGN section 18). Nothing is written inside any checkout. The skill deletes nothing in either folder.

**Every file written:**

| File | Writer | Format | Read by |
|---|---|---|---|
| `run.lock`, `state.json` | `iterclick intake`, every verb (hashes and step ends) | JSON | every verb; `--resume`, `--status` |
| `record.md` | stub by `intake`, appended by every verb | class A markdown, first line `Status: incomplete` until `finish` | the person; `finish` |
| `config.lock.json`, `facts.json` | `intake` | JSON copy of the team file; live facts (token user id, list name and folder, list statuses, Department field) | every later verb; covered by the preview hash |
| `inputs/plan-projection.json` | `intake` (via `lib/inputs.py`) | JSON: features, tasks, stories (`Owner/Repo#N`, cleaned title, URL), people, iteration dates, plan hash | `derive`, `preview` |
| `inputs/previous-projection.json` | `intake` | JSON: previous stories with previous owner and previous ClickUp item | `derive` |
| `live/clickup-<n>.json` | `read` | JSON: per task id, name, parent, list, status and status type, assignee ids, tags, url, description SHA-256, GitHub issue links found in the description; never the token, never full text of a hand-made task | `derive`, `apply` (as the "seen at preview" value) |
| `live/github-<n>.json` | `read` | JSON: per issue state, state reason, repository as returned, assignees | `derive` |
| `desired.json` | `derive` | JSON: every item that should exist, with its item key, fields, fixed text lines and issue list | `texts`, `preview` |
| `rollover.json`, `handmade.json` | `derive` | JSON: one row per previous story with outcome and rule; one row per old item with action; one row per hand-made task | `preview`, `apply` |
| `prompts/clickup-text.md`, `texts.md` | `texts --prepare` writes the prompt and the stub; the `iterplan-worker` agent fills the stub with Edit | class P prompt; class A stub, one block per item key with two fill markers | `texts --check`, `preview` |
| `preview.md` | `preview` | plain English for the owner: the items, the rollover changes, the hand-made list, the approval lines | the owner |
| `preview.json` | `preview` | the exact create bodies (list id, parent key, name, markdown description, status, priority, tags, due, assignees, Department) | `apply --push`; its SHA-256 binds the push approval |
| `changes.json` | `preview` | the exact change list (action id, task id, action, value seen at preview, new value, comment text) | `apply --rollover`; its SHA-256 binds the rollover approval |
| `rollover.md`, `handmade.md` | `preview` | plain English: one line per story and per old item; one line per hand-made task | the owner |
| `approvals.tsv` | `ruling approve` only | TSV: time, kind, exact line, bound hash, channel, relayed by, quoted words, by | `apply`; `--status` |
| `rulings.tsv` | `ruling add` only, append-only | TSV: time, kind (`adopt` or `handled`), key, value, quoted words, channel, relayed by, by | `derive`, the reconcile |
| `journal.jsonl` | `apply` and `import` (through `lib/journal.py` only) | one JSON event per line, append-only, flushed before each call | `lib/journal.py` (rebuilds `mapping.json`), the next run |
| `mapping.json` | `lib/journal.py` only, rebuilt whole from the journal (temporary file, then rename) | JSON, schema `iteration-clickup-map/1` (section 4) | every later run of this and the next iteration |
| `apply-log.md` | `apply` | one plain line per call: item, action, result | the person |
| `receipt.json` | `finish` | the same shape as the Iteration 4 push receipt (`list_id`, `source`, `due`, `status`, `created[]` with `clickup_id`, `url`, `name`, `parent`, `assignees`, `issues` as `Owner/Repo#N`, `type`) plus `closed[]` and `changed[]` | the person; whoever keeps a copy beside the published handoff |
| `status/<stamp>.md`, `result.md` | `status`, `finish` | class B | the person; `test_iteration_clickup_return_contract.py` |
| `<output-dir>/return-contract.yaml` | `finish` in nested mode only | YAML, the result block keys plus `caller` and `contract_path` | the planning skill's wave 13 (section 9) |

**Stub first; workers write files.** `record.md` and `texts.md` are class A templates (PLAN-DESIGN section 9): the driver copies the stub before any content, with first line `Status: incomplete`. The one model job (the item texts) is done by a shell-less worker that fills `texts.md` in place with Edit; it never creates a file and never returns its work as text (PLAN-DESIGN D8, DV7). The next step reads only that file; a file that is missing or still holds a fill marker has failed; it is replaced once, then `E-CLK-WORKER-STALLED`. Only `texts --check` flips the first line to `Status: complete`. Every class B file is built whole by its one writer verb, so each file has exactly one writer.

## 3. Steps in order

Every step is a verb of one standard-library driver, run as `uv run --no-project python "<skill base>/scripts/iterclick.py" <verb> --run <run dir>` (`<skill base>` is the installed copy first, the project copy second), the pattern of PLAN-DESIGN section 8 and of `sc-issue-protocol/SKILL.md` line 102. Each verb prints one `ITERCLICK <verb> <status> key=value ...` line, appends to `record.md`, records its input and output hashes in `state.json`, and has exit codes 0 done, 1 a check failed, 2 usage or config, 3 a read failed after its retries, 4 refused by a guard, 5 needs a person (PLAN-DESIGN section 8, "Exit codes"). `--resume` recomputes the hashes and continues at the first unfinished or stale step (PLAN-DESIGN D17).

| Step | What it does | Script or model | Input files | Output files | Must pass before the next step | Stops the run |
|---|---|---|---|---|---|---|
| S0 intake | checks flags, the team file, the token's presence, the planning run; makes the run folder and lock; `GET /user` and `GET /list/{id}` | script `intake` | plan run folder, team file | `run.lock`, `state.json`, `record.md` stub, `config.lock.json`, `facts.json`, `inputs/*.json` | plan record complete and approved; every person with a task has a ClickUp user id; the token's user reads; the list reads and its folder equals the team file's | `E-CLK-CONFIG-MISSING`, `E-CLK-CONFIG-INVALID`, `E-CLK-NO-TOKEN`, `E-CLK-WORKSPACE-MISMATCH`, `E-CLK-PLAN-NOT-READY`, `E-CLK-PLAN-SHAPE`, `E-CLK-NEEDS-PLAN-SKILL`, `E-CLK-AUTH`, `E-CLK-LIST`, `E-CLK-NO-DUE-DATE`, `E-CLK-RUN-LOCKED` |
| S1 read | lists every task of the target list and of each list a read mapping names (subtasks and closed included, every page); reads GitHub state of every story of both iterations | script `read` | `inputs/*.json`, mapping files | `live/clickup-<n>.json`, `live/github-<n>.json` | every listing ended on an empty page before the cap | `E-CLK-PAGE-CAP`, `E-CLK-AUTH`, `E-CLK-RATE-LIMITED`, `E-CLK-READ` |
| S2 derive | builds the desired items; reconciles them with the mapping and the live tasks; applies the rollover rules; lists hand-made tasks | script `derive` | `inputs/*.json`, `live/*.json`, mapping files | `desired.json`, `rollover.json`, `handmade.json` | counts add up: feature items equal features with a story, task items equal tasks minus merged ones, issues listed equal the plan's stories; every previous story has exactly one outcome | `E-CLK-AMBIGUOUS` (wait, section 4), `E-CLK-IMPORT-UNMATCHED` |
| S3 texts | writes the prompt and the stub, starts one `iterplan-worker` that fills the stub, then checks it | script `texts --prepare`, model worker, script `texts --check` | `desired.json`, `handoff/features/*.md` | `prompts/clickup-text.md`, `texts.md` | every block filled; every rule of "How scripts check the model's text" below holds | `E-CLK-WORKER-STALLED`, `E-CLK-TEXT-CHECK` after one replacement |
| S4 preview | assembles every item's full text; writes the owner's file and the machine files; computes the codes | script `preview` | `desired.json`, `texts.md`, `rollover.json`, `handmade.json`, `facts.json` | `preview.md`, `preview.json`, `changes.json`, `rollover.md`, `handmade.md` | the files exist and their hashes are recorded | standalone: wait for approval (`DECISION NEEDED:`); nested: `finish` with `outcome: awaiting-approval` |
| S5 approve | records each exact approval line against the current hash | script `ruling approve` | the person's message, `preview.json`, `changes.json`, `handmade.json` | `approvals.tsv` | the line is exact, the hash current, the channel allowed (section 7) | `E-CLK-APPROVAL-REFUSED`, `E-CLK-APPROVAL-STALE` |
| S6 push | rereads live state, reconciles, creates feature items then task items, reads each back | script `apply --push` | `preview.json`, `approvals.tsv`, `journal.jsonl` | `journal.jsonl`, `mapping.json`, `apply-log.md` | every preview row `verified` or `already-present` | `E-CLK-AMBIGUOUS`, `E-CLK-AUTH`, `E-CLK-RATE-LIMITED`, `E-CLK-WRITE-UNKNOWN` (section 8) |
| S7 rollover | per approved action: reads the task, compares with the value seen at preview, writes, reads back | script `apply --rollover` | `changes.json`, `approvals.tsv`, journals of both iterations | both journals, both mappings, `apply-log.md` | every action `verified`, `already-correct` or listed as `drift` | `E-CLK-AUTH`, `E-CLK-RATE-LIMITED` |
| S8 hand-made | applies only the hand-made actions the named approval lists | script `apply --handmade` | `handmade.json`, `approvals.tsv` | journal of the item's iteration, `apply-log.md` | as S7 | as S7 |
| S9 finish | writes the receipt, closes the record, prints the result block (and the contract in nested mode) | script `finish` | every file above | `receipt.json`, `result.md`, `record.md` complete, `return-contract.yaml` | none | none |

S6, S7 and S8 run only for the approval lines recorded; a run approved for the push alone ends `partial` with the rollover line as its `next`. S7 runs after S6 so that a closing comment can link the new task item.

**The one shared helper for ClickUp calls** is `lib/clickup_api.py`. Its `request(method, path, body=None)` follows the request function of `sc-issue-protocol/scripts/clickup_claim.py` (lines 104 to 133, read): standard library `urllib` only; the token only in the `Authorization` header; `Accept` and `Content-Type: application/json`; a 30-second timeout; HTTP 401 and 403 raise `auth`; HTTP 429 waits `Retry-After` once and retries once, then `rate_limited`; any other HTTP error is `http_<code>`; a network failure is `network`; an unreadable body is `bad_response`; and the caller catches every other exception so no traceback (and nothing in it) reaches output (lines 239 to 242). It does not import `clickup_claim.py`: that file is a command-line script of another skill, not a library, and its function would need three changes this skill depends on: the method set is closed to `GET`, `POST` and `PUT` (a `DELETE` raises before any socket is opened); a `POST` that times out or loses its connection after sending is reported `unknown` and never retried (the claim script never creates, so it never needed this); and a transport object is passed in so tests use a fake instead of patching `urllib`. A parity test (section 13) runs both functions against the same recorded cases so the two cannot drift on the behaviour they share. The worker safety code is treated the other way round, imported and not copied (S3 and section 9), because a second copy of a security control is a second thing to keep correct.

**What the model writes.** One worker job per run, the only model work in the skill: for every item, two or three sentences of what the work is and why it matters, and for a task item up to two acceptance lines of its own. It writes them into `texts.md`, one block per item key (`feature:<feature id>` or `task:<feature id>-<person id>`), each block holding two fill markers. Everything else in an item's text is written by scripts: the line "All instructions, results and discussion are on the GitHub issues linked below." (the wording of `/tmp/it4-clickup-build.py` line 13); the issue list of a task (cleaned title and link, cleaned by the rule of that script's `clean()`, lines 106 to 108: drop a leading `[FEATURE]`, `[Feature]`, `[BUG]`, `[Bug]`, `[CHORE]`, `[Other]` or `[decision]` tag and an optional colon, cut at 110 characters at a word boundary with "..."); a feature item's list of its tasks, each with its person and issue count (PLAN-DESIGN section 11.3, item 3); the fixed acceptance lines; and the last line about time. The worker is the planning skill's `iterplan-worker` (PLAN-DESIGN D8: `Read, Grep, Glob, Edit` only, its `Edit` confined by its guard to its own stubs) with a sixth prompt kind, `clickup-text`, whose prompt lives in this skill's `templates/prompts/`. The input files its pointer lists are `desired.json` (names, themes, cleaned titles) and the feature files of the planning run. Issue titles are text written by other people, so the worker has no shell and no token, and the prompt wraps every title in a delimited data block (PLAN-DESIGN section 8, "Issue and pull request text is untrusted data").

**How scripts check the model's text** (`texts --check`, rules and word lists in `data/jargon.json`, each rule a failing fixture in `test_texts.py`):

| Check | Rule |
|---|---|
| form | each block has 2 or 3 sentences, at most 35 words each and 90 in all; a task block has 0 to 2 extra acceptance lines of at most 25 words each; the stub's text outside the fill markers is byte-equal to the stub the driver wrote (PLAN-DESIGN section 8, "Why a stub filled with Edit") |
| no jargon | none of the listed internal words (for example "epic", "wave", "stub", "ruling", "lane", "plan hash", "run folder"), no code shapes (`E-`, `MAP-`, `HND-`, story ids such as `E1-F2-S1`), no backticks, no file paths, no em dash or en dash |
| links present | no URL and no bare `#<number>` in the sentences (links come only from the script's list); every story of a task appears exactly once in its list, with a link of the form `https://github.com/<owner>/<repo>/issues/<N>` |
| counts equal | blocks equal the items of `desired.json`; issues listed equal the task's stories; the feature item's task list equals its tasks; total issues equal the plan's stories |
| names | the task item's person is the planning config's `name` for the task's person id; no other person's name appears in a task block |

A failed check gives the worker's block back once with the failing rule; a second failure stops with `E-CLK-TEXT-CHECK` naming the item and rule.

## 4. No duplicates and resuming a half-finished push

**What the throwaway push cannot do.** `/tmp/it4-clickup-push.py` refuses to run when the receipt exists (line 10) and writes the receipt in a `finally` block (lines 35 to 37). So a push that stopped half way leaves a receipt that blocks every re-run, and a process killed before `finally` leaves no receipt at all, so a re-run creates every item a second time. The design below replaces the "receipt exists" rule with a write-ahead journal and a reconcile against live ClickUp.

**The mapping file is the proof.** Per iteration, `journal.jsonl` is the truth and `mapping.json` is a view rebuilt whole from it by `lib/journal.py` (written to a temporary file, then renamed), the way PLAN-DESIGN rebuilds `state.json` from receipts. Only `lib/journal.py` writes either file, and it appends and flushes each event before it returns.

`mapping.json`, schema `iteration-clickup-map/1`:

| Key | Holds |
|---|---|
| `schema`, `iteration` | the schema word; the iteration key, title, start and end dates |
| `list` | target list id and workspace id at creation |
| `origin`, `imported_from` | `skill` or `imported`; for an import, the receipt path and its SHA-256 |
| `items[].item_key` | `feature:<feature id>`, `task:<feature id>-<person id>`, or for an imported item of the old shape `legacy:<clickup id>`; unique per file |
| `items[].kind`, `parent_key` | `feature`, `task`, `legacy-parent` or `legacy-task`; the parent's item key |
| `items[].state` | `intent`, `created`, `verified`, `unknown`, `gone` or `closed` (derived from the last event) |
| `items[].clickup_id`, `url`, `name`, `parent_clickup_id` | as returned by ClickUp and read back |
| `items[].person_id`, `assignee_ids` | planning person id; ClickUp user ids |
| `items[].issues` | every story as `Owner/Repo#N` (never a bare number) |
| `items[].due_ms` | the due date sent |
| `items[].sent_sha256` | SHA-256 of the canonical JSON body sent (name, description, status, priority, tags, due, assignees, Department, parent) |
| `items[].live_name_sha256`, `live_desc_sha256` | SHA-256 of the name and description as read back after the write; the base for hand-edit detection (ClickUp may normalise markdown, so the read-back value is stored, not the sent one) |
| `items[].last_action`, `run`, `closed` | the last action id and run id; for a closed item the time, the reason word and the run that closed it |

`journal.jsonl`, one JSON object per line, every line with `v`, `ev`, `run`, `action`, `item_key` and `at`:

| Event | Written | Extra fields |
|---|---|---|
| `intent` | before any POST or PUT, flushed to disk first | `op` (`create`, `close`, `comment`, `reassign`, `update-text`), `list`, `parent_clickup_id`, `name`, `sent_sha256` or the comment's SHA-256 |
| `created` | after a 2xx create, or when the reconcile finds the item | `clickup_id`, `url`, `found_by` (`response` or `reconcile`) |
| `verified` | after the read-back equals what was sent | `live_name_sha256`, `live_desc_sha256`, status, assignee ids |
| `already-correct` | the read before a change shows the wanted value | the value read |
| `drift` | the read before a change shows a value that is neither the one seen at preview nor the wanted one | seen at preview, read now |
| `failed` | ClickUp refused the call with a 4xx other than 401, 403, 429 | `reason` |
| `unknown` | a timeout, connection loss or 5xx after the request was sent | `reason` |
| `gone` | a read shows a mapped item no longer exists | none |
| `adopted`, `imported` | a person's `adopt` ruling; `--import-receipt` | the ruling's quoted words; the receipt hash |

**Idempotency per kind of call:**

| Call (from `data/api-surface.json`) | Repeat-safe? | Rule |
|---|---|---|
| any `GET` | yes | retried by the helper's 429 rule; a failure is a read error, never a write |
| `POST /list/{list_id}/task` (create; body as the push script, lines 17 to 20, plus `parent` for a task item) | no | write-ahead `intent`, then one send. A 429 is a refusal, so the helper's single retry is allowed. A timeout, connection loss or 5xx after sending records `unknown` and is never resent until the reconcile below has run |
| `PUT /task/{task_id}` (status, assignees `add` and `rem`, name, description) | yes, by desired value | read first: the wanted value already there is `already-correct` and nothing is sent; a value other than the one seen at preview is `drift` and nothing is sent; otherwise write, then read back |
| `POST /task/{task_id}/comment` (UNVERIFIED endpoint) | no | write-ahead `intent`; the comment's last line is `Sync record: <action id>`; before sending, the task's comments are read and a comment holding that line means `already-correct`; when comments cannot be read, an `intent` without an outcome is recorded `unknown` and not resent; the person sees it in `apply-log.md` |
| `DELETE` anything, any time-entry path | never | the helper raises before opening a socket (section 10) |

**The reconcile** (`lib/journal.py`, run by `derive` and again at the start of `apply --push`). For every item whose last event is `intent` or `unknown` (no `created`):

1. Take a complete listing of the target list: subtasks and closed tasks included, paged until an empty page (as `clickup_claim.py` lines 184 to 206 page; a listing stopped by the page cap proves nothing, so the run stops with `E-CLK-PAGE-CAP` and creates nothing).
2. Candidates are live tasks with the exact intended name and the intended parent (none for a feature item) that no mapping file the run read already holds.
3. A candidate for a task item must also hold the link of the item's first story in its description, matched by the GitHub-link rule of `clickup_claim.py` `match_rule` (lines 148 to 160: case-insensitive, not followed by another digit). When the task's `date_created` field reads (UNVERIFIED field), a candidate created more than 5 minutes before the `intent` is dropped.
4. Exactly one candidate: append `created` with `found_by: reconcile`, then read it back and append `verified`. None: the item may be created (once). Two or more: stop with `E-CLK-AMBIGUOUS`, a wait that lists each candidate's id, link and creation time and asks for one line `adopt <item key> <task id>`; the other candidates are then listed in the next preview as items this skill made twice, offered for closing with a comment under the next approval, never deleted.

Whether a task created a moment ago appears at once in the listing is UNVERIFIED, so an item whose `intent` is less than 60 seconds old and has no candidate is listed again once after the 60 seconds before it may be created.

**Resuming after a crash**, by where the process stopped (each case is a test in `test_reconcile_resume.py`):

| Stopped | On resume |
|---|---|
| before the `intent` line | nothing happened; the item is created |
| after `intent`, before the POST left | the reconcile finds nothing; the item is created once |
| after ClickUp created it, before `created` was written | the reconcile finds exactly one; it is adopted and read back; no second POST |
| after `created`, before `verified` | the item is read back and `verified` or listed with its difference |
| a feature item verified, some of its task items not | the remaining task items are created under the verified parent; a task item is never created under a parent that is not `verified` |
| in the rollover, between a status write and its comment | the status read shows the wanted value (`already-correct`); the comment is checked by its `Sync record` line |

The same approval covers a resume while the hashes of `preview.json` and `changes.json` are unchanged; the journal is not part of those hashes, so recorded progress never voids an approval.

**A re-run for the same iteration** (the plan changed after the push, for example a new planning run with an amended config). `derive` compares the desired items with the mapping by item key; keys come from the config's stable feature and person ids, so a renamed feature keeps its key. A key that is desired and not mapped becomes a create row. A mapped key no longer desired (a person has no story left in a feature) becomes a close row with a comment. A key in both whose issues, person or name differ becomes an update row: new description (only when the live description hash equals `live_desc_sha256`, else `hand-edited`, section 8), `reassign` with assignees `add` and `rem`, or a rename. Each row is in the new preview and needs the new approval. A key already `verified` with the same body is `unchanged` and sends nothing.

**Importing the hand-made receipts.** `--import-receipt` turns a receipt made by hand into a mapping file with `origin: imported`, after a read that each listed id exists live. For the current iteration (for example Iteration 4 before its first run by this skill) every receipt item must map to a desired item key, a feature item by its name `<prefix> iteration <n>: <feature name>` and a task item by `<person name>: iteration <n>, <feature name> (...)`, or the run stops with `E-CLK-IMPORT-UNMATCHED`, because an unmatched existing item would let the push create its twin. For a previous iteration, items of the old shape become `legacy-parent` and `legacy-task` and need no key match.

## 5. Rollover review against the previous iteration

`lib/rollover.py` is pure: it takes `inputs/previous-projection.json`, `inputs/plan-projection.json`, `live/github-<n>.json`, `live/clickup-<n>.json` and the rulings, and returns `rollover.json`. No model judges an outcome, and no score is used: each outcome carries the one rule that fired.

**Which stories are reviewed.** Every story of the previous iteration: each issue of each item in the previous mapping file, and each story of the previous published handoff's `stories.json` (so stories that never had a ClickUp item are still reported, as `no-old-item`).

**Evidence and its order of authority.**

| Rank | Source | Decides | Never decides |
|---|---|---|---|
| 1 | an approver ruling `handled <Owner/Repo#N> <how> [<Owner/Repo#M>]`, recorded with the approver's quoted words (section 7 channels) | `handled-otherwise` and its `how` | anything else |
| 2 | live GitHub: state, state reason, the repository the issue is returned under | done, cancelled, duplicate, moved to another repository; whether a planned story is still open | who works on it |
| 3 | the new plan (`inputs/plan-projection.json`) | whether the story rolled over, and to whom (its task's person) | whether it is done |
| 4 | the old mapping file (or the imported receipt), then the previous handoff's `stories.json` | which old ClickUp item holds the story; the previous person (the old item's assignee, else the handoff's `owner`, both recorded when they differ) | the outcome |
| 5 | the old item's live ClickUp status | only whether a write is still needed (`already-correct`) or the item changed by hand (`drift`) | any story's outcome |

When sources disagree the higher rank wins, except one case that is never settled by rank: a story the new plan holds that GitHub shows closed means the plan is stale, so it is `conflict`, listed, and its old item is left.

**Outcome rules, first match wins** (closed words in `data/vocabulary.json`):

| # | Rule | Outcome |
|---|---|---|
| 1 | an approver `handled` ruling names the story | `handled-otherwise` (`how`: `duplicate`, `replaced`, `merged-into`, `split-into` or `moved-repo`) |
| 2 | the GitHub read failed, or a bare issue number has no repository (section "Iteration 3" below) | `unreadable` |
| 3 | GitHub returns the issue under a different repository than recorded (a transfer; how `gh` reports a transfer is UNVERIFIED) | `handled-otherwise`, `how: moved-repo` |
| 4 | the new plan holds the story and GitHub shows it closed | `conflict` |
| 5 | the new plan holds the story, open, and its new person is the previous person | `rolled-over-same` |
| 6 | the new plan holds the story, open, under another person | `rolled-over-other` |
| 7 | closed with state reason `duplicate` (whether GitHub returns that value for these repositories is UNVERIFIED) | `handled-otherwise`, `how: duplicate` |
| 8 | closed with state reason `completed`, or with no reason (a design choice the owner confirms, Q4) | `done` |
| 9 | closed with state reason `not_planned` | `cancelled` |
| 10 | open and not in the new plan | `dropped` |

**ClickUp action per old item**, decided from its stories' outcomes (`data/vocabulary.json` holds the action words):

| Old item's stories | Action | What is written |
|---|---|---|
| every story has an outcome of rules 1, 3 or 5 to 10 | `close` | the status becomes the team file's `status_closed`, then one comment (template `close-comment.md`): one line per story with its outcome, for a rolled-over story the new task's link, and the line "Time logged on this task stays here." ending with `Sync record: <action id>` |
| any story is `unreadable` or `conflict` | `leave` | nothing; `rollover.md` names the story and why; the next run settles it |
| the item is already closed live | `comment` | the same comment only, when its `Sync record` line is not there yet (`already-correct` when it is) |
| a parent item (feature or legacy parent) | `close` only after every live subtask under it, mapped or hand-made, reads closed; else `leave` | as `close` |
| none of its stories is in the previous iteration any more (cannot happen for a mapped item; guarded) | `leave` | nothing |

Per outcome, what a story contributes to that comment and to the new iteration:

| Outcome | Line in the old item's comment | New iteration |
|---|---|---|
| `done` | "<repo> #<N>: done (closed on GitHub)." | nothing |
| `cancelled` | "<repo> #<N>: cancelled (closed as not planned)." | nothing |
| `rolled-over-same` | "<repo> #<N>: continues in <iteration> on <link of the person's new task>." | the story is on that person's new task item (from the plan) |
| `rolled-over-other` | "<repo> #<N>: continues in <iteration> with <new person> on <link>." | as above, under the new person |
| `dropped` | "<repo> #<N>: still open on GitHub and not planned for <iteration>." | nothing |
| `handled-otherwise` | "<repo> #<N>: <how in words> <reference>." | nothing |
| `no-old-item` | none (no old item) | listed in `rollover.md` only |

Never done to an old item: delete it, delete or move its time, reopen it, re-parent it under a new feature, or reassign it. Re-parenting (`move`) and cross-iteration reassignment are left out of the defaults on purpose: the old item's logged time belongs to the old iteration, and moving or reassigning it would count that time under the new iteration's feature or under a person who did not log it. `move` exists only as a write kind that is off in the team file (`writes.move: false`) and that the ClickUp API's support for re-parenting has not been checked for (UNVERIFIED). `reassign` is used only inside one iteration (section 4, "A re-run for the same iteration").

**The old person-as-epic shape of Iteration 3.** The Iteration 3 receipt (`/home/coder/workspaces/IronFlow/.dev/onboarding-doc-20260831/clickup/ironclaude-iteration-3-20261128-push-receipt.json`, read) holds one parent, `1dfj1yrxh1d` ("IronClaude iteration 3: Leandro's epic E3 and William's epic E4", no assignee), and two subtasks: `1dfj1yrxh1e` (Leandro Machado, 12 stories) and `1dfj1yrxh1f` (William Surmak, 2 stories), list `901715162567`, due `2026-12-06`. It lists issues as bare numbers. `--import-receipt` makes them `legacy-parent` and `legacy-task` items. A bare number gets a repository only with `--default-repo <owner/name>`, and only when the previous handoff holds a story file of that bare number with no repository prefix (`.dev/iterations/iteration-3/stories/552.md` exists, while stories of other repositories have prefixed names such as `coder-544.md`, `infradocs-26.md` and `ironops-3.md`); the import records `repo_source: default-repo` for each, and `rollover.md` shows it. Without `--default-repo` such a story is `unreadable`. This matters: Iteration 4 also holds IronbellyOrg/Coder issue 552 (coordinator-ensure follow-up findings) on Clay's Coordinators and watchers task, so a bare 552 must never match it. Previous people are matched to planning person ids by the team file's `aliases` (the handoff calls William `swill-ib`, the receipt `William Surmak`); a person no longer in the planning config (Leandro, who left on 4 December per `.dev/iterations/iteration-4/README.md` line 3) keeps the receipt's name as text.

**The "[Placeholder] William Surmak ..." subtasks** William made himself are in no mapping file, so `derive` lists them as hand-made (section 6) and changes nothing on them. Where they sit (under `1dfj1yrxh1d` or elsewhere) and their ids are not in any file read (UNVERIFIED); if one sits under `1dfj1yrxh1d` and is open, the parent's action is `leave`.

**Worked example: the Iteration 3 items against the Iteration 4 plan.** Derived from `.dev/iterations/iteration-3/stories.json` (58 stories; Leandro's 12 and William's 2 equal the receipt's issue lists), `.dev/iterations/iteration-4/stories.json` (129 stories; 22 carry the note "carried over from Iteration 3") and the Iteration 4 push receipt (task item ids). Live GitHub state was not read (design only), so the outcome of every story absent from the Iteration 4 plan is UNVERIFIED. All issues below are IronbellyOrg/IronClaude issues.

| Old item | Story (IronbellyOrg/IronClaude issue, a few words) | In the Iteration 4 plan | Outcome (rule) | Line in the old item's comment |
|---|---|---|---|---|
| `1dfj1yrxh1e` (Leandro) | 733, unattended mode for /sc:implement | Clay, Worker safety and review quality, task `1dfj1yrzvp7` | `rolled-over-other` (6) | continues with Clay on `1dfj1yrzvp7` |
| `1dfj1yrxh1e` | 825, launch-level guard does not protect integration | William, same feature, task `1dfj1yrzvp8` | `rolled-over-other` (6); the Iteration 4 note says pull request 952 merged on 3 December, so a live read that finds it closed gives `conflict` (4) | continues with William on `1dfj1yrzvp8` |
| `1dfj1yrxh1e` | 465, verifier report delivery failure | William, task `1dfj1yrzvp8` | `rolled-over-other` (6) | as above |
| `1dfj1yrxh1e` | 603, spec-panel review phase | William, task `1dfj1yrzvp8` | `rolled-over-other` (6) | as above |
| `1dfj1yrxh1e` | 376, adversarial scoring rubric mix | Clay, task `1dfj1yrzvp7` | `rolled-over-other` (6) | continues with Clay on `1dfj1yrzvp7` |
| `1dfj1yrxh1e` | 552, issues classified as blockers too often | Clay, task `1dfj1yrzvp7` (not Coder 552 on `1dfj1yrzvp4`) | `rolled-over-other` (6) | as above |
| `1dfj1yrxh1e` | 618, ruff version follows the Coder image pin | William, Developer tooling, release and harness, task `1dfj1yrzvpf` | `rolled-over-other` (6) | continues with William on `1dfj1yrzvpf` |
| `1dfj1yrxh1e` | 313, tests must not depend on old logs | William, task `1dfj1yrzvpf` | `rolled-over-other` (6) | as above |
| `1dfj1yrxh1e` | 446, retry index.lock before reporting blocked | absent | UNVERIFIED: `done` (8), `cancelled` (9) or `dropped` (10) by live state; README line 3 says every open Iteration 3 issue moved into Iteration 4 on 4 December, which points to closed | by outcome |
| `1dfj1yrxh1e` | 699, claim makes the worktree without an agent | absent | UNVERIFIED, as 446 | by outcome |
| `1dfj1yrxh1e` | 702, protect the default branch | absent (Iteration 4 files call it "outside this planning set; read its current status") | UNVERIFIED, as 446 | by outcome |
| `1dfj1yrxh1e` | 333, crash-recovery bootstrap scan exits non-zero | absent | UNVERIFIED, as 446 | by outcome |
| `1dfj1yrxh1f` (William) | 540, swarm run does not write done.json | absent | UNVERIFIED, as 446 | by outcome |
| `1dfj1yrxh1f` | 555, detached swarm child drops output | absent | UNVERIFIED, as 446 | by outcome |

Resulting actions, all in `changes.json` and approved by the rollover line: `1dfj1yrxh1e` `close` with one comment of 12 lines (or `leave` if any of 446, 699, 702, 333 reads `unreadable`, or 825 reads `conflict`); `1dfj1yrxh1f` `close` with a comment of 2 lines; `1dfj1yrxh1d` `close` after both, unless an open hand-made subtask sits under it (`leave`). Ryan's and Clay's Iteration 3 stories (epics E1 and E2, 44 entries of `stories.json`; the other 14 of the 22 carried stories are theirs) had no Iteration 3 ClickUp item in the receipt, so they are `no-old-item`: listed, nothing written. No outcome in this example is `rolled-over-same`, because Leandro left and William's two stories are not in Iteration 4.

One gap the adapter must handle: `.dev/iterations/iteration-3/stories/` holds 15 story files that `stories.json` does not list (354, 721, 761, 867, 877, 878, 879, 901, 915, 922, 926, `coder-544`, `infradocs-26`, `ironops-3`, `ironops-5`; they belong to the addendum epic files E1B, E2B and E4B, for example `epics/E4B-swill-ib.md`, three issues the owner moved into Iteration 3 on 30 November). The previous-handoff adapter lists every story file and reports each one missing from `stories.json` as `no-old-item` with a warning line, unless a mapping item lists it. Whether William's placeholders track the E4B issues is UNVERIFIED.

## 6. Hand-made tasks

**How they are found.** A task is hand-made when its id is in no mapping file the run read (the current iteration's and the previous iteration's; with `--import-receipt` the receipts made by hand count as mappings). The scanned lists are the target list and every list a read mapping names; for Iterations 3 and 4 that is one list, `901715162567`, which also holds other work (the same folder holds receipts of other pushes, for example `ironclaude-v5-impact-validation-20261104-push-receipt.json`; which list they used was not read). So `derive` lists in detail only the hand-made tasks that relate to the iteration, and counts the rest in one line:

| Related when | Example |
|---|---|
| it sits under a mapped parent (any depth the listing shows) | a placeholder subtask under `1dfj1yrxh1d` (UNVERIFIED whether one exists) |
| its description or a custom field value links a story of either iteration, by the GitHub-link rule of `clickup_claim.py` `match_rule` | a task that links IronbellyOrg/IronClaude issue 618 |
| it is open and assigned to a person of either iteration | the "[Placeholder] William Surmak ..." subtasks, if assigned to William (UNVERIFIED) |

**How they are listed.** `handmade.md` gives one line per related task: its name, link, parent, status, assignees, the stories it links with each story's outcome in this run, and one plain sentence of what the skill would suggest (for example "It links IronClaude #618, which is now on William's Iteration 4 task; closing it would avoid two places for one piece of work."). Each line carries the offered action ids: `h-<nn> close` (closed status plus a comment saying why) and `h-<nn> comment` (a comment only). No other action is ever offered for a hand-made task: never a reassignment, rename, text edit, move, tag change or deletion. `handmade.json` records, per action id, the task id, the action, the full comment text's SHA-256, and the status, assignees and name seen at preview.

**What a change needs.** Only the named approval of section 7, `approved ap-<run id>-handmade-<code> h-<nn>[,h-<nn>]`, which names every action it approves; there is no "all" word, and a hand-made task is never covered by the push or rollover lines. A hand-made task that blocks a parent's close (an open subtask under a mapped parent) keeps that parent at `leave` until it is closed by a person or by a named action. Unless a named action is approved, the run's only effect on a hand-made task is a line in a file.

## 7. Approval points

Three separate lines, each bound to the SHA-256 of one machine file the owner's plain-English file was built from; the code is the first 12 hex characters, as PLAN-DESIGN's plan code (section 10). The run id is in every line, so no approval carries over to another run. A push can be approved without the rollover, and neither covers a hand-made task. This answers PLAN-DESIGN Q21's preconditions (a) to (d): a preview the owner approves, a push line that is never the plan's line, a receipt after the push, and no item created twice (section 4).

| Approval | What the owner reads | The exact line | Binds | Optional words |
|---|---|---|---|---|
| Push | `preview.md`, part 1: target list (name, id, folder), the counts, the fields in words (status to do, priority high, tags, Department AI, due date as a date), then every item with its name, assignee and full text | `approved ap-<run id>-push-<code>` | `preview.json`: every create body, the list id, the due date and the assignee ids | none |
| Rollover changes | `preview.md`, part 2, and `rollover.md`: every previous story with its outcome and rule; every old item with its action and the full comment it would get; every item left, with why | `approved ap-<run id>-rollover-<code>` | `changes.json`: per action id the task id, the action, the status, assignees and name seen at preview, the new value, the comment text | `except a-<nn>[,a-<nn>]` drops named actions |
| Hand-made changes | `preview.md`, part 3, and `handmade.md` | `approved ap-<run id>-handmade-<code> h-<nn>[,h-<nn>]` | `handmade.json` | none; the line must name each action id |

Two rulings, recorded by `iterclick ruling add --kind adopt|handled ... --source "<quoted words>"` into `rulings.tsv` (append-only, PLAN-DESIGN's `lib/rulings.py` pattern), use the same channels and record the approver's quoted words: `adopt <item key> <task id>` (answers `E-CLK-AMBIGUOUS`, section 4) and `handled <Owner/Repo#N> <how> [<Owner/Repo#M>]` (section 5, rule 1). A ruling changes `rollover.json` or the reconcile, so the preview is rebuilt and earlier codes no longer match.

**Who may approve and how it may arrive.** Only the approver: the person with `role: approver` in the planning run's `config.lock.json` (PLAN-DESIGN section 6), and the team file's `approver` must name the same person id (else `E-CLK-CONFIG-INVALID`). The line counts from the channels of `WORKER-CONTRACT.md` WC-3 (lines 60 to 64, read): (a) the approver's own chat message in the current conversation; (c) a coordinator's relay from its own chat session that quotes the approver's exact line, recorded with the channel `relay`, the coordinator's name, the quoted words and the time; (b) a dashboard answer, only once that answer path is released. Never counted: another agent's message, a coordinator's own words or summary, a paraphrase, a bare "approved" or "go ahead", a line for another run or another code, any file. This is the same rule as PLAN-DESIGN DV1. `iterclick ruling approve --message M --at T --by <person id> --channel chat|relay [--relayed-by NAME]` records it and refuses anything that is not exactly one of the three lines for this run and the current code (`E-CLK-APPROVAL-REFUSED`).

**A changed file voids an earlier approval.** Every `apply` verb recomputes the SHA-256 of the file its line binds and refuses on a difference (`E-CLK-APPROVAL-STALE`, exit 4). Nothing that happens after the preview rewrites a bound file: the live re-read inside `apply` never edits `preview.json` or `changes.json`; it only decides per row whether to write (`already-present`, `already-correct`, `drift`). So a resume under the same approval writes at most what the owner read, never more. A new preview (a ruling, a new planning run, a changed config) always gets new codes.

**Written before and after.** Before: `preview.md` ends with the exact lines and one line per answer saying what it does ("`approved ...-push-...`: creates the N items above in list <name>; nothing else changes." "`approved ...-rollover-...`: closes or comments on the old items above; nothing is deleted and logged time stays." "No answer: nothing is written to ClickUp."); `record.md` records "waiting for approval" with the three codes; a standalone run ends its message with one `DECISION NEEDED:` line naming `preview.md`'s path (WC-20, PLAN-DESIGN D3). After: one row in `approvals.tsv` (time, kind, exact line, bound hash, channel, relayed by, quoted words, person id), one line in `record.md`, then the matching `apply` step.

## 8. Failure handling

Every failure ends as a code in `data/error-codes.json`, `refs/errors.md` and `SKILL.md` (both ways, PLAN-DESIGN rule R20), a line in `record.md` and `apply-log.md`, and the result block. "Stop" prints the block; "not a stop" sets `outcome: partial` and adds one sentence to `escalations`.

| Failure | Detection | Recorded | The run does | The person is told |
|---|---|---|---|---|
| A refused call (HTTP 4xx other than 401, 403, 429) | the helper's `http_<code>` | `failed` event with the reason | that row is not done; a row that needs it (a task item under a parent that failed) is not attempted and is journaled `failed` with `requires <action id>`; other rows go on | `E-CLK-WRITE-FAILED` (not a stop): which item, which call, the code |
| Rate limit (HTTP 429) | the helper | nothing for the first; for the second, the step's stop in `state.json` | waits `Retry-After` once and retries once (`clickup_claim.py` lines 119 to 123); a second 429 stops the step. A 429 is a refusal, so no `unknown` is recorded and nothing is created twice | `E-CLK-RATE-LIMITED` (stop, exit 3): run `--resume <run id>` later; the same approval still holds |
| Authentication (HTTP 401 or 403) | the helper's `auth` | the stop | stops at once, makes no further call; at S0 this is before any preview | `E-CLK-AUTH` (stop, exit 4): the token's account cannot read or write the list; check the token's user and its access to the workspace |
| Page cap | a listing ends without an empty page (`max_pages`, default 20, as `clickup_claim.py` lines 203 to 206) | the stop | creates nothing and plans nothing, because "no duplicate exists" cannot be proven | `E-CLK-PAGE-CAP` (stop, exit 3): raise `max_pages` in the team file |
| A timeout, connection loss, 5xx or unreadable answer after a POST was sent | the helper's `network`, `http_5xx` or `bad_response` on a POST | `unknown` event | stops the write step; the reconcile of the next run settles it (section 4) | `E-CLK-WRITE-UNKNOWN` (stop, exit 1): run `--resume`; nothing will be created twice |
| A read failure (GET) | the helper | the stop | stops the step; no write follows a failed read | `E-CLK-READ` (stop, exit 3) |
| An item changed by hand since the preview | the GET before every change: status, assignees, name, parent or description hash differ from the value seen at preview | `drift` event with both values | that change is not written; the item is listed | `E-CLK-DRIFT` (not a stop): a new run shows a new preview from the live state |
| A text edited by hand inside one iteration | the live description hash differs from `live_desc_sha256` | `drift`, reason `hand-edited` | the update row is never sent; only a hand-made-style named action (`h-<nn>`) in a later preview could change it | listed in the next preview as "edited by hand; left as it is" |
| A ClickUp item deleted by hand | a read of a mapped id returns not found (the exact HTTP status ClickUp gives is UNVERIFIED; the helper maps 404 and ClickUp's task-not-found answer to `gone`) | `gone` event | an old item: no action. A current item: the next preview offers a new create row, saying that time logged on the deleted item is gone with it and cannot be brought back by the skill | listed |
| A partly applied rollover | the journal holds some `verified` actions | nothing new | `--resume` reads each task again; done actions read `already-correct`; the rest go on under the same approval while `changes.json` is unchanged | the counts of done and left |
| A missing token | `CLICKUP_API_TOKEN` empty or unset, checked by S0 before any call | the stop | standalone: stops before any read; nested: writes the contract with `outcome: skipped`, `reason: no_token` (the `skipped` status of `clickup_claim.py` lines 164 to 166), and the planning run continues | `E-CLK-NO-TOKEN`: set the variable in the shell that runs Claude Code; it is never asked for in chat |
| A wrong list id | `GET /list/{id}` fails, or its folder differs from the team file's `folder_id`, or the token's user cannot read it | the stop | stops at S0, before any listing | `E-CLK-LIST`: the list id, and the folder it really sits in when that read |
| The workspace in `CLICKUP_WORKSPACE_ID` differs from the team file | S0 compares when the variable is set (it is the claim script's variable) | the stop | stops at S0 | `E-CLK-WORKSPACE-MISMATCH` |
| Two live tasks match one unrecorded item | the reconcile | the wait | no create; waits for an `adopt` ruling | `E-CLK-AMBIGUOUS` (wait, exit 5) with one line per candidate |
| The text worker fails, or the guard preflight fails | missing or still-stub `texts.md`; the planning skill's preflight result | the stop | replaces the worker once | `E-CLK-WORKER-STALLED` (stop, exit 4) with the cause |
| The planning skill's worker library is not installed | S0 looks for it in the installed then the project copy | the stop | stops before S3 | `E-CLK-NEEDS-PLAN-SKILL` |

Other codes, each a usage or guard stop: `E-CLK-NOT-A-PERSON-SESSION`, `E-CLK-RUN-NOT-FOUND`, `E-CLK-RUN-LOCKED`, `E-CLK-CONFIG-MISSING`, `E-CLK-CONFIG-INVALID`, `E-CLK-PLAN-NOT-READY`, `E-CLK-PLAN-SHAPE`, `E-CLK-NO-DUE-DATE`, `E-CLK-IMPORT-UNMATCHED`, `E-CLK-TEXT-CHECK`, `E-CLK-APPROVAL-REFUSED`, `E-CLK-APPROVAL-STALE`, `E-CLK-NOT-APPROVED`. That is 27 codes in all (14 in the table, 13 here), each with its exit code in `data/error-codes.json`.

## 9. How the planning skill calls it

**Parameter and default.** The planning team file's `clickup_skill` (PLAN-DESIGN section 6, line 225), default `iteration-clickup`; `none` calls nothing. The value is read from the run's `config.lock.json`, so a resumed planning run keeps it; a change made with `--amend-config` marks only wave 13 stale (PLAN-DESIGN line 233).

**What the planning skill passes in** (wave 13, once, through the Skill tool, as `/sc:implement` calls `sc:impact-protocol` and then reads only its contract, `sc-impact-protocol/SKILL.md` line 15):

```text
Skill sc:<clickup_skill>-protocol
  --plan-run <planning run dir> --iteration "<iteration title>"
  --caller sc:iteration-plan-protocol --output-dir <planning run dir>/clickup
```

The iteration title is a cross-check only: the nested skill reads the title from the run's `facts.json` and stops with `E-CLK-PLAN-SHAPE` when the two differ. The ClickUp team file is found by its own default path (section 11); the planning skill knows nothing about ClickUp ids.

**What the nested call does.** Steps S0 to S4, then `finish`: it reads live ClickUp and GitHub, runs the text worker, writes the preview, and stops. It never waits (the planning skill has exactly four waits, PLAN-DESIGN D3, and this adds none), never writes to ClickUp (no approval can exist yet), and never stops the planning run.

**What it reads back:** only `<planning run dir>/clickup/return-contract.yaml`, root key `iteration_clickup_return`:

| Key | Value |
|---|---|
| `run` | the ClickUp run id, or null |
| `outcome` | `awaiting-approval`, `skipped`, `complete`, `partial` or `stopped` (`complete` when there is nothing to create or change) |
| `reason` | for `skipped` or `stopped`: `no_token`, `config_missing`, or the stop code |
| `preview` | absolute path of `preview.md`, or null |
| `codes` | `{push, rollover, handmade}`: the three 12-hex codes, null when there is nothing to approve |
| `counts` | `{create, unchanged, close, comment, leave, handmade}` |
| `escalations` | one sentence per item that waits on a person |
| `next` | the one exact next action, for example `/sc:iteration-clickup --resume <run id>` with the line to type |
| `caller`, `contract_path` | as `sc-impact-protocol` records them |

The same keys, minus `caller` and `contract_path`, form the result block a standalone run prints last (`templates/build/result.md`, pinned by `tests/skills/test_iteration_clickup_return_contract.py`).

**If the call is skipped, absent or fails.** `none`: wave 13 records `clickup: skipped (clickup_skill is none)`. No skill file at either path: `clickup: absent (<value>)`. The skill runs but writes no contract, or an unreadable one: `clickup: failed (no contract)`. A contract with `outcome: stopped`: `clickup: stopped (<code>)`. In every case, and on success, wave 13 adds exactly one line to `record.md` and prints one line `clickup: <outcome>; next: <next or none>` just before its result block; the planning run's nine-key block, its `outcome`, its plan hash, its board writes and its handoffs do not change. The ClickUp result never makes the planning run `partial` or `stopped`.

**How the person resumes later.** From any session: `/sc:iteration-clickup --resume <run id>` with the approval line in the same message (recorded by S5 before S6 runs), or, when the nested call never ran or failed, `/sc:iteration-clickup --plan-run <planning run dir>` to start fresh. A planning run resumed or refreshed later that produces a new plan hash makes the earlier ClickUp preview's plan input stale: the ClickUp skill compares the plan hash it recorded with the planning run's current one at every resume and refuses with `E-CLK-PLAN-NOT-READY` until a new ClickUp run is started.

**The exact change this needs in the planning design** (one paragraph, to be added by a later revision as the missing subsection "Wave 13 and the ClickUp skill" of PLAN-DESIGN section 12; this design does not edit that file):

> **Wave 13 and the ClickUp skill.** After `status --final` records `Status: complete` and before the result block is printed, wave 13 reads `clickup_skill` from `config.lock.json`. For `none` it records `clickup: skipped`. Otherwise it looks for `sc-<value>-protocol/SKILL.md` in `~/.claude/skills/` and then in the project `.claude/skills/`; when neither exists it records `clickup: absent`. When one exists it invokes `Skill sc:<value>-protocol` once with `--plan-run <run dir> --iteration "<title>" --caller sc:iteration-plan-protocol --output-dir <run dir>/clickup`, reads only `<run dir>/clickup/return-contract.yaml`, records its `outcome` and `next` in `record.md` (a missing or unreadable contract is `clickup: failed`), and prints one line `clickup: <outcome>; next: <next>` before the result block. The called skill writes only that folder inside the run folder, never waits and never writes to ClickUp in this call. Nothing else in the run changes: not the nine keys of the block, the outcome, the plan hash, the board writes or the handoffs. For this one call the skill's `allowed-tools` gain `Skill` (section 3 lists `Read, Write, Edit, Bash, Task` and "No `Skill`"), and the protocol test pins that the only Skill invocation in the skill folder names `sc:<clickup_skill>-protocol` built from the locked config value. The `worker` verb's pointer-file and guard-preflight code lives in `scripts/lib/worker.py`, which the ClickUp skill imports from the installed planning skill, and `iterplan-worker` serves a sixth prompt kind, `clickup-text`, whose prompt and stub the ClickUp skill ships; the agent's body names no closed list of prompt kinds, so the kind adds no change to its pinned body.

Three parts of that paragraph change the planning skill, and each is the smallest form found: `Skill` in `allowed-tools` is needed because PLAN-DESIGN section 3 line 93 gives the planning skill no tool that can start another skill; `lib/worker.py` keeps one copy of the guard preflight (a second copy of a safety check could drift); the sixth prompt kind avoids a second guarded agent. The agent body rule matters because `tests/agents/test_agent_frontmatter_policy.py` pins every agent body and a change needs the yes of the owner of issue 769 (PLAN-DESIGN section 14).

## 10. Safety and secrets

**The token.** It lives only in `CLICKUP_API_TOKEN`. Only `lib/clickup_api.py` reads its value, at the moment of a request, and sends it only in the `Authorization` header, as `clickup_claim.py` does (line 109). It is never an argument of a subprocess (no `curl`), never in a file, prompt, log line, journal event, exception message or result block. S0 checks only that the variable is set and not empty. The team file loader refuses a token-shaped value (a `pk_` prefix), as PLAN-DESIGN's loader refuses token-shaped config values (section 6, "Validation"). Every verb catches every exception at its edge and prints a closed reason, never a traceback (`clickup_claim.py` lines 239 to 242). The model never sees it: the text worker has no shell, and no prompt is built from the environment.

**What is logged.** Per call: the method, the path with its ids, the HTTP status, the item key and the action id. Never a request header, never a request body (the bodies are already in `preview.json` and `changes.json`), never the text of a hand-made task (only its name, link, status, assignees, the SHA-256 of its description and the GitHub links found in it).

**The order of reads and writes, for every write.** (1) Read live: a complete listing at the start of the step, and a GET of the one task just before each change. (2) Compare with the value seen at preview and with the wanted value: `already-correct`, `drift`, or go on. (3) Append the `intent` event and flush it. (4) Write once. (5) Read back and append `verified`, or record the difference. A write never follows a failed read.

**A write allow-list per step.** `apply` builds the exact set of allowed writes from the approved file (for the push, `POST` to the target list with the item keys of `preview.json`; for the rollover, `PUT` and comment `POST` on the task ids of `changes.json`; for hand-made changes, only the task ids the line names) and passes it to the transport, which refuses any other method, list or task id before opening a socket. The transport's method set is `GET`, `POST` and `PUT`; it has no `DELETE` and no time-entry path, so "never delete a task" and "logged time survives" hold by construction, not by care. Closing is a status change plus a comment, never anything else.

**Worker contract and unattended runs.** On the never-as-worker list; no `--unattended` mode and no `## Unattended mode` section (PLAN-DESIGN rule R16 and R17). A coordinator may run it only on the person's recorded authorization, and every approval still needs the approver's exact line by a WC-3 channel (section 7). The nested call from the planning skill writes nothing outward. The skill calls no Orca command.

**GitHub and git.** `lib/gh_read.py` runs only `gh api` GET calls with paths spelled `repos/<owner>/<name>/...` and refuses `-X`, `--method`, `--input`, `gh issue`, `gh pr` and `gh repo set-default` (the denials of PLAN-DESIGN's `test_gh.py`, section 14). The skill never runs `git` add, commit or push, and opens no pull request. The receipt copy beside the published handoff is published by a person, never by the skill.

**Untrusted text.** Issue titles and task names are written by other people. The worker that reads titles has no shell and no token (`iterplan-worker`, `Read, Grep, Glob, Edit`, guard-confined, PLAN-DESIGN section 8); its prompt wraps titles in a delimited data block; the skill's own session reads only the scripts' one-line outputs, counts and paths, and relays the preview's path to the owner rather than reading its body.

## 11. Config and environment

**Its own team file, not a field group in the planning file.** The planning team file has closed keys (any other key is `E-ITER-CONFIG-INVALID`, PLAN-DESIGN section 6), and the planning skill never reads ClickUp facts. So ClickUp settings live in a second file owned by this skill: `~/.config/superclaude/iteration-clickup.json`, or `--config <path>`, or (as PLAN-DESIGN DV8) a pointer file `{"schema": "iteration-clickup-pointer/1", "config_path": "<absolute or ~/ path>"}` followed one level, so the team can keep the file in a repository it controls. People are keyed by the planning person id, so the two files join on one key and never on a login or a name. `lib/config.py` is pure, refuses unknown keys, wrong types, files over 64 KB and token-shaped values with the key path (`E-CLK-CONFIG-INVALID`), and S0 copies the file to `config.lock.json`, which the preview hash covers.

| Field | Type and rule | Iteration 4 value (source) |
|---|---|---|
| `schema` | exactly `iteration-clickup/1` | |
| `team_slug` | `^[a-z][a-z0-9-]{0,31}$`; first part of the iteration key | `ironclaude` (invented) |
| `item_prefix` | string; feature item name is `<item_prefix> iteration <n>: <feature name>`, task item name `<person name>: iteration <n>, <feature name> (<k> issue[s])` | `IronClaude` (`/tmp/it4-clickup-build.py` lines 145 and 151) |
| `workspace_id` | string of digits | `14226392` (preview `.json`, `target`) |
| `folder_id` | string of digits; the list must sit in it, checked live | `90174360968` (same) |
| `list_id` | string of digits; the default target list, `--list` overrides it for one run | `901715162567`, "Sprint 4 (7/13 - 7/31)" (same; the Iteration 3 receipt used the same list) |
| `department` | `{field_id, option_id, name}`; sent as `custom_fields: [{"id": field_id, "value": option_id}]` (`/tmp/it4-clickup-push.py` line 19) | `43bdc469-92f0-47b0-b4e0-b6f436734609`, `38f311fa-5331-415d-9839-e8028198f19b`, `AI` |
| `priority` | integer 1 to 4 | `2`, high (push script line 17) |
| `status_open` | string, the status a new item gets | `to do` (push script line 17) |
| `status_closed` | string, the status a closed item gets; checked live against the list's statuses at S0 | not in any file read (UNVERIFIED) |
| `tags` | `{common: [..], feature: "..", task: ".."}`; never created by the skill | `ai`, `internal`; `story`; `subtask` (build script lines 133 and 134) |
| `due_hour_utc` | integer 0 to 23 | `10`: Iteration 4 ends Sunday 20 December and `1797760800000` ms is 2026-12-20 10:00 UTC (push script line 8, checked with `date -u -d @1797760800`) |
| `approver` | a planning person id; must be the planning config's approver | invented |
| `people` | object: planning person id to `{clickup_user_id, aliases}`; every person with a task needs one | Ryan Wiancko 10716339, Clay Merritt 89277286, William Surmak 95355439 (build script lines 8 to 12); aliases such as `swill-ib` |
| `state_root` | path, default `~/.local/state/superclaude/iteration-clickup` | |
| `max_pages` | positive integer, default 20 (the claim script's default) | |
| `writes` | `{create, update, reassign, close, comment, move}`, each boolean; `move` defaults to `false`, the rest to `true`; a kind switched off is never planned | |

**The due date rule.** One due date for every item: the iteration's last day, read from the planning run's `facts.json` (the key that holds the iteration's dates is UNVERIFIED until the planning skill is built), at `due_hour_utc` UTC, sent in milliseconds. When the planning run does not record the end date, S0 stops with `E-CLK-NO-DUE-DATE` unless `--due YYYY-MM-DD` is given; the preview shows the date in words.

**Environment.** `CLICKUP_API_TOKEN`: required for every live step; never printed. `CLICKUP_WORKSPACE_ID`: optional; when set (it is the claim script's variable) it must equal `workspace_id`. No other variable is read.

**Per run.** `--list`, `--due`, `--previous`, `--previous-handoff` and `--default-repo` (import only). Each is recorded in `facts.json` and covered by the preview hash.

**Looked up live, recorded per run in `facts.json`, never trusted from an earlier run:** the token's user id (`GET /user`, the call `clickup_claim.py` makes, line 176); the target list's name and folder and its statuses (`GET /list/{id}`, UNVERIFIED response shape); whether the Department field is on the list (UNVERIFIED call); the tasks of every scanned list. **Stored:** the ids of the team file and the mapping files. The skill text names no person, login, workspace, list, field id or iteration title; the team file holds them (the no-literal rule of PLAN-DESIGN section 6, enforced by a `check_no_literals` test).

## 12. Increments

Each increment is its own `/sc:workflow` plan, `/sc:implement` run and pull request through `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`, as PLAN-DESIGN section 15 orders its own. The order puts every read and every decision before the first write, and the create path before the close path, because a create touches only new items while a close changes items people have already logged time on.

| Increment | Builds | Accepted when | Writes to ClickUp |
|---|---|---|---|
| C-1 Read-only preview and rollover report | command, router, refs; verbs `intake`, `read`, `derive`, `texts`, `preview`, `status`, `finish`, `import`; every library module, with the transport's method allow-list set to `GET` only; both input adapters; the rollover rules; the text checks; the nested-mode contract; templates, data files; the tests of section 13 that need no write | (1) an offline replay of a planning-run fixture shaped like PLAN-DESIGN section 7.3 (5 features, 12 tasks, 129 stories) gives 17 preview items whose list id, due date, priority, tags, Department ids and assignee ids equal `ironclaude-iteration-4-20261210-preview.json`, and whose issue set per task equals the Iteration 4 receipt's; (2) importing the Iteration 3 receipt with `--default-repo IronbellyOrg/IronClaude` and running the rollover against that fixture gives the rows of section 5's worked example; (3) the fake transport records no POST or PUT in any test; (4) one opt-in live run against the real list reads and writes only the run folder, and records the real shapes of every UNVERIFIED read of `data/api-surface.json` as scrubbed fixtures | none |
| C-2 Push with journal, reconcile and resume | the push approval line, `apply --push`, the write side of `lib/journal.py`, the reconcile and the `adopt` ruling, the receipt, `POST` added to the allow-list | every crash point of section 4's resume table is a passing test; a fixture of the throwaway script's failure (a receipt present after a half-done push) resumes and creates only the missing items; a 429, a 401 and a timeout after send each behave as section 8 says; one live smoke test on a throwaway list the owner names creates one feature item and one task item, is killed between the create and its record, and the resume adopts the item without a second create | creates only, after the push line |
| C-3 Rollover and hand-made changes | the rollover and hand-made lines, `apply --rollover`, `apply --handmade`, the `handled` ruling, close, comment and drift handling, `PUT` added to the allow-list | one test per outcome rule and per item action; closing a done story's old item sends exactly one status `PUT` and one comment `POST`; a hand-made task is never written without its `h-<nn>` in the line; a live smoke test on throwaway items closes one and comments on another, and their logged time is unchanged when read back | closes and comments, after their lines |
| C-4 Nested call and same-iteration updates | the planning design's wave 13 paragraph built into the planning skill (needs planning increment I-1 shipped), the `lib/worker.py` move, the sixth prompt kind; the re-run of section 4 (update rows, reassign inside one iteration, hand-edit detection) | a planning replay reaches wave 13 with `clickup_skill` at its default, at `none`, naming an absent skill, and naming a skill that fails: in all four the planning result block is the same and only the one printed line differs; a same-iteration re-run after a plan change plans exactly the delta, and a hand-edited description is never overwritten | updates and same-iteration reassignments, after their lines |

Named and not built (each needs a person's yes first): the `move` write kind (re-parenting an old item; API support UNVERIFIED); a hidden marker in each description to make the reconcile exact (whether ClickUp keeps an HTML comment in a markdown description is UNVERIFIED); the dashboard approval channel (arrives with the worker contract's release, no skill change); a model that proposes `handled` outcomes for an approver to confirm.

Until C-4 ships, the planning skill does not call this skill and a person runs `/sc:iteration-clickup --plan-run <dir>` after a planning run; C-1 to C-3 are usable on their own.

## 13. Tests

Static tests with paired negatives (break one thing in a copy; the check must fail) and verb tests against a fake ClickUp transport and a fake `gh`, with scrubbed recorded fixtures (PLAN-DESIGN D21, section 14). Files named by bare name live in `tests/skills/iteration_clickup/`.

| Test file | Cases (each beside a passing case) |
|---|---|
| `tests/commands/test_iteration_clickup_command.py` | section order, at most 100 lines, Activation names both copies of the skill, usage stops, Boundaries equal the skill's Will Do and Will Not Do word for word |
| `tests/skills/test_iteration_clickup_protocol.py` | router at most 127 lines, refs at most 60, `refs/files.md` equals the folder both ways, the 27 codes in three places both ways, stub-first class A templates, no literal names, no `orca` command, no `src/superclaude` path in the skill text |
| `tests/skills/test_iteration_clickup_return_contract.py` | the result block's keys; fixtures `awaiting_approval.md`, `complete.md`, `partial.md`, `stopped.md`, `skipped.md` |
| `test_clickup_api.py` | 401 and 403 give `auth`; one 429 then success makes two calls; two 429s give `rate_limited`; a POST timeout gives `unknown` and is not resent; a `DELETE` raises before any socket; a write outside the allow-list raises; no traceback reaches output |
| `test_request_parity.py` | `lib/clickup_api.py` and `sc-issue-protocol/scripts/clickup_claim.py` `request` give the same reason for 401, 403, 429 twice, 404, a network error and a bad body |
| `test_token_never_leaks.py` | every verb on every outcome (success, each error, an exception injected) runs with a sentinel token: the sentinel is in no stdout, stderr, run-folder file, journal line, contract or prompt; a team file holding a `pk_` value is refused without echoing it |
| `test_no_delete_no_time.py` | a scan of the skill folder finds no `DELETE` method and no time-entry path; closing an old item whose story is done sends exactly one status `PUT` and one comment `POST` |
| `test_mapping_journal.py` | the `intent` line is on disk before the transport is called; `mapping.json` rebuilt from the journal is byte-equal to the incremental one; an unknown schema word is refused |
| `test_reconcile_resume.py` | each crash point of section 4's table; **the duplicate witness**: a run killed after ClickUp created an item and before `created` was written, then resumed, must make zero further creates for it (a design without the reconcile creates a second item and fails); two live matches stop with `E-CLK-AMBIGUOUS` and no create; a listing stopped by the page cap creates nothing; **the throwaway witness**: a half-done push with a receipt present resumes instead of refusing |
| `test_import_receipt.py` | the Iteration 4 receipt imports with every item matched to a desired key; one renamed item gives `E-CLK-IMPORT-UNMATCHED`; the Iteration 3 receipt's bare 552 becomes `IronbellyOrg/IronClaude#552` with `--default-repo` and never `IronbellyOrg/Coder#552`; without `--default-repo` it is `unreadable` |
| `test_inputs_contract.py` | the planning-run adapter against a recorded planning fixture (a missing key gives `E-CLK-PLAN-SHAPE`); the previous-handoff adapter lists story files absent from `stories.json` |
| `test_rollover_rules.py` | one case per rule 1 to 10 of section 5 and per item action; a story in the new plan that GitHub shows closed is `conflict` and leaves its old item; an old item already closed by hand gets `already-correct` and no status write; a parent with an open hand-made subtask is `leave` |
| `test_handmade.py` | detection by parent, by link and by assignee; a hand-made task is never in `changes.json`; a hand-made action runs only when its `h-<nn>` is in the line; reassign, rename and edit are never offered |
| `test_approvals.py` | each line exact; a line for another run or code is refused; a relay without the quoted line or the coordinator's name is refused; a bare "approved" is refused; a changed `preview.json` or `changes.json` makes `apply` refuse with `E-CLK-APPROVAL-STALE`; a resume under an unchanged file needs no new line |
| `test_texts.py` | each check of section 3 (sentence count and length, each jargon word and code shape, a URL or bare `#<number>` in a sentence, a missing or doubled issue link, counts, another person's name), and a stub whose text outside its fill markers changed |
| `test_drift.py` | a status, assignee, name or description changed by hand since the preview is `drift` and not written; a mapped item read as not found is `gone` and is not recreated without a new push line |
| `test_preview_iteration4.py` | the C-1 acceptance replay: 5 feature items and 12 task items with the Iteration 4 field values and issue sets |
| `test_live_smoke.py` | opt-in only: the read probe of C-1 and the throwaway-list smoke tests of C-2 and C-3 |

Repository tests to edit, as PLAN-DESIGN section 14 lists for its own skill: `tests/skills/test_worker_contract.py` (`NEVER_AS_WORKER`), `tests/core/test_how_we_work_routing_table.py` and `tests/recommend/test_routing_refresh.py` (one routing row), and the planning skill's protocol test (the one Skill call, at C-4). No new agent file, so no new agent pin.

## 14. Risks and open questions

**Risks, highest first.**

| # | Risk | Effect | Recommendation |
|---|---|---|---|
| 1 | Most ClickUp calls beyond create and assignee `add` are UNVERIFIED in this repository: listing with closed tasks, list statuses, status `PUT`, assignees `rem`, comment create and read, the not-found answer, `date_created` | a write kind built on a wrong guess fails live, or the reconcile misreads a field | C-1's live read probe records every read's real shape as a fixture before C-2 and C-3 build writes; `data/api-surface.json` marks each call verified or not, and a write kind whose call is not verified stays off |
| 2 | The reconcile adopts a task a person made by hand with the exact intended name, parent and first story link | one item is mapped to the wrong task | the creation-time window, the ambiguity stop and the exact-name rule make this unlikely; the hidden description marker (named, not built) would make it exact |
| 3 | The mapping file is lost with the home folder | the next run cannot tell its own items from hand-made ones | a person publishes `receipt.json` beside the published handoff (for example `.dev/iterations/iteration-<n>/clickup-receipt.json`) in the handoff pull request, `--import-receipt` rebuilds the mapping from it, and `state_root` points at a durable disk (Q3) |
| 4 | This skill depends on the planning skill's worker library and agent | a planning change can break the text step | accepted: both ship in one install and the nested call needs both anyway; `E-CLK-NEEDS-PLAN-SKILL` names a missing piece; if a third skill needs the library, it moves to a package then (PLAN-DESIGN line 136 sets the same rule) |
| 5 | The call needs three changes in the planning design (section 9) | without them the planning skill cannot call this skill | add the paragraph in a planning revision before planning increment I-1 is built; until C-4, a person runs the command after the planning run |
| 6 | One target list holds several iterations and other work (`901715162567` held Iterations 3 and 4) | the hand-made list is noisy | the relevance rule of section 6 lists related tasks only; a team may give each iteration its own list with `--list` |
| 7 | Closing a parent whose subtasks are open may behave differently in ClickUp (UNVERIFIED) | a parent close could touch subtasks | the rule closes a parent only after every live subtask reads closed |
| 8 | The ClickUp rate limit is not in any file read | a 429 mid-push | one wait and retry, then a stop that resumes; a run is about 17 creates, 17 read-backs and a few dozen reads, so no pacing is built |

**Open questions for the owner**, one at a time, each with what each answer does:

- **Q1. May the planning design take the three changes of section 9** (`Skill` for one call, `lib/worker.py`, a sixth prompt kind)? Yes: a planning revision adds the paragraph and C-4 can be built. No: the planning skill does not call this skill, `clickup_skill` stays unused, and a person runs `/sc:iteration-clickup --plan-run <dir>` after each planning run.
- **Q2. Across iterations, close the old item and link the new one (this design), or move and reassign the old item into the new iteration?** Close and link: each iteration's time stays on its own items. Move and reassign: fewer items, but time logged in the old iteration counts under the new feature, and the `move` kind must first be verified live.
- **Q3. Should the receipt be published beside the handoff?** Yes: a lost home folder costs nothing; the receipt holds ClickUp ids and links only. No: the mapping lives only under `state_root`.
- **Q4. Does an issue closed with no state reason count as done?** Yes: rule 8 as written. No: a new outcome word `closed-no-reason` is added, and its old item is left (`leave`) for a person to settle.
- **Q5. Which status word closes an item in the target list?** The answer fills `status_closed`; S0 checks it live.

## What I could not verify

Every item below is marked UNVERIFIED where it is used.

- **ClickUp API, beyond what the scripts and receipts show.** Verified by the existing scripts and the receipts: `GET /user`; `GET /team/{team_id}/task` with `page`, `subtasks`, `include_markdown_description` and `list_ids[]`, closed tasks left out by default; `POST /list/{list_id}/task` with `name`, `markdown_description`, `status`, `priority`, `tags`, `due_date`, `assignees`, `custom_fields` and `parent`, returning `id`, `url` and `name`; `PUT /task/{task_id}` with `assignees.add`; the raw token in the `Authorization` header; 401, 403 and 429 handling. Not verified: the query word that includes closed tasks in a listing, `GET /task/{id}`, `GET /list/{id}` and its statuses, a status change by `PUT`, `assignees.rem`, re-parenting by `PUT`, comment create and read endpoints, the answer for a deleted task, the `date_created` field, closing a parent with open subtasks, whether an HTML comment survives in a markdown description, how fast a new task appears in a listing, and the rate limit.
- **GitHub.** Whether the `duplicate` state reason is returned for these repositories; how `gh api` reports a transferred issue.
- **The planning run's files.** The planning skill is not built, so the exact keys of `plan/map.json` and `facts.json` (in particular where the iteration's end date is held) are taken from PLAN-DESIGN's descriptions, not from a file; the adapter's contract test settles them at build.
- **PLAN-DESIGN's "Wave 13 and the ClickUp skill" subsection** is cited at line 225 but is not in the file; the `clickup_skill` field is treated as decided.
- **Live state.** The outcomes of IronbellyOrg/IronClaude issues 446, 699, 702, 333, 540 and 555 (absent from the Iteration 4 plan), and whether issue 825 is closed now; the ids, place and assignees of the "[Placeholder] William Surmak ..." subtasks; the closed status word of list `901715162567`; which list the other receipts in the same folder used.
- **The `iterplan-worker` agent body** does not exist yet, so whether a sixth prompt kind can be added without changing its pinned body depends on how it is written (section 9).