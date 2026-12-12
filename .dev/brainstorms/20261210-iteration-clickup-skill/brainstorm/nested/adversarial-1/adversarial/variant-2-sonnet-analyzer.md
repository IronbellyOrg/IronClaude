# Design specification: iteration ClickUp skill (variant 2, analyzer lens)

Type: spec. Status: complete. Lens: root-cause analysis and evidence-based reasoning. Design only: no skill file written, no ClickUp call, no GitHub write (read-only `gh api` reads of 14 issues for the worked example in section 5).

## 1. Purpose, name, place and invocation

**Root causes this design removes (read from the throwaway scripts and the two receipts).** Each design rule below answers one of these.

| # | Defect seen | Evidence (file read) | Rule that removes it |
|---|---|---|---|
| RC1 | A half-finished push cannot be resumed: the script refuses to run if the receipt exists, and writes the receipt in a `finally` block, so a crash leaves a receipt that looks final | `/tmp/it4-clickup-push.py` lines 10, 27 to 37 | An append-only journal with a write-ahead row before every call; the mapping and receipt are rebuilt from it (section 4) |
| RC2 | A lost response after a successful create gives a duplicate on re-run, and nothing can detect it | same script, `create()` has no timeout, no 429 handling, no lookup | Every create outcome other than a 2xx with an id is "unknown" and is resolved by a live lookup before any second create (section 4) |
| RC3 | Facts typed into code: user ids `10716339`, `89277286`, `95355439`, the list, field and option ids, the due time, the theme-to-feature regex | `/tmp/it4-clickup-build.py` lines 8 to 12, 99 to 104, 158 to 164; push script lines 8, 17 | One team config file, no literal in the skill or its scripts, a test that scans for them (sections 11, 13) |
| RC4 | The Iteration 3 receipt keeps bare issue numbers, no repository, no per-issue status | `ironclaude-iteration-3-20261128-push-receipt.json` (issues `[733, 446, ...]`) | Mapping keys are `Owner/Repo#N`; a legacy adapter records its repository assumption as UNVERIFIED (section 5) |
| RC5 | People are named three ways for one person ("Leandro Machado" in ClickUp, `Leandro` in the Iteration 3 handoff, a login in GitHub); the planning design names inconsistent person names as its commonest defect | planning `design-spec.md` section 1, last paragraph; receipt names against `stories.json` `owner` values `Ryan`, `Clay`, `Leandro`, `swill-ib` | Identity is compared by ClickUp user id, never by name (section 5) |
| RC6 | One ClickUp list holds both iterations (both receipts say list `901715162567`), and its name "Sprint 4 (7/13 - 7/31)" does not match the 20 December due date | both receipts; Iteration 4 preview JSON `target.list_name` | Lists are bound by id, the preview prints id, name and due date side by side, and "hand-made" is decided against every known mapping, not by iteration (sections 6, 8) |
| RC7 | Text was typed by hand per item, so wording drifts and nothing checks it | build script lines 19 to 93 | The model writes two short fields per item into a stub; scripts write everything else and check the model's fields (section 3) |

**Name and place.** Keep the proposed name. Command `/sc:iteration-clickup`, protocol skill `sc-iteration-clickup-protocol` (frontmatter `name: sc:iteration-clickup-protocol`). Reason to keep it: the planning design's config field `clickup_skill` already has the default `iteration-clickup` (`design-spec.md` line 225), the command is exactly `/sc:<value>`, and the pair follows `sc-iteration-plan-protocol`. A better name would only add a second spelling to the planning config.

```
src/superclaude/commands/iteration-clickup.md          thin command, at most 100 lines
src/superclaude/skills/sc-iteration-clickup-protocol/
  SKILL.md                 router, at most 127 lines
  refs/                    intake.md read.md rollover.md texts.md preview.md approve.md apply.md
                           verify.md errors.md files.md return-contract.md     (each at most 60 lines)
  scripts/iterclickup.py   the one driver, a verb per step (section 3)
  scripts/lib/             config.py clickup_api.py plan_input.py gh_read.py journal.py
                           rollover.py texts.py approvals.py render.py state.py
  templates/               stub-first files (texts stub, preview, rollover report, receipt, result)
  data/                    vocabulary.json error-codes.json rollover-rules.json jargon.json allowed-caps.json api-facts.json
tests/commands/test_iteration_clickup_command.py
tests/skills/test_iteration_clickup_protocol.py
tests/skills/iteration_clickup/   one file per area (section 13)
```

The layout copies the planning skill's (planning `design-spec.md` section 4) and the kept ClickUp precedent `src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py` (standard library only, run as `uv run --no-project python "<skill base>/scripts/..."`). No agent definition is added (section 3, "Who writes the texts"). `allowed-tools: Read, Write, Edit, Bash` (no `Task`, no `Skill`, no MCP tool): the skill starts no agent and calls no other skill.

**The shared skill parameter.** It is the planning skill's existing config field `clickup_skill` (string, default `iteration-clickup`, `none` or `^[a-z][a-z0-9-]{0,63}$`; planning `design-spec.md` line 225). The planning driver reads it from `config.lock.json` and prints the call line; the planning steps never hold the name (section 9). This skill has no parameter of its own for "who calls me": it only needs `--plan-run`.

**Command flags** (any other flag, or a flag in a wrong combination, prints usage and stops, no write):

| Flag | Meaning |
|---|---|
| `--plan-run <dir>` | the planning run folder (its `record.md` must say complete); supplies iteration, features, tasks, stories, people, due date |
| `--stories <stories.json>` | legacy input instead of `--plan-run`: the published `stories.json` shape of Iteration 4 (`.dev/iterations/iteration-4/stories.json`, 129 entries with `repo`, `num`, `url`, `title`, `owner`, `feature`) |
| `--iteration "<title>"`, `--due <YYYY-MM-DD>` | needed only without `--plan-run` |
| `--prior-mapping <path>` or `--prior-receipt <path>` (repeatable) or `--prior none` | what ClickUp already holds for the previous iteration; `--prior none` is recorded and skips the rollover review |
| `--adopt-receipt <path>` | the current iteration's items were already pushed by hand: read each live and record it as ours without creating it (section 5, last paragraph) |
| `--config <path>` | team file; default `~/.config/superclaude/iteration-clickup.json` (may be a pointer file, as planning DV8) |
| `--list-id <id>` | override the config's list for this run; recorded and shown in the preview |
| `--nested` | called from the planning skill: run waves 0 to 6 (everything read only), write the contract, return, never wait |
| `--report-dir <dir>` | where `return-contract.yaml` goes (the planning skill passes `<plan run>/nested/<value>-<n>/`, the contract path of WORKER-CONTRACT WC-4 and its nested rule) |
| `--resume <run id>`, `--take-over`, `--status <run id>` | as planning section 3 (resume recomputes hashes; status is read only) |
| `--sync` | status sync of the current iteration (close items whose issues are all closed): increment I-4, section 12 |

**Who may run it.** A person, or a coordinator carrying the person's quoted words (WORKER-CONTRACT WC-3 "A person's confirmation", clause (c), `src/superclaude/core/WORKER-CONTRACT.md` lines 60 to 64). Never a worker: it is added to the never-as-worker list (WORKER-CONTRACT line 24), has no `--unattended` mode and no `## Unattended mode` section, and a worker start stops with `E-ICU-NOT-A-PERSON-SESSION`. The planning skill calling it with `--nested` is not a worker run: it is the person's own session, and the nested call writes nothing outward.

**What it never does.** Delete any ClickUp task or time entry (the request helper accepts only GET, POST and PUT, section 10); change a task people made by hand without a named approval (section 6); create, close or reassign anything before the owner's exact approval line (section 7); print, store or pass the token (section 10); write to GitHub or git; push, commit or open a pull request; start a worker; call Orca; change the planning skill's files.

## 2. Inputs, run folder and every file written

**Inputs.** (1) The planning run: `plan/map.json` (features, tasks, stories, the theme-to-feature record: planning `design-spec.md` sections 7.2 and 8, MAP-25 and MAP-26), `config.lock.json` (people, `clickup_skill`), `record.md` (must say `Status: complete`). Whether `map.json` carries an iteration end date and a `schema` key is UNVERIFIED (section 9 asks for both). (2) The previous iteration: its published `clickup/mapping.json` when it exists, else its push receipt read by a legacy adapter (`ironclaude-iteration-3-20261128-push-receipt.json` in `/home/coder/workspaces/IronFlow/.dev/onboarding-doc-20260831/clickup/`) plus, for stories whose owner and feature are needed, its published `.dev/iterations/iteration-N/stories.json`. (3) Live ClickUp (read only until approval). (4) Live GitHub issue state (read only). (5) The team file (section 11). (6) `CLICKUP_API_TOKEN` from the environment.

**Run folder.** `<run_root>/<iteration slug>-<yyyymmdd-hhmm>/`, `run_root` default `~/.local/state/superclaude/iteration-clickup/runs` (outside every checkout: the live snapshot holds names and statuses of tasks other people made). One exclusive lock `run.lock`; the skill deletes nothing in the folder. Run id `icu-<slug>-<yyyymmdd-hhmm>`.

**Stub-first rule for model work.** The only model-written file kind is `texts/<feature local id>.md`. The driver writes it first as a stub (first line `Status: incomplete`, fixed lines, `{{RF_PLACEHOLDER:name}}` for each model field); the session fills it in place with `Edit`; `check-texts` verifies every byte outside the markers is unchanged and the file no longer says `incomplete`. Any later worker agent follows the same rule (writes a file, never a text-only return); the next step reads the file only. A missing or still-stub file means the step failed whatever a reply says.

| File (under the run folder) | Written by | Format | Read by |
|---|---|---|---|
| `state.json`, `run.lock`, `record.md` | script (`intake`, every verb) | JSON, JSON, Markdown | `--resume`, `--status`, the person |
| `config.lock.json` | script (`intake`) | JSON copy of the team file, never the token | every verb; hashed into the preview code |
| `inputs/plan-view.json` | script (`plan-view`) | JSON, schema `iteration-clickup-plan-view/1`: iteration, due date, features, tasks, stories keyed `Owner/Repo#N` | `texts`, `preview`, `rollover` |
| `inputs/prior-view.json` | script (`read-prior`) | JSON: the previous iteration's items and, per item, its stories | `rollover` |
| `live/clickup-<stamp>.json` | script (`read-clickup`) | JSON: per live task id, parent, name, status, assignee ids, due date, department value, `fingerprint`; never full descriptions of tasks that are not ours | `rollover`, `handmade`, `apply`, `verify` |
| `live/github-<stamp>.json` | script (`read-github`) | JSON: per story key `state`, `state_reason`, repository, assignee logins | `rollover` |
| `rollover/rollover.json`, `rollover/rollover-report.md` | script (`rollover`) | JSON; plain-English Markdown for the owner | `preview`, `approve` |
| `handmade/handmade.json`, `handmade/handmade.md` | script (`handmade`) | JSON; Markdown list of tasks not in any mapping | `preview`, `approve` |
| `texts/<feature local id>.md` | model fills the stub the script wrote | Markdown stub with two fields per item | `check-texts`, `preview` |
| `preview.md` | script (`preview`) | plain English for the owner: parts 1 to 4 of section 7 | the owner |
| `preview.json` | script (`preview`) | machine form: exact request body, `request_hash` and change code per item | `approve`, `apply` |
| `approvals.tsv` | script (`approve`), append only | one row per line the owner gave: time, channel, who, relayed by, exact line, kind, scope hash, status | `apply`, `status` |
| `journal.jsonl` | script (`apply`), append only, one fsync per row | the write-ahead record of every call (section 4) | `mapping.json`, `receipt.*`, resume |
| `mapping.json` | script (`apply`, `verify`), rebuilt from the journal, never edited by hand | GitHub issue to ClickUp item (section 4) | next iteration, `verify`, `handmade` |
| `receipt.json`, `receipt.md` | script (`verify`), rewritten after each apply step | counts, ids, urls, what failed; plain English for the owner | the owner, the planning skill |
| `publish/clickup/mapping.json`, `publish/clickup/receipt.md` | script (`verify`) | copies for a person to publish beside the handoff files with the planning skill's `/sc:pr-submit --monitor 3` step; this skill never commits | next iteration's `read-prior` |
| `<report dir>/return-contract.yaml` | script (every end, also a stop) | section 9 | the planning skill, a coordinator |

The ClickUp and GitHub live snapshots are the only copies of other people's data; they hold names, ids, statuses and hashes, not issue bodies and not task descriptions of hand-made tasks.

## 3. Steps in order

**Scripts.** One driver, `scripts/iterclickup.py`, run as `uv run --no-project python "<skill base>/scripts/iterclickup.py" <verb> --run <run dir>` (installed copy first, project copy second). Libraries under `scripts/lib/`, standard library only (a test scans imports, as `tests/skills/test_clickup_claim.py::test_script_imports_only_standard_library` does).

**The one shared ClickUp helper is `lib/clickup_api.py`.** It reuses the request function pattern of `clickup_claim.py` lines 104 to 133 and does not import it (another skill's folder is not installed with this one, and package code is not installed with a skill): `request(method, url, token, body)`, 30 second timeout, `Authorization` header only, HTTP 401 or 403 gives `auth`, HTTP 429 waits `Retry-After` once and retries once then gives `rate_limited`, other HTTP errors `http_<code>`, network errors `network`, bad JSON `bad_response`, no traceback ever printed. It adds three things the claim script does not have: a method whitelist (`GET`, `POST`, `PUT`; any other method raises before a request is made, which is how "never delete" is enforced in code), a pacing delay between writes (`min_interval_seconds`, default 1.0), and a paged reader that ends only on an empty page and otherwise fails closed at the page cap (`clickup_claim.py` lines 203 to 206). A drift test compares the shared constants (base URL, 30 seconds, error words) with `clickup_claim.py` so the two cannot diverge unseen.

| # | Step (verb) | Script or model | Reads | Writes | Check before the next step | What stops the run |
|---|---|---|---|---|---|---|
| 0 | Intake (`intake`) | script | flags, team file, environment, `GET /user` | run folder, lock, `config.lock.json`, `state.json` | config valid; token present (`CLICKUP_API_TOKEN`, value never read into a file); token owner id equals the configured `writer` person's ClickUp id; env `CLICKUP_WORKSPACE_ID`, if set, equals the file's | `E-ICU-NO-TOKEN`, `E-ICU-AUTH`, `E-ICU-WRITER`, `E-ICU-CONFIG-*` |
| 1 | Plan view (`plan-view`) | script | `plan/map.json` or legacy `stories.json` | `inputs/plan-view.json` | every story in exactly one task; every task in one feature; task ids unique; feature and task counts add to the story total; every person has a ClickUp user id; due date known; people ids equal `config.lock.json` of the plan run | `E-ICU-PLAN-INPUT`, `E-ICU-PLAN-NOT-COMPLETE`, `E-ICU-NO-USER-ID`, `E-ICU-PEOPLE-MISMATCH` |
| 2 | Live ClickUp (`read-clickup`) | script (reads only) | `GET /team/{workspace}/task` with `list_ids[]`, `subtasks=true`, `include_markdown_description=true`, `page` from 0 (all four shown in `clickup_claim.py` lines 185 to 190); closed tasks must be requested too, and the parameter that does that is UNVERIFIED (section 12, I-0) | `live/clickup-<stamp>.json` | the read ended on an empty page; closed tasks present in the probe fixture's count | `E-ICU-PAGE-CAP`, `E-ICU-AUTH`, `E-ICU-RATE-LIMITED`, `E-ICU-LIST` |
| 3 | Previous iteration (`read-prior`, `read-github`) | script (reads only) | prior mapping or receipts; GitHub issue state per tracked story (`gh api repos/<owner>/<repo>/issues/<N>`, fields `state`, `state_reason`, `assignees[].login`, `html_url`) | `inputs/prior-view.json`, `live/github-<stamp>.json` | every tracked story read or marked `unknown`; no story key without `/` and `#` | `E-ICU-GH-READ` (three failed reads of one issue is `unknown` for that issue, not a stop) |
| 4 | Rollover table (`rollover`) | script, rules in `data/rollover-rules.json` | steps 1 to 3 | `rollover/rollover.json`, `rollover/rollover-report.md` | every prior story has exactly one outcome from the closed list (section 5); counts equal prior item totals | none (an `unclear` outcome waits for the owner in step 7) |
| 5 | Hand-made list (`handmade`) | script | live snapshot, every known mapping and receipt | `handmade/*` | every live task is `ours`, `prior` or `hand-made`; none is in two classes | none |
| 6 | Texts (`prepare-texts`, then session, then `check-texts`) | script writes stubs; **model** fills two fields per item; script checks | `inputs/plan-view.json`, the planning feature files for each feature's `meaning` and theme names | `texts/<feature>.md` | outside-marker bytes unchanged; the field rules below | `E-ICU-TEXT-CHECK` (fix the text and rerun the check; two failed fills of one file stop the step) |
| 7 | Preview (`preview`) | script | everything above | `preview.md`, `preview.json`, change codes | preview built from current hashes; each code is the hash of its part | none; in `--nested` the run ends here (section 9) |
| 8 | Approval (`approve`) | person's lines, script records | `preview.md` | `approvals.tsv` | exact line, for the current code (section 7) | wait: ends the message with `DECISION NEEDED:` |
| 9 | Create (`apply create`) | script | `preview.json`, `approvals.tsv`, a fresh live read | `journal.jsonl`, `mapping.json`, `receipt.*` | every item `verified` (read back) | `E-ICU-NOT-APPROVED`, `E-ICU-APPROVAL-STALE`, `E-ICU-NAME-COLLISION`, `E-ICU-WRITE-FAILED` |
| 10 | Rollover and hand-made changes (`apply rollover`, `apply handmade`) | script | same, plus step 9's mapping (comments link the new items) | same | each change `verified` or `already-correct` or `drift` (listed) | `E-ICU-LIVE-DRIFT` (not a stop for the other items) |
| 11 | Verify and return (`verify`) | script | a fresh full live read | `receipt.*`, `publish/clickup/*`, `return-contract.yaml` | no live name appears twice; every mapped id exists; every closed item has its comment | `E-ICU-DUPLICATE-FOUND` (reported, nothing deleted) |

**Who writes the texts.** The session, not a worker agent. Reason (evidence): Iteration 4 needs 5 feature texts and 12 task texts (`/tmp/it4-clickup-build.py` lines 19 to 93), two short fields each, derived from files the planning skill already built and reviewed (feature `meaning`, theme names, story titles); the owner reads every word in `preview.md` before anything is created; and a new agent would add a second guard, a registration list and a pin test (planning `design-spec.md` sections 8 and 14 show their size) for 17 short texts. The risk that a hostile issue title steers the text is bounded by the field checks and by the owner's reading. If a later volume needs workers, they must follow the planning design's stub, guard and hash pattern; that is open question Q5.

**Fields the model fills and the checks on them** (`lib/texts.py`, `data/jargon.json`):

| Item | Model field | Rule checked by script |
|---|---|---|
| feature | `what_why` | 2 or 3 sentences; 80 to 600 characters; ends with a full stop |
| task | `what_why` | same; may not repeat the feature's text (word overlap above 60 percent fails) |
| task | `acceptance_extra` | 1 or 2 lines, each 20 to 140 characters, no full stop at the end (as in the Iteration 4 preview), so the total with the fixed first line is 2 or 3 |
| all | any field | none of: an em or en dash; a backtick; a path (`/` or `\`); a URL; `#<digits>`; a token from `data/jargon.json` (internal codes such as `D22`, `DV9`, `Q21`, `MAP-25`, `HND-17`, `WC-3`, `E-ITER-*`, `G12`; words `stub`, `wave`, `ruling`, `frontmatter`, `hash`, `fence`, `worktree`); an all-capitals word of 4 or more letters not on `data/allowed-caps` (for example `AI`, `API`) |

Everything else is composed by script from fixed templates, so it cannot drift: the title line from the config's name templates (`IronClaude iteration 4: Coordinators and watchers`, `Ryan: iteration 4, Coordinators and watchers (16 issues)`; both from the Iteration 4 receipt), the line "All instructions, results and discussion are on the GitHub issues linked below.", the issue list (`<repo short name> #<number>: <cleaned title> - <url>`, cleaned by the rule of the build script lines 106 to 108: strip a leading `[FEATURE]`, `[BUG]`, `[CHORE]`, `[Feature]`, `[Bug]`, `[Other]`, `[decision]`, cut at 110 characters at a word), the first acceptance line ("Each linked issue is finished and closed, or has a short comment saying what is left and why"), and the last time line. Script counts then compare: the list length equals the task's story count, the title's count equals the list length, and the sum over tasks equals the feature's count.

**Differences between the hand-made Iteration 4 push and the planning design, settled here.** (1) The planning design 11.3 says a parent's last line says time is logged on the person tasks; the pushed parents have no such line. This design follows 11.3 and adds "Time for this work is logged on the person tasks below" to the parent. (2) 11.3 says the parent's list names its tasks with person and issue count; the pushed parents carry the count sentence "40 GitHub issues in this feature (Ryan 16, Clay 18, William 6)". This design keeps the pushed sentence and adds one line per task (name, person, count, ClickUp link filled in after creation). (3) The pushed push script never set a time estimate, so "time logged" is only a promise in the text: people log time themselves; this skill never writes time entries.

**Not done by the model:** rollover outcomes, comment texts for closed items, approval lines and every ClickUp call. Comments are composed from fixed sentence templates per outcome (section 5), so the only free text in the whole skill is the two fields above.

## 4. No duplicates and resuming a half-finished push

**The proof of what exists is the journal, not the receipt.** `journal.jsonl` is append only; each row is one JSON line written and flushed (fsync) before the next step. `mapping.json` and `receipt.json` are rebuilt from the journal by one function, so a crash can never leave a mapping that claims more or less than the journal (RC1). The old rule "refuse to run when a receipt exists" is replaced by "a re-run reads the journal and does only what it does not show as finished".

**Journal row kinds.**

| Row | Written | Holds |
|---|---|---|
| `intent` | before the call | `action_id` (deterministic: `<run id>:<local id>:<kind>`, a repeat adds `:r2`), `kind` (`create`, `comment`, `set-status`, `reassign`), `local_id`, `list_id`, `parent_clickup_id`, planned `name`, `request_hash`, time |
| `done` | after a 2xx with the needed fields (`id`, `url` for a create) | `action_id`, `clickup_id`, `url`, `response_hash` |
| `failed` | after a definite refusal (HTTP 400, 404, 401, 403, or a 429 that stayed) | `action_id`, reason word, HTTP code, never a body that could hold a secret |
| `adopted` | when a lookup finds the item an unknown-outcome create made | `action_id`, `clickup_id`, `via` (`name+parent`), match count 1 |
| `read-back` | after the read that follows each write | `action_id`, `ok`, `baseline_hash` (the live fingerprint just read) |
| `drift`, `missing` | when a live read disagrees with the preview or a mapped id is gone | `local_id` or `clickup_id`, what was seen |

**The mapping file `mapping.json`** (schema `iteration-clickup-mapping/1`; published copy beside the handoff, so the next iteration reads it):

```
{ "schema": "iteration-clickup-mapping/1", "run": "icu-...", "iteration": {"id", "title", "due_date", "due_ms"},
  "target": {"workspace_id", "list_id", "list_name_seen"}, "preview_code": "<12 hex>",
  "items": [ { "local_id": "feature:<feature id>" | "task:<feature id>-<person id>", "kind": "feature|task",
               "parent_local_id": null | "feature:...", "name", "assignee_ids": [],
               "stories": ["IronbellyOrg/IronClaude#1078", ...],
               "state": "planned|intent|created|verified|adopted|missing|closed",
               "clickup_id": null | "...", "url": null | "...",
               "request_hash": "...",       // hash of the exact body we send
               "baseline_hash": null | "...", // fingerprint read back right after create (see below)
               "intent_at": "...", "done_at": "..." } ],
  "stories": { "IronbellyOrg/IronClaude#1078": {"task": "task:...", "feature": "feature:..."} },
  "closed": [ {"clickup_id", "outcome", "comment_action_id", "status_action_id", "at"} ] }
```

Keys always contain the repository and `#`, unlike the Iteration 3 receipt (RC4); a test refuses a bare number.

**Text hash and hand-edit detection.** A fingerprint is the SHA-256 of canonical JSON of the fields people can edit and the skill sets: name, description text (`markdown_description`), sorted assignee ids, due date, parent id. Status is left out on purpose: people move status as they work, and that is not an edit of our text. `request_hash` is the hash of what we sent. ClickUp may normalise Markdown (UNVERIFIED), so the hash of what we sent may differ from what a read returns. Therefore after each create the skill reads the item back and stores that read's fingerprint as `baseline_hash`. A later read whose fingerprint differs from `baseline_hash` is a hand edit. For an old item the skill did not create (Iteration 3's items), no baseline exists, so the preview stores the `observed_hash` it read, and `apply` compares the fresh read with that.

**Idempotency rule per kind of call.**

| Call | Safe to repeat? | Rule |
|---|---|---|
| any read | yes | 429: wait `Retry-After` once, retry once, then stop that read with `rate_limited` |
| create task (`POST /list/{list}/task`; `parent` for a subtask; body fields as `/tmp/it4-clickup-push.py` lines 18 to 20) | **no** | the outcome is known only when the response is 2xx with an `id`, and then the row `done` is written. Any other end (timeout, network, HTTP 5xx, a 429 that stayed, a killed process after `intent`) is `unknown`. An unknown create is never repeated until a live lookup ran: list the list again (all pages, closed included) and look for exactly one task with the planned name, the planned parent and, for a task, the planned assignee id. One match: write `adopted` and continue. No match after a complete read: write a new `intent` (`:r2`) and create again. Two or more matches: stop with `E-ICU-UNKNOWN-OUTCOME`, list the candidates, create nothing |
| 4xx other than 429 on a create | no retry | `failed`; the item stays `planned`; the person is told the HTTP code |
| comment on a task (`POST`, endpoint and body UNVERIFIED) | yes, harmless | the comment starts with the tag `[iteration-clickup <action id>]`. If the comments can be read (UNVERIFIED), look for the tag first; if not, an unknown comment is posted once more and tagged `repeat`. A duplicate comment never changes data |
| set status (`PUT /task/{id}`, body `{"status": "<closed word>"}` UNVERIFIED) | yes | read first: already the closed word is `already-correct`, nothing sent; else send, read back |
| reassign (`PUT /task/{id}` with `assignees.add` as `clickup_claim.py` line 236; `assignees.rem` UNVERIFIED) | yes | read the assignee set, compute add and remove lists, send, read back; a set is the same after a repeat |

**How a re-run finds items created but not recorded.** Step 2 (live read) runs first on every resume. For every `intent` with no `done`, `failed` or `adopted` row, it runs the lookup above. For every journal item `done` but with no `read-back`, it reads the item and writes the baseline. It then compares the live list with `mapping.json`: a live task whose name equals a planned name and whose id is in no mapping, journal or receipt is a name collision (a hand-made lookalike or a stranger's duplicate): it is listed in the preview and creation of that item waits for a named `adopt` approval (section 6); nothing is silently adopted unless an `intent` row proves it is ours.

**Crash cases and what the resume does.**

| Crash point | State left | Resume |
|---|---|---|
| after the `intent` row, before the request | no ClickUp item | lookup finds none (complete read), writes `:r2` intent, creates |
| after the request was sent, before the response was read (the dangerous case; the throwaway script has no answer to it) | item exists, no `done` | lookup finds exactly one, writes `adopted`, reads back, continues |
| after `done`, before `read-back` | item exists, no baseline | read, write baseline |
| in the middle of the rollover comments and status writes | some old items closed, some not | each action is idempotent; the change-list hash covers the end state, not the pending actions, so the approval still holds; already-closed items are `already-correct` |
| `mapping.json` half written | none: it is rebuilt from the journal and written with a temporary file and rename | rebuilt |
| two runs at once on one machine | refused by `run.lock` | `E-ICU-RUN-LOCKED` |
| two machines at once (not stopped by a local lock) | possible duplicate | the verify step lists any name that appears twice (section 8); nothing is deleted; residual risk R3 |

**The no-duplicate guarantee, stated precisely.** Under one machine and one run folder, the skill creates an item only after a complete live read showed no item with its name and parent and no journal row shows it. The proof file for a person is `receipt.md`: for each planned item, the ClickUp id and link, from the journal.

## 5. Rollover review against the previous iteration

**Scope of the review.** The review judges the stories ClickUp tracked, not every story of the previous plan. Evidence: the Iteration 3 receipt tracks only 14 stories (Leandro's subtask `1dfj1yrxh1e` with 12, William's subtask `1dfj1yrxh1f` with 2; its `source` names only `E3-leandro.md` and `E4-swill-ib.md`), while the published `.dev/iterations/iteration-3/stories.json` has 58 stories (Ryan 23, Clay 21, Leandro 12, swill-ib 2). The other 44 (Ryan's and Clay's) were never in ClickUp, so there is no old item to close or move for them; the rollover report lists them as `untracked` and does nothing.

**Outcomes (closed list, one per tracked story; no score).**

| Outcome | Meaning |
|---|---|
| `done` | closed on GitHub as completed |
| `cancelled` | closed on GitHub as not planned |
| `handled-elsewhere` with a sub-reason `duplicate`, `moved` or `replaced` | closed as a duplicate of another issue; moved to another repository; or replaced by another issue on the owner's word |
| `rolled-over-unchanged` | open, in the new plan, same person as before |
| `rolled-over-reassigned` | open, in the new plan, a different person |
| `dropped` | open, not in the new plan |
| `unclear` | the facts do not fit one rule: the owner decides before the rollover part can be approved (section 7). Also `unknown` when GitHub could not be read |

**Order of authority when sources disagree.** (1) Live GitHub state of the issue (state, `state_reason`, repository it now lives in, assignee logins): it is where the work happens and every other source is a copy. (2) The new plan (`plan/map.json` or the new `stories.json`): who owns the story next and whether it is in. (3) The previous mapping or receipt: which ClickUp item holds the story. (4) The previous handoff folder: who owned it then. (5) ClickUp status and fields: what a person typed. A lower source never overrides a higher one; a disagreement is written in the rollover report as a finding. Identity is compared by ClickUp user id (the old item's assignee id read live against the new task's configured id), never by name (RC5).

**Rules, first match wins** (`data/rollover-rules.json`, pinned by test):

| # | When | Outcome |
|---|---|---|
| 1 | the issue cannot be read after three tries | `unknown` (no action) |
| 2 | the issue's repository is no longer the key's repository (a transfer; the read shows another `html_url`) | `handled-elsewhere` (moved), with the new address in the comment. Evidence field UNVERIFIED |
| 3 | closed and a duplicate marker is present (a duplicate `state_reason` or a duplicate label; which of the two GitHub gives is UNVERIFIED) | `handled-elsewhere` (duplicate) |
| 4 | closed, `state_reason` completed | `done` |
| 5 | closed, `state_reason` not planned | `cancelled` |
| 6 | closed, no reason or an unknown one | `unclear` |
| 7 | open, in the new plan, same person | `rolled-over-unchanged` |
| 8 | open, in the new plan, different person | `rolled-over-reassigned` |
| 9 | open, not in the plan, and a `replaced by <key>` note given by the owner (a flag or the planning run's `rulings.tsv`, UNVERIFIED shape) | `handled-elsewhere` (replaced) |
| 10 | open, not in the plan | `dropped`, with the planning skill's out-reason when a plan run exists |

Because rule 4 outranks the plan, a story the new plan still lists but GitHub shows closed is `done` and the report adds the finding "the plan lists a closed issue; run the planning refresh". The skill never edits the plan.

**ClickUp action per outcome, at the level where ClickUp holds data (the item, not the story).** An old item holds several stories, so the item's fate is decided from all its stories:

| Item situation | ClickUp action | Never |
|---|---|---|
| every story `done`, `cancelled` or `handled-elsewhere` | close the item: comment (fixed sentence naming each story, its outcome and reason) then set the closed status | delete; edit the description |
| some stories rolled over or dropped, others finished | close the item with a comment that names, for each rolled story, the new item (name and link) it now lives on, and for each dropped story the plain words "not in the iteration N plan, still open on GitHub, no ClickUp item tracks it" | reassign it; move it under the new feature (parent change is UNVERIFIED and not used) |
| every open story went to the same one new task of a different person | default as the row above. `reassign` (add the new person, remove the old) is offered in the rollover part only as an owner's choice per item, because it puts two iterations' time on one item. Needs `assignees.rem`, UNVERIFIED | do it without the owner's choice |
| the item is already in the closed status | no action; listed as `already closed` | reopen |
| a person changed the item since the preview (fingerprint differs) | skip, list as `drift` (section 8) | overwrite |
| the item is a parent whose children are all closed (by us or already) and none is hand-made and open | close the parent with a comment naming the children | close it while a hand-made child is open |
| a story is `rolled-over-*` | its new item is the one the plan view says; if that item is not created yet, the close waits until step 9 has verified it | write a comment with a link that does not exist yet |
| a story is `dropped` or `unclear` | comment only on the old item if the owner chose `keep open` for it; otherwise included in the close comment | decide `unclear` by itself |

**The old person-as-epic shape of Iteration 3.** Parent `1dfj1yrxh1d` ("IronClaude iteration 3: Leandro's epic E3 and William's epic E4") holds two person subtasks. Under the fixed two-level shape the parent has no meaning of its own, so it is treated as a container: close both subtasks first (each by its own stories), then close the parent last with a comment "iteration 3 ended; its two tasks are closed; open work continues in iteration 4 on <list of new items>". Nothing is re-parented and no Iteration 3 item becomes an Iteration 4 feature, because the Iteration 4 features already exist (receipt `ironclaude-iteration-4-20261210-push-receipt.json`, 5 features `1dfj1yrzvp2`, `1dfj1yrzvp6`, `1dfj1yrzvp9`, `1dfj1yrzvpc`, `1dfj1yrzvpg` and 12 tasks).

**"[Placeholder] William Surmak ..." subtasks.** They are not in any mapping or receipt (the receipt lists only `1dfj1yrxh1d`, `1dfj1yrxh1e`, `1dfj1yrxh1f`), so they are hand-made by the rule of section 6: found by the live read, listed with id, name, parent, status and assignee, and left alone. Where they sit (under `1dfj1yrxh1d` or elsewhere in the list) and their ids are UNVERIFIED, because no file read shows them. If one is open under `1dfj1yrxh1d`, the parent stays open and the report says why.

**Worked example: Iteration 3 items against the Iteration 4 plan.** GitHub states below were read on 10 and 11 December 2026 with `gh api repos/IronbellyOrg/IronClaude/issues/<N>` by the author of this specification (read only). "IronClaude" means IronbellyOrg/IronClaude; the repository of each Iteration 3 story is an assumption from the receipt's `source` (UNVERIFIED as a rule, but all 14 numbers resolved there). "New item" ids come from the Iteration 4 receipt. Person names are the plan's, ids are what the real run would compare.

| Old item | Story | Live GitHub | In Iteration 4 plan? | Outcome | New item |
|---|---|---|---|---|---|
| `1dfj1yrxh1e` Leandro | IronClaude#446 (WC-9: retry index.lock before a worker report) | closed, completed, 2026-12-01 | no | `done` | none |
| | IronClaude#699 (claim script makes the issue worktree without an agent) | closed, not planned, 2026-11-27 | no | `cancelled` | none |
| | IronClaude#702 (protect the default branch of IronClaude) | closed, completed, 2026-12-03 | no | `done` | none |
| | IronClaude#333 (crash-recovery bootstrap_scan.sh exits non-zero) | closed, completed, 2026-11-26 | no | `done` | none |
| | IronClaude#825 (launch-level guard does not protect integration) | closed, completed, 2026-12-09 | yes, William, E4-F1-S4 | `done` (rule 4 outranks the plan); finding: the plan and the pushed William task `1dfj1yrzvp8` still list a closed issue | none (listed on `1dfj1yrzvp8`) |
| | IronClaude#733 (unattended mode for /sc:implement) | open, assignee clayphi | yes, Clay, E2-F2-S3 | `rolled-over-reassigned` | `1dfj1yrzvp7` (Clay, Worker safety and review quality) |
| | IronClaude#376 (sc:adversarial scoring mixes rubrics) | open, assignees clayphi and swill-ib | yes, Clay, E2-F6-S4 | `rolled-over-reassigned` | `1dfj1yrzvp7` |
| | IronClaude#552 (issues classed as blockers too eagerly) | open, assignee clayphi | yes, Clay, E2-F6-S8 | `rolled-over-reassigned` | `1dfj1yrzvp7` |
| | IronClaude#465 (verifier report delivery failure) | open, assignee swill-ib | yes, William, E4-F8-S1 | `rolled-over-reassigned` | `1dfj1yrzvp8` (William, Worker safety and review quality) |
| | IronClaude#603 (incorporate spec-panel review and QA) | open, assignee swill-ib | yes, William, E4-F6-S1 | `rolled-over-reassigned` | `1dfj1yrzvp8` |
| | IronClaude#618 (ruff version follows the Coder image pin) | open, assignee swill-ib | yes, William, E4-F2-S1 | `rolled-over-reassigned` | `1dfj1yrzvpf` (William, Developer tooling, release and harness) |
| | IronClaude#313 (tests must not depend on old logs) | open, assignee swill-ib | yes, William, E4-F2-S2 | `rolled-over-reassigned` | `1dfj1yrzvpf` |
| `1dfj1yrxh1f` William | IronClaude#540 (foreground swarm run does not write done.json) | closed, completed, 2026-11-30 | no | `done` | none |
| | IronClaude#555 (detached swarm child drops output delivery) | closed, completed, 2026-12-03 | no | `done` | none |

Counts: 14 tracked stories = 6 done (446, 702, 333, 825 under Leandro; 540, 555 under William), 1 cancelled (699), 7 rolled over to a different person, 0 rolled over unchanged, 0 dropped, 0 handled elsewhere. Check: 6 + 1 + 7 = 14. The live assignees of the seven open stories (Clay for three, William for four) equal the Iteration 4 plan's owners, so two sources agree on "different person". Duplicate or transfer evidence was not read (no timeline read), so rules 2 and 3 are UNVERIFIED for the 6 done and 1 cancelled stories; they would not change the closing action, only its wording.

Item-level result the skill would propose: close `1dfj1yrxh1e` (comment: 5 finished or cancelled, 7 continue on `1dfj1yrzvp7`, `1dfj1yrzvp8`, `1dfj1yrzvpf`; no reassign because three different new items), close `1dfj1yrxh1f` (both done), then close the parent `1dfj1yrxh1d` last, unless a hand-made child is open. In addition, 14 Iteration 3 stories reached Iteration 4 (8 of Leandro's, 5 of Ryan's, 1 of Clay's, counted from the two `stories.json` files); Ryan's 5 and Clay's 1 were untracked in Iteration 3, so they get only a line in the report. Whether any of the three old items is already closed in ClickUp, and what status word closing uses, are UNVERIFIED (no live ClickUp read was made).

**Adopting the 17 items already pushed by hand.** Iteration 4's items exist only in the receipt. A run for Iteration 4 therefore starts with `--adopt-receipt <Iteration 4 receipt>`: each receipt item is read live (id exists, name equals, assignee id equals the configured id) and written to the journal as `adopted via receipt`, so no create is attempted for it (no duplicate of the 17) and the rollover review above can run against them. Items that fail the check are listed, not adopted.

## 6. Hand-made tasks

**Definition by exclusion.** A task is hand-made when a complete live read of the list finds it and its id is in none of: the journal of this run, `mapping.json` of this run, any prior mapping given with `--prior-mapping`, any receipt given with `--prior-receipt` or `--adopt-receipt`. Because both iterations live in one list (RC6), the known set must include every earlier mapping and receipt; a hand-made list built from this iteration's mapping alone would flag all of Iteration 3's items. `handmade` therefore refuses to run when `--prior` is neither given nor `none` (`E-ICU-PLAN-INPUT`).

**What is listed.** The list is long (the list holds other work too), so the report separates: (a) hand-made tasks that are children of any known item, or whose Department value is the configured AI option, or whose name contains `iteration <N>` of this or the previous iteration: listed one by one with id, name, parent, status, assignee ids, due date, and the reason it was listed; (b) all other hand-made tasks: counted only ("37 other tasks in the list, none touched"). How the Department value reads back in a task (`custom_fields[].value`, shape for a drop-down) is UNVERIFIED; if it cannot be matched, every hand-made task goes to group (a). `[Placeholder] William Surmak ...` subtasks fall in (a) by being children of `1dfj1yrxh1d` or by name (UNVERIFIED which).

**What is done with them.** Nothing. They are listed in part 3 of the preview under the heading "left alone". The skill does not edit, close, comment on, reassign, re-parent or count their time. A hand-made task is never closed because its parent is closed (the parent stays open instead, section 5).

**Name collisions are hand-made too.** A hand-made task with exactly a planned name in the same list (for example someone created `IronClaude iteration 5: Platform` by hand) is listed as `lookalike`; the skill creates nothing under that name until the owner decides `adopt` or `leave` (below).

**Which approval allows a change, and what it quotes.** One line per task and action, in the owner's own words (section 7 for channels):

`approved icu-<run id>-handmade-<clickup id>-<action>-<8 hex>`

`<action>` is one of `close` (comment then closed status, comment text from a fixed template that quotes the line), `comment` (a fixed-template comment only), `reassign:<person id>` (needs the verified `assignees.rem`, I-3), or `adopt` (make a lookalike or a stray task ours, so later runs may change it). The 8 hex digits are the first 8 of the task's fingerprint as read for the preview. The preview prints each ready-to-copy line next to the task. The line quotes the task id (so a typo names another task and is refused), the action word, and the state seen. If the fingerprint changed before apply the approval is stale for that task only. An action outside the four words, an edit of name or description, a time entry change and a delete are not available under any approval. The preview also prints, for each listed task, who made it and who is assigned (creator field UNVERIFIED), so the owner can ask that person first; a line may end with `confirmed-with <person id>`, recorded in `approvals.tsv`, and never required.

## 7. Approval points

**What the owner reads.** One file, `<run dir>/preview.md`, plain English, built by `preview` from `preview.json`. Its parts, in order: **Part 0** what yes does, in everyday words (it creates N feature items and M task items in list "<name>" (id), due <date>; it closes K old items with a comment and does not delete anything; time already logged stays); the list id, its name as read live, the previous iteration's list id and the due date, side by side (RC6). **Part 1** every item to create: full title, full description exactly as it will be sent, assignee, tags, priority, status, Department, due date, parent. **Part 2** every change to an existing item: its id and link, its stories with outcome and one-line evidence, the exact comment text, the status it will be set to, and the line to keep it open (`keep`). **Part 3** hand-made tasks left alone, each with its copy-ready line (section 6). **Part 4** findings: plan lists a closed issue, name collisions, a prior item already closed, an item missing in ClickUp, an unverified API fact the run relies on (section 12). **Last** the exact lines to answer. The machine form `preview.json` carries the exact request body and `request_hash` of every create, so what the owner read is what is sent.

**The lines.** Each line is the owner's own message; optional words follow it. A line is accepted only when it equals a line the preview printed, character for character.

| Approval | Exact line | Binds (the "change code") | Allows |
|---|---|---|---|
| Create | `approved icu-<run id>-create-<12 hex>` | sha256 of: list id, due date in milliseconds, then each item's local id, parent local id and `request_hash` in order | the creates of part 1 and nothing else |
| Roll over | `approved icu-<run id>-rollover-<12 hex>`, optionally `keep <clickup id>[,<clickup id>]` to leave items out | sha256 of: for each old item, its id, its preview-time `observed_hash`, its end state (closed status word, comment hash), minus the kept ones, plus every `decided` row | the comments and status changes of part 2 |
| Decide an unclear story | `decided icu-<run id> <Owner/Repo#N> done` or `... cancelled` | the story key and the live state read | resolves rule 6 of section 5; the rollover line is refused while any story is `unclear` |
| Hand-made task | `approved icu-<run id>-handmade-<clickup id>-<action>-<8 hex>` (section 6) | that task's fingerprint | that one action on that one task |
| Recreate a missing item | `approved icu-<run id>-recreate-<local id>-<8 hex>` (section 8) | the mapped item and the live absence | one create of that local id |

The create line and the rollover line are separate on purpose (Q21 of the planning design, preconditions (a) to (d), asks the push to have its own line, never the plan's): the owner can approve the new items now and the closings later, and the closings need the creates finished because the comments link the new items. The planning skill's `approved ap-<run id>-plan-<plan code>` never counts here, and these lines never count there.

**Who may relay.** The channels of WORKER-CONTRACT WC-3 (lines 60 to 64), as the planning design DV1 adopts them: (a) the owner's own chat message in the current conversation; (b) a dashboard response, once the dashboard answer path is released; (c) a coordinator's relay that quotes the owner's exact line and names the exact scope. `approve --channel chat|relay [--relayed-by <name>]` refuses anything that is not exactly a printed line, refuses a relay without the quoted line and the coordinator's name, and refuses a line from a person other than the configured approver (`E-ICU-APPROVAL-REFUSED`). Another agent's message, a coordinator's summary, a paraphrase, a generic go-ahead and any file never count. The skill never approves for anyone and a nested call (`--nested`) can never reach this step.

**What a changed file does to an earlier approval.** `apply` recomputes every code from the files as they are now plus a fresh live read. A different code is `E-ICU-APPROVAL-STALE` for that part: nothing in that part is written, and `approvals.tsv` marks the old row `superseded` (rows are never deleted or rewritten). A changed `plan-view`, `texts/`, config, list id, due date or a live fingerprint that no longer matches changes the code of the part it feeds; the preview is rebuilt, the owner reads the new part and gives a new line. A hand edit of one item stales only that item's rollover or hand-made approval (listed as `drift`), not the others.

**What is written before and after.** Before the line: only files in the run folder, and read-only calls to ClickUp and GitHub. At the line: one `approvals.tsv` row (time, channel, who, relayed by, exact line, kind, code, `active`). After it, in order: `intent` rows, the calls, `done` and `read-back` rows, then `mapping.json` and `receipt.*`. Nothing in ClickUp changes without an active row whose code equals the current code.

## 8. Failure handling

Every failure is recorded as a journal row (writes) or a `record.md` line (reads), carries one code `E-ICU-*` (listed in `SKILL.md`, `refs/errors.md` and `data/error-codes.json`, compared both ways), and is told to the person in one plain sentence with the next action. Exit codes as the planning driver: 0 done, 1 a check failed or a write did not read back, 2 usage or config, 3 a read failed, 4 refused by a guard, 5 needs a person.

| Case | Detection | Recorded | What the run does | What the person is told |
|---|---|---|---|---|
| A call fails (HTTP 5xx, timeout, network) | `ClickUpError("network")` or `http_5xx` from the helper | read: `record.md` line; write: `intent` stays open (unknown outcome) | read: three tries then `E-ICU-GH-READ` or a ClickUp read failure, stop the step; write: resolved by the lookup rule of section 4 before anything repeats | "One call did not finish. Nothing was repeated blindly. Run the same command with `--resume <run id>`" |
| Rate limit (HTTP 429) | helper | `failed` row only if it stayed | wait `Retry-After` once, retry once (as `clickup_claim.py` lines 119 to 123); a create that got 429 is resolved by lookup before any second POST; if it stays, stop the step cleanly (journal complete), `E-ICU-RATE-LIMITED`; pacing `min_interval_seconds` between writes avoids it | "ClickUp asked us to slow down. N of M items are done and recorded; resume in a few minutes" |
| Authentication failure | HTTP 401 or 403 | `failed auth`, token never logged | stop the whole run at once, no other call | "The ClickUp token is missing, wrong or expired. Set `CLICKUP_API_TOKEN` in your environment and run again. Do not paste it here" |
| Missing token | `CLICKUP_API_TOKEN` empty at intake | `record.md` | `E-ICU-NO-TOKEN`; no run folder beyond `record.md`; nested: contract `failed`, reason `no_token` | same as above |
| Page cap | the paged reader hit `max_pages` (default 50 here; env `CLICKUP_MAX_PAGES` honoured with the claim script's rule: a positive integer, else the default) before an empty page | `record.md`, snapshot marked `complete: false` | `E-ICU-PAGE-CAP`: no preview can be approved from an incomplete read, `apply` refuses, no lookup answers "none" (fail closed, as `clickup_claim.py` lines 203 to 206) | "The list is longer than the page limit; raise `CLICKUP_MAX_PAGES` and run again" |
| Item changed by hand since the preview | fresh fingerprint differs from `observed_hash` (old item) or `baseline_hash` (our item) | `drift` row | that item is skipped, listed with what changed, never overwritten; other items go on; the rollover code of the other items still holds | "Item <id> was edited after you read the preview. It was left as it is. Re-run `preview` to see it again" |
| An item deleted by hand | a mapped id missing from a complete live read, or `GET` gives 404 (UNVERIFIED which) | `missing` row, mapping state `missing` | never recreated by itself (a person may have deleted it on purpose, and its time entries are gone with it); stories it held are listed; a later run offers `recreate` in part 4 | "Item <id> (<name>) is gone from ClickUp. Nothing was recreated. To make it again, give the `recreate` line in the preview" |
| A partly applied rollover | journal has some `done` and some open `intent` rows | per-action rows | resume: each close is idempotent (read first, `already-correct`), the approval still holds because the code covers the end state; remaining items continue | "K of N old items are closed. Run again with `--resume`" |
| Create done but rollover comments link a missing item | link target not `verified` | `failed requires <local id>` | the close waits; the other items go on | "Item <name> was not closed because its new item is not created yet" |
| Wrong list id | `GET /list/{id}` (UNVERIFIED endpoint) fails or its name differs from the config's `list_name_expected`; or the list id differs from the previous iteration's list id | `record.md`; shown in part 0 and part 4 | `E-ICU-LIST` stops the read if the list cannot be read; a changed id or name is not a stop but a finding printed first, so the owner confirms it with the create line (the code includes the list id) | "List id <id> is called '<name>'; last iteration used <id>. Check this before you answer" |
| Closed status word unknown | the list's statuses (UNVERIFIED read) have no word matching `status_closed` | `record.md` | `E-ICU-CLOSED-STATUS`: creates may go on; the rollover part is not offered | "I cannot tell which ClickUp status means closed in this list. Name it in the team file" |
| A name appears twice after a run | `verify`'s fresh read | `receipt.md` section "Duplicates" | `E-ICU-DUPLICATE-FOUND`, exit 1, nothing deleted, both ids listed | "Two items called <name>: <id> (ours) and <id>. Delete is for a person to do in ClickUp" |
| Unknown outcome with two matches | lookup returns 2 or more | `journal` | `E-ICU-UNKNOWN-OUTCOME`, creates nothing for that item | "Two items could be the one we created; pick the one to keep" |
| GitHub read fails for a story | three failed reads | `unknown` outcome | that story gets no action; its item is not closed (an item with an `unknown` story never closes) | "Issue <key> could not be read; its ClickUp item was left open" |
| Plan input not complete or unreadable | step 1 checks | `record.md` | `E-ICU-PLAN-NOT-COMPLETE` or `E-ICU-PLAN-INPUT`, stop | "The planning run is not complete (or `map.json` has no recognised schema)" |
| Worker or nested start | the command sees a worker session | none | `E-ICU-NOT-A-PERSON-SESSION`, no block | the planning design's own wording for its code |

**Result block.** The skill prints one block, last, also after a stop (the shape of planning section 12): `iteration_clickup_return` with keys `run`, `step` (last step whose end check held), `outcome` (`complete`, `partial`, `stopped`), `preview` (path or null), `created`, `closed`, `reassigned`, `listed_hand_made`, `drift`, `escalations[]`, `stop` (a code or null), `next`. `complete` means nothing waits on the owner; `partial` means an approval or a follow-up waits (one sentence each); `stopped` carries the code. The same facts go to `return-contract.yaml` (section 9).

## 9. How the planning skill calls it

**What I found in the planning design while checking this.** Four facts, each from `design-spec.md`, bear on the call. (1) `clickup_skill` exists in the config table (line 225) and in section 6's validation and amend text (line 233: a change marks wave 13 only), but the section it points to, "Wave 13 and the ClickUp skill" in section 12, is not present under that heading (grep finds the phrase only in line 225), and wave 13 (line 157) and `refs/return-contract.md` do not mention the call. I treat the owner's decision as made (the revision 3e brief `review-r3/revise-brief-3e.md` item 4) and this section states what those paragraphs must say. (2) Section 3 (line 93) gives the planning skill `allowed-tools: Read, Write, Edit, Bash, Task` and says "No `Skill`", so as written it cannot invoke another skill. (3) The planning result block has exactly nine keys and no `artifacts` key (lines 734 to 745), while the 3e brief asks to list the nested contract in the result block's `artifacts`. (4) `plan/map.json` is private to the run folder (section 11: "`map.json`, `PLAN.md` and `record.md` stay private") and has no published schema promise; it is the only machine form of features, tasks and stories the new plan produces (the published handoff is Markdown only).

**Parameter.** Name `clickup_skill` (planning config, default `iteration-clickup`, `none` skips). The planning driver, not its prose, turns it into the call: `iterplan status --final` prints one line, `CLICKUP_CALL skill=sc:<value> args="--plan-run <run dir> --iteration <title> --nested --report-dir <run dir>/nested/<value>-1"`, built from `config.lock.json`, and the session invokes the Skill tool with exactly that. Protocol and refs say "the skill named by `clickup_skill`", and the planning protocol test scans for the literal `iteration-clickup` and allows it only as the default constant in `lib/config.py` and in `data/`.

**What the planning skill passes in.** The run directory (its `plan/map.json`, `config.lock.json`, `record.md`), the iteration title and the report directory. It passes no token, no list id and no person fact: those come from this skill's own team file. The planning skill does not choose `--prior`: this skill finds the previous mapping in the previous iteration's published handoff folder (`<handoff folder>/clickup/mapping.json`, the folder pattern of the planning config `handoff.folder`), and when none is there it stops at step 3 with a plain question in the contract's `next` ("name the previous receipt with `--prior-receipt`, or `--prior none`").

**What `--nested` does.** Steps 0 to 7 only. All reads, no ClickUp write, no wait. It writes `preview.md` and returns, so the planning session can print its own result block without a person answering inside it. The owner's approval waits belong to a later `/sc:iteration-clickup --resume <run id>`.

**What the planning skill reads back: one file.** `<report dir>/return-contract.yaml`, shaped by WORKER-CONTRACT WC-4 (`src/superclaude/core/WORKER-CONTRACT.md` line 34) with this skill's own block beside the worker fields:

```yaml
worker_contract_version: "1"
worker_status: partial            # succeeded | partial | failed | blocked
command: "/sc:iteration-clickup --plan-run ... --nested ..."
report_path: <run>/preview.md     # or <run>/receipt.md after apply
artifacts: []                     # run folder is outside the repository, so WC-4 leaves paths out
reason: null                      # set when failed (a code E-ICU-*)
iteration_clickup_return:
  run: icu-...
  step: 7                         # last step whose end check held
  outcome: partial                # complete | partial | stopped
  preview: <run>/preview.md
  created: 0
  closed: 0
  reassigned: 0
  listed_hand_made: 14
  drift: 0
  waits: ["preview approval"]     # closed list: preview approval | create approval | rollover approval | hand-made approval
  stop: null
  next: "/sc:iteration-clickup --resume icu-... (read <run>/preview.md first)"
```

The planning skill uses `worker_status`, `report_path` and `iteration_clickup_return.waits` and `next` only.

**If the call is skipped, absent or fails.** Planning outcome and every gate are unchanged (the 3e brief). The planning record gets one line `ClickUp: not called (<reason>)` with reason `disabled` (value `none`), `not-installed` (the Skill tool reports no such skill), `no-token` (contract `failed`, reason `no_token`), or `failed <E-ICU code>`. When the nested skill stopped at its preview wait, the planning result block gets one `escalations` entry "ClickUp preview waits for the owner: read <preview path>" and `next` names the resume command. No planning gate depends on any of it.

**How the person resumes later.** `/sc:iteration-clickup --resume <run id>` (the id is in the contract), or from scratch with `/sc:iteration-clickup --plan-run <planning run dir>`. A resume recomputes input hashes and continues at the first unfinished or stale step, as the planning skill does.

**The exact change this needs in the planning design (one paragraph, not applied here).** In `design-spec.md`: (a) section 3 `allowed-tools` becomes `Read, Write, Edit, Bash, Task, Skill`, the "No `Skill`" clause and the R11 row of section 13 change to say `Skill` is used for the one call below, and the protocol test's two tool lists follow; (b) wave 13 (line 157) and `refs/return-contract.md` gain: "after the record says complete and before the result block, if `clickup_skill` is not `none`, `iterplan status --final` prints `CLICKUP_CALL ...`, the session invokes that skill, reads only its `return-contract.yaml` (`worker_status`, `report_path`, `waits`, `next`), writes one `ClickUp:` line to `record.md`, and adds the escalation and the `next` text described above; the result block keeps its nine keys (the contract path goes to `record.md`, not to a new `artifacts` key)"; (c) the "Wave 13 and the ClickUp skill" paragraph that line 225 already cites is written with that text; (d) `plan/map.json` gains a top-level `schema` key (for example `iteration-plan-map/1`) and the iteration's `title`, `start` and `end` dates, documented as a read contract for `iteration-clickup`, with a test that fails if a key it reads is removed; (e) the `Skill` call is part of increment I-3 (wave 13 is the closing step), and the nested skill's own increments I-0 and I-1 (section 12) come first; (f) Q21 and decision 12 point to this document as the nested skill's design.

## 10. Safety and secrets

**Token.** The only source is the environment variable `CLICKUP_API_TOKEN` (the person's own personal token, as `clickup_claim.py` lines 8 to 11 say). Only `lib/clickup_api.py` reads it; it goes into the `Authorization` header and nowhere else. It is never an argument (no `--token` flag exists), never in `config.lock.json`, `state.json`, `journal.jsonl`, any log, `record.md`, the contract or a prompt. The session never sees it: the model's work (section 3, step 6) takes files as input and the environment is not passed in. The helper catches every exception and prints a short word, never a traceback (`clickup_claim.py` lines 241 to 242). A team file holding a value shaped like a token (`pk_` followed by digits and letters) is refused without echoing it. HTTP request logs hold method, path and status code, never headers or bodies.

**What is logged.** Per call: the action id, method, path (with ids), HTTP status, elapsed time. Not logged: headers, request bodies (the body hash is), response bodies beyond the fields the skill reads, task descriptions of tasks that are not ours.

**Order of every write: read, compare, write, read back.** (1) Read the item live. (2) Compare with the approved end state and the preview-time or baseline fingerprint: equal to the end state is `already-correct` and nothing is sent; a different fingerprint is `drift`. (3) Write a journal `intent` row, then send. (4) Read the item again and compare it with what was meant; write `read-back`. A mismatch is exit 1 and is never retried by overwriting.

**Never delete.** The helper's method whitelist is `GET`, `POST`, `PUT`; the string `DELETE` appears nowhere in the skill folder (a static test). Closing is a comment then a status `PUT` (section 5); time entries are never read or written; because nothing is deleted, time already logged on an item survives. Reassigning (when ever used) changes only assignees. A scratch item made while checking the API (increment I-0) is closed, not deleted, like any other.

**Unattended and worker-contract rules.** The skill is on the never-as-worker list (WORKER-CONTRACT line 24) and has no `--unattended` mode, because every write needs a person's line. The nested call does only reads. Its contract follows WC-4 so a coordinator can read it (`worker_status`, `report_path`, `artifacts`), and it never sends a lifecycle message or starts a worker (WC-8, WC-13: no Orca call anywhere; a test scans for `orca`). A wait ends the message with one line starting exactly `DECISION NEEDED:` (WC-20).

**GitHub and git.** Reads only: `gh api repos/<owner>/<repo>/issues/<N>`, with the repository named in the path (the rule of `sc-closeout-protocol/SKILL.md` line 49: every call names its repository; no `gh repo set-default`, no fork-parent default). The repository list is the union of the repositories in the plan view and the prior view; any other host or repository is refused. A static test denies `-X`, `--method`, `-f`, `--field` and any `gh` verb other than `api` and `auth status` in the skill folder. The skill never commits, pushes, merges, opens a pull request, creates a branch or worktree, or writes under a checkout; the published copies are files in the run folder that a person publishes. It passes no Orca link flag.

**Trusted and untrusted text.** Issue titles come from other people. They reach ClickUp only as cleaned titles inside the generated list lines, after the owner read them in the preview. The model's two fields are checked for links, paths, backticks, internal codes and dashes, so an instruction hidden in a title cannot add a URL or a code block to a ClickUp description. The owner's reading of part 1 is the last control.

## 11. Config and environment

**Why a team file of its own.** The planning team file has closed keys and refuses any other (planning `design-spec.md` section 6, "any other key is `E-ITER-CONFIG-INVALID`"), and holds no ClickUp user id. ClickUp ids therefore live in a second file, `~/.config/superclaude/iteration-clickup.json` (or a pointer file naming one kept in a repository the team controls, with the same one-level, absolute-path rules as planning DV8). Its `people[].id` values must equal the planning run's `config.lock.json` people ids when a plan run is given (`E-ICU-PEOPLE-MISMATCH`). The skill's text and scripts hold none of these values (a test scans for the Iteration 4 ids, RC3). The values below are the Iteration 4 values, as an example only (sources: the preview JSON `target`, `defaults` and the build script lines 8 to 12); the skill ships a placeholder file refused as shipped.

| Setting | Where | Example value (Iteration 4) | Looked up live or stored |
|---|---|---|---|
| `schema` | team file | `iteration-clickup/1` | stored |
| `workspace_id` | team file; env `CLICKUP_WORKSPACE_ID` if set must equal it | `14226392` | stored, cross-checked |
| `folder_id` | team file, shown in the preview only | `90174360968` | stored; no call uses it |
| `list_id` | team file; `--list-id` overrides per run | `901715162567` | stored; the list's name is read live (UNVERIFIED endpoint) and shown |
| `list_name_expected` | team file, optional | `Sprint 4 (7/13 - 7/31)` | stored; a difference is a finding |
| `department.field_id`, `.option_id`, `.name` | team file | `43bdc469-92f0-47b0-b4e0-b6f436734609`, `38f311fa-5331-415d-9839-e8028198f19b`, `AI` | stored; sent as `custom_fields: [{id, value}]` (shape of push script line 19) |
| `priority` | team file | `2` (high) | stored |
| `status_open` | team file | `to do` | stored; sent on create |
| `status_closed` | team file | UNVERIFIED (not in any file read); looked up from the list's statuses and written to the file by the person | stored after a live check |
| `tags.base`, `tags.parent`, `tags.child` | team file | `["ai","internal"]`, `story`, `subtask` | stored |
| `due_time_utc` | team file | `10:00` (from `it4-clickup-push.py` line 8 comment, `2026-12-20 10:00 UTC`) | stored; the iteration's last day comes from the plan view or `--due` |
| `people[]`: `id`, `name`, `clickup_user_id`, `approver` | team file | Ryan Wiancko `10716339`, Clay Merritt `89277286`, William Surmak `95355439` (build script lines 9 to 11); Leandro Machado: id not in any file read, UNVERIFIED | stored; the token owner's id is read live (`GET /user`, `user.id`) and must equal the `writer` person's |
| `writer` | team file | the approver's person id | stored |
| `name_templates` | team file | parent `{prefix} iteration {n}: {feature}`, task `{first name}: iteration {n}, {feature} ({k} issue(s))`, `prefix` `IronClaude` | stored; derived from the receipts' names |
| `max_pages`, `min_interval_seconds` | team file; env `CLICKUP_MAX_PAGES` | 50, 1.0 | stored; the env value uses the claim script's rule |
| `run_root` | team file | `~/.local/state/superclaude/iteration-clickup/runs` | stored |

Per run (flags, never the file): plan run, iteration title and due date (without a plan run), prior mapping or receipts, `--adopt-receipt`, `--list-id`. Looked up live on every run and never stored: the token owner, the list's tasks, closed statuses (if the endpoint is verified), GitHub issue states. The fixed texts (the "all instructions, results and discussion are on the GitHub issues" line, the standard acceptance lines, the time lines, the comment sentences per outcome) are skill templates, not team facts, because the owner fixed their form. The environment names reused from the claim skill are `CLICKUP_API_TOKEN`, `CLICKUP_WORKSPACE_ID` and `CLICKUP_MAX_PAGES`; `CLICKUP_LIST_IDS` is not reused (the list is a stored setting).

## 12. Increments

Each is its own `/sc:workflow` plan and `/sc:implement` run, as the planning design section 15 does, with its own pull request through `/sc:pr-submit --monitor 3` (the repository rule). Order is chosen so that nothing writes to ClickUp until the API facts are recorded.

| Inc | Content | Acceptance check |
|---|---|---|
| **I-0 API facts (no skill yet)** | `lib/clickup_api.py` with its tests, and a read-only `probe` verb that records, as scrubbed fixtures under `tests/skills/fixtures/clickup/`: the closed-tasks parameter of the list read, one task read, the list's statuses and name, the shape of a Department drop-down value in `custom_fields`, the task's creator and parent fields, the comments read. With the owner's separate yes (and only then) one scratch task in a scratch list is created, commented on, its status set to the closed word and `assignees.rem` tried, then closed (not deleted). Result: `data/api-facts.json` with every fact marked `recorded` or `refused` | the fixtures exist; `test_api_facts.py` fails if a fact the skill uses is still `UNVERIFIED`; the token never appears in any fixture |
| **I-1 smallest useful build: preview and create, resumable** | command, protocol skill, driver verbs `intake plan-view read-clickup prepare-texts check-texts preview approve apply(create) verify status`, journal and mapping, the model's two fields, the `--nested` stop after the preview, the contract file, `--adopt-receipt`. No rollover, no hand-made handling beyond listing | replay of the Iteration 4 shape: from the real `stories.json` a fake ClickUp receives exactly 5 feature and 12 task creates (17); a kill after the 9th request with the response lost followed by `--resume` ends with 17 items and 0 duplicates; a second full run creates nothing; the same run with the 17 receipt items adopted creates nothing; the preview text of each item equals the rules of section 3 |
| **I-2 rollover review and closing** | `read-prior`, `read-github`, `rollover`, rollover part of the preview, the rollover and `decided` lines, closing with comment and status, `handmade` listing, `E-ICU-LIVE-DRIFT` | the 14-story worked example of section 5 gives 6 done, 1 cancelled, 7 rolled over (reassigned), item actions close `1dfj1yrxh1e`, `1dfj1yrxh1f`, then `1dfj1yrxh1d`; a hand-made placeholder under the parent keeps the parent open; a fingerprint change after the preview skips that item only; a closed item is never opened or deleted |
| **I-3 hand-made approvals, reassign, recreate, planning call** | the `handmade` and `recreate` lines, `reassign` (only after I-0 shows `assignees.rem`), the planning skill's one change (section 9) in planning increment I-3 | each action works only with its exact line and an equal fingerprint; the planning wave 13 test: `none` calls nothing, a missing skill gives the `ClickUp: not called` line and leaves the outcome `complete` |
| **I-4 status sync** | `--sync`: the brief for the planning design (3e item 3) says a task moves to done when every linked issue is closed or carried over with a note; this reuses the rollover rules with the current iteration as both sides, proposing closes mid-iteration | an iteration whose issues are all closed proposes closing every task; one open issue keeps its task |

I-1 alone replaces the throwaway scripts for new iterations; I-2 handles the owner's second request (review and close); the rest is polish and safety. The owner's three questions that need an answer before I-2 (closed status word, reassign or not, who confirms hand-made changes) are Q2, Q7 and Q8 in section 14.

## 13. Tests

Style: the one existing ClickUp test, `tests/skills/test_clickup_claim.py`, uses a `FakeClickUp` class (line 101), `monkeypatch`, `capsys`, a standard-library-only import scan (line 561) and a token-never-printed test (line 548); these are the patterns reused. The fake here also supports a "process the request, lose the response" mode, which no existing test has. Paired negatives: for each check, break one thing in a copy and the check must raise.

| File | Cases (each beside a passing case) | Known defect it must fail on |
|---|---|---|
| `tests/commands/test_iteration_clickup_command.py` | at most 100 lines; sections in the coordinator order; Activation names installed and project skill paths; Boundaries word for word equal the skill's | |
| `tests/skills/test_iteration_clickup_protocol.py` | layout equals `refs/files.md`; `SKILL.md` at most 127 lines, refs at most 60; `allowed-tools` exactly `Read, Write, Edit, Bash`; error codes equal in `SKILL.md`, `refs/errors.md` and `data/error-codes.json`; no `src/superclaude` path; no `orca`; the string `DELETE` nowhere; no user id, list id, field id or option id of Iteration 4 in any skill file (RC3); the word "epic" only where the planning design allows it; never-as-worker line present | RC3 literals |
| `iteration_clickup/test_clickup_api.py` | 401 and 403 give `auth`; 429 retried once then `rate_limited`; timeout is set; no traceback on any exception; method `DELETE` or `PATCH` raises before any request; token only in the `Authorization` header (checked by inspecting every request the fake saw); standard-library imports only; parity with `clickup_claim.py` constants | RC2 no timeout or 429 handling; closed task deleted |
| `iteration_clickup/test_no_secret_leak.py` | run the whole fake flow with the token `pk_TESTTOKEN123`; search stdout, stderr, every file in the run folder, the contract and the journal for it and for any `pk_` string: none | **token printed** |
| `iteration_clickup/test_journal_resume.py` | kill after `intent` before the request; kill after the request with the response lost (fake processed it); kill after `done`; kill during `mapping.json` write; full re-run; resume after each: always 17 items for Iteration 4, never 18; two matches on lookup stops with `E-ICU-UNKNOWN-OUTCOME`; the receipt never exists unless the journal is complete | **a re-run creating a duplicate**; RC1 receipt written in `finally` |
| `iteration_clickup/test_mapping.py` | schema; keys have `/` and `#` (a bare number is refused); `baseline_hash` stored after create; a changed live description is a hand edit; Markdown normalised by the fake is not (baseline from read-back); status change alone is not an edit | RC4 bare numbers |
| `iteration_clickup/test_plan_input.py` | `map.json` adapter and legacy `stories.json` adapter give the same view for Iteration 4: 129 stories, 5 features, 12 tasks (Ryan 4, Clay 5, William 3); a story in two tasks fails; a person with no ClickUp id fails; a plan run whose `record.md` is not complete fails; a `map.json` without `schema` fails | |
| `iteration_clickup/test_texts.py` | two to three sentences, 80 to 600 characters, backtick, path, URL, `#123`, dash, `D22`, `E-ITER-X`, `wave` each refused; a changed byte outside a marker fails; counts in titles equal list lengths; the cleaned-title rule on the real Iteration 4 titles | RC7 |
| `iteration_clickup/test_rollover.py` | each of the 10 rules and their order; the 14-story worked example of section 5 (6 done, 1 cancelled, 7 reassigned); identity compared by ClickUp id, not name (a renamed assignee still matches); a story the plan lists but GitHub shows closed is `done` with a finding; an `unclear` story blocks the rollover line; an item with an `unknown` story is never closed | RC5 |
| `iteration_clickup/test_apply_close.py` | comment before status; status read first (`already-correct` sends nothing); a closed task is never sent a DELETE (the fake raises on any DELETE); no `PUT` changes name or description; a hand-edit between preview and apply skips that item; a parent with an open hand-made child is not closed | **a closed task deleted** |
| `iteration_clickup/test_handmade.py` | known-set exclusion across two mappings and a receipt (Iteration 3's three ids are not listed as hand-made); placeholders listed, never changed without the exact line; the line with a wrong hash or wrong id is refused; `refuses without --prior` | hand-made touched |
| `iteration_clickup/test_approvals.py` | only an exact printed line counts; chat and relay accepted, relay without a quote refused, dashboard refused until released; a line from another person refused; the planning approval line refused; a changed preview supersedes the old row and `apply` writes nothing; separate create and rollover lines | executor-invented approval |
| `iteration_clickup/test_failures.py` | 429 twice, 401, 403, page cap reached (fail closed), HTTP 404 on an item, a deleted item (`missing`, never recreated), wrong list id, missing token, plan not complete, GitHub read failure | |
| `iteration_clickup/test_return_contract.py` | the WC-4 keys, the nested stop after preview (`worker_status: partial`, no write call in the fake), `failed` with `reason` on a stop, contract written on every outcome | |
| `iteration_clickup/test_no_git_no_github_write.py` | static scan: no `git`, no `gh` verb but `api` and `auth status`, no `-X`, no `--method`, no `-f`; a fake `gh` records only GET paths | |
| `tests/skills/test_worker_contract.py` (edit) | the new command is on `NEVER_AS_WORKER` | |
| planning side (edit) | `clickup_skill` default and `none`; wave 13 prints `CLICKUP_CALL` from the config; the literal `iteration-clickup` appears only as the default constant; a failing or missing nested skill leaves the planning outcome `complete` | fixed name in planning steps |

Also edited, as the planning design lists for itself: `tests/core/test_how_we_work_routing_table.py` and `tests/recommend/test_routing_refresh.py` for the new row in `src/superclaude/core/HOW-WE-WORK.md` (one "Other commands" row, "For a person or a coordinator, never a worker.") and its byte copy under `plugins/superclaude/skills/sc-recommend/refs/`; `CHANGELOG.md`; `docs/user-guide/commands.md`; the registration checklist of planning section 14, items 1, 2, 4 to 8, 12 to 15.

## 14. Risks and open questions

**Risks, ranked by (chance x harm), each with the design's answer.**

| # | Risk | Answer |
|---|---|---|
| R1 | Most ClickUp write-side facts are unverified: the status word for closed, the parameter that includes closed tasks in a read, the comment endpoint and body, status via `PUT`, `assignees.rem`, the list read (name, statuses), a task's creator and parent fields, how a Department drop-down value reads back. The only verified calls are those in `clickup_claim.py` and the push script | Increment I-0 records each as a fixture before I-1 or I-2 relies on it; `test_api_facts.py` fails on an `UNVERIFIED` fact in use; the preview part 4 prints any fact still unverified that the run depends on |
| R2 | The planning skill cannot call this skill as its design stands (no `Skill` tool, no wave 13 text, `plan/map.json` private and unversioned, nine-key block with no `artifacts`) | The one-paragraph change of section 9; until it is made, the person runs `/sc:iteration-clickup --plan-run <dir>` by hand, which loses nothing |
| R3 | Two machines run at once and both create (the local lock cannot see the other) | The pre-create live read, the `verify` read that reports any name appearing twice, nothing deleted; accept the residual and say so in the receipt |
| R4 | Iteration 3's receipt has no repository per issue; the legacy adapter assumes IronbellyOrg/IronClaude | The assumption is written into `prior-view.json` and the report; all 14 numbers resolved as issues there (checked), which does not prove they were the intended repository |
| R5 | ClickUp may normalise Markdown, so "text hash equals what we sent" would flag every item as hand-edited | `baseline_hash` is taken from a read-back after create, never from the request |
| R6 | One list holds many items and several iterations, so the hand-made listing could drown the owner | Two groups (listed one by one when related to our items, Department AI or an iteration name; the rest counted); the known set includes every earlier mapping |
| R7 | Closing may restrict logging time (a closed status in some ClickUp setups), or reassigning mixes two iterations' time on one item | Close-and-link is the default; reassign only on an owner's per-item choice (Q2); I-0 checks whether time can still be added after closing, or marks it UNVERIFIED in the preview |
| R8 | "Plain English" cannot be fully checked by script | Script checks only closed rules (length, sentences, internal codes, dashes, paths); the owner reads every word in part 1 before the create line, and only two short fields per item are model-written |
| R9 | The published `mapping.json` depends on a person publishing it; if it is lost the next rollover has no previous mapping | Fallback `read-prior --from-live`: find the previous iteration's items in ClickUp by the issue links in their descriptions (the claim script's `github_link` rule, `clickup_claim.py` lines 148 to 160) and by the receipt; slower, flagged, same outcome rules |
| R10 | Closing a parent may be refused or may hide children in ClickUp, and closing before children is odd | Children first, parent last; a hand-made open child keeps the parent open; behaviour recorded in I-0 or marked UNVERIFIED |

**Open questions, each with a recommendation.**

| # | Question | Recommendation |
|---|---|---|
| Q1 | Should the planning skill get the `Skill` tool, or print the command for the person instead? | Add `Skill` (one tool, one call, with a test). The owner asked for the planning skill to call it; printing a command is the fallback that the skipped-call path already gives |
| Q2 | May the skill ever reassign an old item to a new person, or only close and create? | Close and create by default; reassign only on the owner's per-item choice and only after I-0 shows `assignees.rem` works, because it mixes two iterations' time on one item |
| Q3 | Where is the durable mapping kept: the handoff repository beside the plan (a person publishes it), or only in the run folder? | Both: the run folder is the working copy, the published `clickup/mapping.json` is what the next iteration reads; R9's fallback covers a missing copy |
| Q4 | Must the token owner be the approver (`writer`), as the planning skill requires for GitHub? | Yes by default (the creator of every item is then the accountable person); the config may name another writer, recorded in the receipt as `acted_as` |
| Q5 | Should the two text fields per item be filled by a fixed-tool worker agent like `iterplan-worker`? | No for 17 items; revisit if an iteration has more than about 40 items, and then copy the stub, guard and hash pattern of the planning design section 8 whole |
| Q6 | Is the mid-iteration status sync (`--sync`, the 3e brief's "moves to done when every linked issue is closed") in scope now? | Keep it as I-4, after the rollover; it reuses the same rules and adds no new write kind |
| Q7 | Which status word means closed in this list, and does the list have separate done and cancelled words? | The owner names it in the team file after I-0 reads the list's statuses; the skill uses one `status_closed` and puts done or cancelled in the comment unless the file names two words |
| Q8 | Who must confirm a change to a hand-made task: only the approver, or also the person who made it? | Approver's line is required; the preview shows the creator and assignee and the line may carry `confirmed-with`; requiring the creator's own word too would block a task whose creator has left |

## Not verified

Not read from any file or live source, so every statement that depends on it is marked UNVERIFIED above:

- Every ClickUp API field and endpoint outside those shown by `clickup_claim.py` and `/tmp/it4-clickup-push.py`: the closed-tasks read parameter, the list read, comments, status via `PUT`, `assignees.rem`, task creator, parent change, Department read-back shape, time entries, whether closing restricts time logging.
- Which ClickUp status word means closed in list `901715162567`, the ids and parents of the "[Placeholder] William Surmak ..." subtasks, the live status of `1dfj1yrxh1d`, `1dfj1yrxh1e` and `1dfj1yrxh1f`, and the ClickUp user id of Leandro Machado. No ClickUp call was made.
- Whether the planning skill's `plan/map.json` has a `schema` key and the iteration's end date; the exact shape of `rulings.tsv`; whether the planning design's section 12 ever gets a "Wave 13 and the ClickUp skill" paragraph (line 225 cites it; I did not find it).
- Whether GitHub gives a duplicate `state_reason`, a duplicate label or a timeline event for "closed as duplicate", and whether a transferred issue is visible from the old key; no timeline was read.
- That the 14 Iteration 3 numbers belong to IronbellyOrg/IronClaude (they resolve there; the receipt's `source` says IronClaude).
- GitHub states in section 5 are as read on 10 and 11 December 2026 and will change; the day of the real run decides.
- The `gh` calls here were one read-only `gh api repos/IronbellyOrg/IronClaude/issues/<N>` per story; nothing was written anywhere but this file.
