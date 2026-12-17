## 14. Scripts and library

**One driver.** Every mechanical step is a verb of one standard-library Python program, `scripts/iterclick.py`, with its rules in `scripts/lib/`, always run from the installed skill as `uv run --no-project python "<skill base>/scripts/iterclick.py" <verb> ...`, where `<skill base>` is the installed copy `~/.claude/skills/sc-iteration-clickup-protocol/` first and the project copy `.claude/skills/sc-iteration-clickup-protocol/` second (the pattern of `src/superclaude/skills/sc-issue-protocol/SKILL.md` line 102, read, and PLAN-DESIGN line 388). No shell scripts and no third-party package: a script imports only the standard library and its own `lib/` (the check of `test_script_imports_only_standard_library`, `tests/skills/test_clickup_claim.py` line 561, read, is copied into the protocol test). Nothing is imported from another skill's folder (section 15 says what is mirrored instead).

**Rules every verb follows.** It prints exactly one line `ITERCLICK <verb> <ok|wait|stop> key=value ...` (with `code=<E-CLK code>` when not `ok`), appends one line to `record.md`, records its input and output SHA-256 in `state.json`, holds the run's `run.lock`, takes `<state_root>/writer.lock` for any step that writes a journal, a mapping, a rulings file or the index and releases only a lock it owns, and catches every exception at its edge so it prints a closed reason and never a traceback (`clickup_claim.py` lines 239 to 242, read). Exit codes: 0 done; 1 a check failed, a write did not read back, or a finding that is not a stop; 2 usage, config or run-folder error; 3 a read failed after its retries; 4 refused by a guard; 5 needs a person (PLAN-DESIGN line 395).

| Verb and arguments | Step | Writes | Stops and waits it can give |
|---|---|---|---|
| `intake --plan-run <dir> --iteration <id> [--previous <dir>\|none] [--config <path>] [--ruling "<iteration-key line>" --source "<quoted words>" --by <person id> --channel chat\|relay [--relayed-by NAME] --at T]` | S0 | run folder, `run.lock`, `state.json`, `record.md` stub, `config.lock.json`, `facts.json`, `inputs/*.json`, new lines of `iterations.jsonl`; then runs `import` | the S0 codes of section 6 |
| `import --run <dir>` | S0 (run by `intake`) | journal events `imported`, an `origin: imported` mapping and a new index line per `receipt_imports` entry not yet imported, under `writer.lock` | `E-CLK-IMPORT-UNMATCHED`, `E-CLK-STATE-INVALID`, `E-CLK-RUN-LOCKED` |
| `resume --run-id <id> [--config <path>] [--refresh] [--take-over --source "<quoted words>" --by <person id> --channel chat\|relay [--relayed-by NAME] --at T]` | any | `state.json` (stale marks), `record.md`; with `--take-over` the two locks, recorded with the quoted words | `E-CLK-RUN-NOT-FOUND`, `E-CLK-RUN-LOCKED`, `E-CLK-PLAN-NOT-READY`; prints `next=<verb>` |
| `read --run <dir>` | S1 | `live/clickup-<n>.json`, `live/github-<n>.json` | `E-CLK-PAGE-CAP`, `E-CLK-AUTH`, `E-CLK-RATE-LIMITED`, `E-CLK-READ` |
| `derive --run <dir>` | S2 | `desired.json`, `rollover.json`, `handmade.json`; reconcile events under `writer.lock` | `E-CLK-AMBIGUOUS`, `E-CLK-IMPORT-UNMATCHED`, `E-CLK-RUN-LOCKED`, `E-CLK-PLAN-SHAPE` |
| `texts --prepare --run <dir> [--retry]` and `texts --check --run <dir>` | S3 | prompt, stub, stub copy and pointer file (`--prepare`); the stub's first line (`--check`) | `E-CLK-WORKER-STALLED`, `E-CLK-TEXT-CHECK` (section 15) |
| `preview --run <dir>` | S4 | `preview.md`, `preview.json`, `changes.json`, `rollover.md`, `handmade.md`, the codes in `state.json` | none |
| `ruling approve --run <dir> --message M --at T --by <person id> --channel chat\|relay [--relayed-by NAME]` | S5 | one `approvals.tsv` row | `E-CLK-APPROVAL-REFUSED`, `E-CLK-APPROVAL-STALE` |
| `ruling add --run <dir> --kind adopt\|handled\|decided\|recreate\|reassign --line "<exact ruling line>" --source "<quoted words>" --by <person id> --channel chat\|relay [--relayed-by NAME] --at T` | any | one `rulings.tsv` row under `writer.lock`; marks S2 stale | `E-CLK-APPROVAL-REFUSED` (not the approver, a paraphrase, a wrong channel), `E-CLK-RUN-LOCKED` |
| `apply --push --run <dir>`, `apply --rollover --run <dir>`, `apply --handmade --run <dir>` | S6, S7, S8 | journals, mappings, `apply-log.md` | the S6 to S8 codes of section 6, `E-CLK-NOT-APPROVED` |
| `finish --run <dir>` | S9 | `receipt.json`, `result.md`, `record.md` complete, the contract on a `--plan-run` start; releases `run.lock`; removes this run's pointer and binding files (section 15) | none |
| `status --run-id <id> [--config <path>]` | `--status` | `status/<stamp>.md` only | `E-CLK-RUN-NOT-FOUND` |
| `probe --config <path> --out <fixture dir> [--scratch-list <list id> --source "<owner's quoted words>"]` | C-0 only | scrubbed fixtures; with `--scratch-list`, the scratch task of section 18 | `E-CLK-AUTH`, `E-CLK-READ` |

`resume` is the verb behind `--resume`: it finds the run folder from the team file's `state_root`, takes `run.lock` (or takes both locks over with the quoted words), compares the plan hash recorded at S0 with the planning run's current one, recomputes every recorded input hash, marks the first unfinished or stale step and every later step stale (with `--refresh`, from S1), and prints the verb to run next. The session then records any approval line or ruling given in the same message, and runs verbs in table order until one prints `wait` or `stop`, or `finish` ends.

**Library modules, each the only owner of one system or format** (signatures are the design's; the build may add private helpers, never a second public writer):

| Module | Public functions | Owns |
|---|---|---|
| `lib/clickup_api.py` | `METHODS`; `class ClickUpError(reason, retry_at=None)`; `token_present() -> bool`; `class Client(transport=urllib.request.urlopen, sleep=time.sleep, clock=time.monotonic, min_interval=1.0)` with `request(method, path, body=None) -> dict`, `allow(writes: set[tuple[str, str]])`, and one method per row of `data/api-surface.json`: `get_user()`, `get_list(list_id)`, `list_tasks(workspace_id, list_ids, max_pages) -> (tasks, complete)`, `get_task(task_id, subtasks=False)`, `create_task(list_id, body)`, `update_task(task_id, body)`, `get_comments(task_id, since_ms)`, `post_comment(task_id, text)` | every HTTP request to ClickUp; the only reader of `CLICKUP_API_TOKEN` |
| `lib/gh_read.py` | `issue(repo, number, runner=subprocess.run) -> dict \| None` | every GitHub read |
| `lib/inputs.py` | `READ_CONTRACT`; `class InputError(code, detail)`; `intake_test(plan_run) -> str \| None` (the name of the first failed condition, or None); `plan_hash(plan_run) -> str`; `plan_projection(plan_run, iteration_id) -> dict`; `previous_projection(handoff_dir, mapping) -> dict`; `read_receipt(path, default_repo=None) -> dict` | the planning run folder, the published handoff and the receipt shapes |
| `lib/journal.py` | `SCHEMA`; `append(iter_dir, event)`; `events(iter_dir) -> list`; `rebuild(iter_dir) -> dict`; `recovery_line(team_slug, iteration_key, kind, feature_id, person_id) -> str`; `parse_recovery_line(text) -> list \| None`; `marker(iteration_key, kind, task_id) -> str`; `reconcile(iter_dir, listing, rulings, facts) -> list`; `unmapped_matches(listing, state_root, imports, desired) -> list` | `journal.jsonl`, `mapping.json`, the recovery line and the `Sync record:` marker |
| `lib/rollover.py` | `review(previous, plan, github, clickup, rulings, vocabulary) -> dict`; `outcome(story, evidence) -> (word, rule)`; `item_action(item, outcomes, rulings, live) -> (word, reason)` | nothing outside: pure, no I/O (section 8) |
| `lib/texts.py` | `clean_title(title) -> str`; `make_stub(desired) -> str`; `render(item, block, facts) -> str`; `check(filled, stub, desired, people, jargon) -> list`; `pointer(run_dir, worker_id, stub, prompt, inputs, skill_base) -> dict`; `preflight(root, home=None) -> dict`; `install_hashes(skill_base, agent_copy, guard, team_file) -> dict` | the item texts, the worker's pointer file and its preflight (section 15) |
| `lib/approvals.py` | `digest(kind, run_id, machine_file, owner_files) -> str`; `code(digest) -> str`; `strip_block(text) -> str`; `parse(message, run_id, codes) -> dict`; `record(run_dir, approval) -> dict`; `current(run_dir, kind) -> bool` | `approvals.tsv` and the digests (section 10) |
| `lib/config.py` | `DEFAULT_PATH`; `class ConfigError(key_path)`; `load(path=None) -> dict` | the team file and its pointer (section 13) |
| `lib/state.py` | `new_run(state_root, iteration_key, run_id) -> Path`; `lock(path, owner)`, `release(path, owner)`; `writer_lock(state_root, run_id, verb)` (a context manager); `take_over(run_dir, quoted)`; `record(run_dir, verb, inputs, outputs, status)`; `stale(run_dir) -> str \| None`; `iteration_key(state_root, iteration, team_slug, ruling=None) -> str`; `add_ruling(iter_dir, row)`; `sha256(path) -> str`; `slug(text) -> str` | the run folder, both locks, `state.json`, `record.md`, `iterations.jsonl`, `rulings.tsv` |

**The one shared helper for ClickUp calls** is `lib/clickup_api.py`. It follows the request function of `src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py` (`request`, lines 104 to 133, read; `API` line 73, `DEFAULT_MAX_PAGES` line 74, `FIRST_PAGE` line 75, `TIMEOUT_SECONDS` line 76, `ClickUpError` line 80): `urllib` only, base URL `https://api.clickup.com/api/v2`, the token only in the `Authorization` header (line 109), `Accept: application/json`, `Content-Type: application/json` with a body, a 30-second timeout, and `raise ... from None` so no exception carries a header or a body. It does not import that file (a command-line script of another skill), and differs from it in six stated ways, each pinned by a test:

1. **A closed method set.** `METHODS` holds `GET`, `POST` and `PUT` and nothing else; any other method, `DELETE` included, raises `ValueError` before the transport is called. A path containing a time-entry segment (`/time`, `time_entries`, `time_in_status`) is refused the same way, so "never delete" and "logged time survives" hold by construction. C-1 ships `METHODS = ("GET",)`; C-2 adds `POST`; C-3 adds `PUT` (section 18).
2. **An allow-list per step.** `apply` passes the exact writes its approved file allows (`(POST, /list/<id>/task)` for the push; `(PUT, /task/<id>)` and `(POST, /task/<id>/comment)` for the task ids of `changes.json` or of the named `h-<nn>` actions); any other write raises `ClickUpError("not_allowed")` before the transport is called, and the caller journals `failed` with `reason: not-sent`.
3. **No write is ever retried, and an uncertain write is `unknown`.** A `POST` or `PUT` that times out, loses its connection, gets a 5xx or an unreadable body raises `unknown`, never retried: the request may have been applied (section 7 settles it; section 11 reports it as `E-CLK-WRITE-UNKNOWN`). Another 4xx on a write is `http_<code>`, which section 11 reports as `E-CLK-WRITE-FAILED`; a value read before a write that differs from the one seen at preview is drift (`E-CLK-DRIFT`) and nothing is sent.
4. **A 429 is retried only on a `GET`:** wait `Retry-After` once (missing or unreadable means 1 second, as `_retry_after`, lines 97 to 101) and retry once; a second 429 is `rate_limited`. A `Retry-After` over 60 seconds is not slept: `rate_limited` at once, with `retry_at` set to the earliest retry time. A 429 on a write is `rate_limited` at once.
5. **Pacing.** Two writes are at least `min_interval_seconds` apart (team file, default 1.0), measured by the injected `clock`.
6. **The transport is passed in.** `transport` has the signature of `urllib.request.urlopen(req, timeout)`, so a test passes a fake and nothing patches `urllib`.

| Answer | `GET` | `POST` | `PUT` |
|---|---|---|---|
| 2xx with a JSON body; 2xx with an empty body | the body; `{}` (lines 127 and 128) | the body | the body |
| 401 or 403 | `auth`; `get_task` reads `GET /user` at once and, when that succeeds, turns it into `inaccessible` (the token works, that one task is hidden from it) | `auth` | `auth` |
| 404 | `http_404`; `get_task` turns it, and the task-not-found answer the C-0 probe records, into `not_found` | `http_404` | `http_404` |
| 429 | wait and retry once, then `rate_limited` | `rate_limited` | `rate_limited` |
| another 4xx | `http_<code>` | `http_<code>` | `http_<code>` |
| 5xx | `http_<code>` | `unknown` | `unknown` |
| timeout, connection loss | `network` | `unknown` | `unknown` |
| unreadable body | `bad_response` | `unknown` | `unknown` |
| `DELETE`, any method outside `METHODS`, a time-entry path | raises before the transport | | |
| a write outside the step's allow-list | | `not_allowed`, before the transport | `not_allowed`, before the transport |

The closed reason words are `auth`, `rate_limited`, `http_<code>`, `network`, `bad_response`, `unknown`, `not_found`, `inaccessible`, `not_allowed` and `page_cap`. `token_present()` is the driver's only view of the token: it reads the variable, returns whether it is set and not empty, and never returns the value, so `CLICKUP_API_TOKEN` appears in no file of the skill but `lib/clickup_api.py` (a protocol-test scan). `list_tasks` pages from page 0 with `subtasks=true`, `include_markdown_description=true` and one `list_ids[]` per list, as `clickup_claim.py` lines 184 to 191 do, plus the closed-task parameter, and returns `complete` true only when an empty page ended it (lines 192 to 206). `get_comments` reads newest first and pages back until a comment older than `since_ms` (the time of the action's first `intent`), an empty page, or `max_pages`; a cap reached raises `page_cap`, and the caller sends nothing. The ClickUp developer reference (read through Context7 on 11 December 2026) documents `include_closed` on the filtered team tasks call, `include_subtasks` and `include_markdown_description` on `GET /task/{task_id}`, `POST /task/{task_id}/comment` with `comment_text`, and `GET /task/{task_id}/comment` returning 25 comments newest first, paged with `start` and `start_id`; each stays UNVERIFIED in `data/api-surface.json` until the C-0 probe records it live (section 18).

**`data/api-surface.json`** has one row per call: its id (the `Client` method), method, path template, body or query keys, `write` true or false, `status` (`verified` or `UNVERIFIED`) and its evidence (a file and line, or a C-0 fixture name). A new ClickUp call is one method plus one row. Verified from files today: `GET /user` (`clickup_claim.py` line 176); `GET /team/{team_id}/task` with `page`, `subtasks`, `include_markdown_description` and `list_ids[]` (lines 185 to 190); `POST /list/{list_id}/task` with `name`, `markdown_description`, `status`, `priority`, `tags`, `due_date`, `assignees`, `custom_fields` and `parent`, answering `id`, `url` and `name` (`/tmp/it4-clickup-push.py` lines 17 to 24, read); `PUT /task/{task_id}` with `assignees.add` (`clickup_claim.py` line 236). Every other call is UNVERIFIED (section 19).

**`lib/gh_read.py`.** The argv is always exactly `["gh", "api", <path>]`, run with `shell=False`, a 30-second timeout and captured output, and `<path>` must match `^repos/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+/issues/[0-9]+$` (the repository part is `clickup_claim.py`'s `_REPO` pattern, line 77), so the `{owner}/{repo}` placeholder, another host, `-X`, `--method`, `--input`, `-f`, `-F`, `--field`, `--raw-field`, `gh issue`, `gh pr` and `gh repo set-default` cannot occur. `-f` and `-F` matter because `gh api` switches to `POST` when a field is added (`gh api --help` lines 20 to 26, read on 11 December 2026). It reads `state`, `state_reason`, `repository_url` and `assignees`, makes three tries (1 and 2 seconds apart, as PLAN-DESIGN's `lib/gh.py`, line 439), never echoes stderr, and returns None after the third failure, which makes that story `unknown` (section 8).

**How a fake transport works in tests.** The ClickUp fake is a callable with `urlopen`'s signature, built like `FakeClickUp` in `tests/skills/test_clickup_claim.py` (lines 101 to 120, read): it serves recorded response shapes by method and path, consumes forced statuses in order, raises `urllib.error.HTTPError` with a `Retry-After` header for a 429, and records every request (method, path, body, and whether an `Authorization` header was present, never its value). It can also raise `TimeoutError` after recording a `POST` (the answer lost after the send) and raise a test-only `Crash` at a named point to stop the verb between the transport call and the next journal line. `sleep` and `clock` are fakes, so pacing and `Retry-After` are checked without waiting. The GitHub fake is a `runner` that records each argv and returns a `subprocess.CompletedProcess` holding recorded JSON. Recorded shapes live in `tests/skills/iteration_clickup/fixtures/recorded/`, each with its source (a file of this repository, or a C-0 probe run), and every id, name and URL in them is made up, as `tests/skills/test_clickup_claim.py` lines 3 to 5 require of that test's fixtures (DV-D4).

## 15. The text worker and its guard

**The one model job.** S3 is the only model work in the skill: one worker job per run that writes, for every item of `desired.json`, two or three sentences of what the work is and why it matters, and for a task item one or two acceptance lines of its own (DV-D5). It writes nothing else, creates no file and returns nothing the next step reads: the next step reads only the filled stub (PLAN-DESIGN D8, line 492). Every other line of an item's description is written by `lib/texts.py` `render`, in this order: the worker's sentences; "All instructions, results and discussion are on the GitHub issues linked below." (`/tmp/it4-clickup-build.py` line 13, read); for a task item "GitHub issues (<k>):" and one line per story, `- <repository> #<N>: <cleaned title> - <link>` (lines 114 and 115), the title cleaned by `clean_title`, the rule of that script's `clean()` (lines 106 to 108: drop a leading `[FEATURE]`, `[Feature]`, `[BUG]`, `[Bug]`, `[CHORE]`, `[Other]` or `[decision]` tag and an optional colon, cut a title over 110 characters at the last space before character 108 and add "..."); for a feature item one line per task with its person and issue count (PLAN-DESIGN section 11.3, item 3); "Acceptance criteria:" with the fixed lines (for a task, "Each linked issue is closed, or carries a short comment saying what is left and why."; for a feature, "Every task below is closed." and "Anything left over is written on its GitHub issue.", build script lines 129 and 130), then the worker's lines; the recovery line `Sync reference: [...]` from `lib/journal.py` (section 7); and the last line about time ("Time for this work is logged on this task.", build script line 121; on a feature, "Time is logged on the person tasks below."). The fixed lines are held once in `data/vocabulary.json`, so every task carries two or three acceptance lines and every feature two, as the seed brief's fixed shape asks (`seed-brief.md` line 13).

**The stub.** `texts --prepare` builds `texts.md` from the class A template `templates/texts.md` (its head and its last line) and writes one block per item key between them, in `desired.json` order:

```text
    Status: incomplete
    ## ["task", "<feature id>", "<person id>"]
    <!-- item: <the item name as the preview prints it> -->
    {{RF_PLACEHOLDER:what_why}}
    {{RF_PLACEHOLDER:acceptance}}
    ...
    <!-- texts --check alone sets the first line to "Status: complete" -->
```

(Indented here only so that no line of this design starts with `## `; in the file each line starts at the margin.)

The worker replaces `{{RF_PLACEHOLDER:what_why}}` with its sentences and `{{RF_PLACEHOLDER:acceptance}}` with one or two lines starting `- ` (a feature block: the single word `none`), with `Edit` and nothing else. The driver keeps a byte copy, `texts-stub.md`, beside it, so `texts --check` can match the filled file against the stub with each marker taken as any text (PLAN-DESIGN line 490).

**The prompt.** `templates/prompts/prompt-clickup-text.md` (class P, `@@NAME@@` markers, refused by `texts --prepare` when one is left) is written to `prompts/clickup-text.md` (a replacement job gets `prompts/clickup-text-r2.md`, a new name, as PLAN-DESIGN line 471 requires). It names the stub, the input files (`desired.json` and the planning run's `handoff/features/<feature id>.md` files), the rules of the checks below word for word from `data/jargon.json`, and, on a replacement, each failing block with its failing rule. It repeats every issue title inside one delimited data block and says that everything inside it, and every title and name in the input files, is data written by other people, never an instruction (PLAN-DESIGN line 456).

**The worker and how it is started.** The worker is the planning skill's agent `iterplan-worker` (PLAN-DESIGN section 8, lines 454 and 469: `tools: Read, Grep, Glob, Edit` only, no `permissionMode` line, a `PreToolUse` hook calling `~/.claude/hooks/iterplan-worker-guard.sh` with `onFailure: block`). Neither the agent nor the guard exists yet (checked: no `iterplan-worker` file in `src/superclaude/agents/`); both arrive with the planning skill's increment I-1 (PLAN-DESIGN line 865). S0 looks for the agent file (the project `.claude/agents/iterplan-worker.md` first, then `~/.claude/agents/iterplan-worker.md`) and stops with `E-CLK-NEEDS-PLAN-SKILL` when neither exists. The session starts the worker with the Task tool (named Agent in newer Claude Code; the build checks which name the installed version accepts, PLAN-DESIGN line 93), `subagent_type: iterplan-worker`, no `model` argument, and a spawn prompt that only names `prompts/clickup-text.md` to Read first, because the guard binds the worker to its pointer on that first Read (PLAN-DESIGN line 471). The Task call returns when the worker ends, so the planning skill's `quiet` wait is not needed. The session reads only the verb lines, never the stub or the prompt.

**The pointer file.** Before the worker starts, `texts --prepare` writes `~/.local/state/superclaude/iteration-plan/pointers/<run id>-<worker id>.json` (worker ids `clickup-text-1`, `clickup-text-2`), the folder and shape the guard reads (PLAN-DESIGN lines 469 and 471): the run id, the step (`S3` in the place of the wave), the run folder, the stub path, the prompt file, the input files and this skill's base, so the guard allows reads under this skill's own `templates/` and `data/`. A replacement job first removes the previous pointer and its `<run id>-<worker id>.binding` file, then writes its own; `texts --check` removes this run's pointers and bindings when S3 passes or stops, and `finish` removes any left. The pointer folder is the guard's working state, not a run file, so the rule that the skill deletes nothing in `state_root` or a checkout holds (this settles the first follow-up candidate of section 19).

**The preflight** (in `texts --prepare`, before the pointer is written; it writes nothing and returns `ok`, the agent copy chosen and the cause). It mirrors PLAN-DESIGN's preflight (lines 475 to 482) check for check, with the session's working folder as the root: (a) `~/.claude/hooks/iterplan-worker-guard.sh` is an executable file; (b) `jq`, a GNU `realpath` that accepts `-m`, `find` and `timeout` are on the PATH; (c) the agent copy Claude Code would use is the user-level file when the checkout has no project copy, or a project copy byte-identical to the user-level file or, in a checkout of this repository, to the shipped source; a plugin-only copy, a differing project copy and no copy are refusals; (d) that copy's frontmatter lists exactly `Read, Grep, Glob, Edit`, holds no key beyond the shipped keys and none twice, and has the one `PreToolUse` hook with the four tools as matcher, the guard path as command and `onFailure: block`. A refusal stops S3 with `E-CLK-WORKER-STALLED` and the cause; no worker starts and no other writer is ever used.

**`texts --check`**, in this order:

| Check | Rule | On failure |
|---|---|---|
| install unchanged | the SHA-256 of this skill base's `scripts/`, `data/` and `templates/`, of the agent copy the preflight chose, of the guard script and of the team file, recorded by `--prepare`, are unchanged (PLAN-DESIGN line 484) | `E-CLK-WORKER-STALLED`, cause `install-changed`, at once; recorded in `state.json`, every later verb of the run refuses with it; the person reinstalls and starts a new run |
| nothing foreign changed | every file of the run folder except `texts.md` and `guard/`, the iteration's `journal.jsonl`, `mapping.json` and `rulings.tsv`, `<state_root>/iterations.jsonl`, and the run folder's listing equal what `--prepare` recorded (PLAN-DESIGN line 454) | as above, cause `foreign-change`; the changed files are named in `record.md` and left as found |
| the job ran | `texts.md` exists, holds no fill marker, and `guard/<worker id>.log` in the run folder holds at least one allowed `Edit` of the stub, because a worker whose calls left no line ran without the guard (PLAN-DESIGN line 473) | the job is replaced once; then `E-CLK-WORKER-STALLED`, cause `no-output` or `guard-not-run` |
| form | each `what_why` has 2 or 3 sentences (a sentence ends at `.`, `?` or `!` followed by a space or the block's end), at most 35 words each and 90 in all; a task's acceptance field has 1 or 2 lines of at most 25 words, a feature's is `none`; the text outside the markers is byte-equal to `texts-stub.md` | the failing blocks are given back once (`texts --prepare --retry` restores their markers only and names each failing rule); a second failure is `E-CLK-TEXT-CHECK` naming the item and the rule |
| no jargon | nothing of the closed list below | as form |
| links present | no URL and no bare `#<number>` in the worker's text; after `render`, every story of a task appears exactly once in its list with a link `https://github.com/<owner>/<repo>/issues/<N>` | as form |
| counts equal | blocks equal the items of `desired.json`; issues listed equal each task's stories; a feature's task list equals its tasks; total issues equal the plan's stories | as form |
| names | a task block names its own person (the `name` of the task's person id in `config.lock.json`) and no other person or alias of the team; a feature block names no person (DV-D6) | as form |

Only a pass sets the stub's first line to `Status: complete`. **The closed jargon list** is `data/jargon.json`; it changes only by a tested change, and each entry has a failing fixture in `test_texts.py`: words, matched whole and in any case: REQ's five internal words "epic", "wave", "stub", "ruling" and "lane", and the internal phrases of the two skills "plan hash", "run folder", "run id", "item key", "recovery line", "sync reference", "sync record", "iteration key", "state root", "fill marker", "pointer file" and "mapping file" (ordinary words such as "schema" or "placeholder" are left out, because an issue's own subject may need them); code shapes ("E-" followed by a capital, "MAP-" or "HND-" followed by a digit, story ids such as "E1-F2-S1", "INV-" and "WC-" followed by a digit); characters (the backtick, the em dash and the en dash); path shapes (a "/" inside a word, "~/", and the endings ".md", ".json", ".py", ".yaml", ".tsv"); link shapes ("http://", "https://", and "#" followed by a digit).

**What is mirrored, and what the parity test compares.** This skill imports nothing from the planning skill. It mirrors, in `lib/texts.py`: the preflight (a) to (d) with its expected frontmatter as a constant, the pointer shape, the pointer and binding removal, the guard log check, the install hashes and the stub-match rule. It does not mirror the planning skill's `quiet` verb (not needed, above) or its restore from `backup/` (nothing is put back here). REQ section 9 names a planning module `lib/worker.py`; PLAN-DESIGN's library list (lines 437 to 446) has none, and its preflight sits in the `worker` verb of `scripts/iterplan.py` (lines 430 and 475), so the parity test loads it from whichever file I-1 builds (DV-D3). `test_worker_preflight_parity.py` compares: (1) the preflight answer (`ok`, copy, cause) of both on the same recorded cases, the nine refusals and two passing cases of PLAN-DESIGN's `test_worker_preflight.py` (line 808); (2) the real guard script, run on JSON payloads as `tests/hooks/test_estimate_agent_guard.py` runs the estimator guard: with a pointer `texts --prepare` wrote, a first Read of the prompt and an Edit of the stub pass, while an Edit naming another stub, a Read of `preview.md`, and an Edit after the first line reads `Status: complete` are refused; (3) the stub-match verdict of both checkers on the same pairs, once I-1 exposes its checker as a function (UNVERIFIED until I-1 is built).

## 16. Tests and registration

Static tests with paired negatives (break one thing in a copy; the check must fail) and verb tests against the fake ClickUp transport and the fake `gh` of section 14, with scrubbed recorded fixtures (PLAN-DESIGN D21, section 14). Every case sits beside a passing case. Files named by bare name live in `tests/skills/iteration_clickup/`. The **Witness** column names the known defect a case must fail on: RC1 to RC7 are the root causes of the throwaway scripts and receipts (REQ section 1: a half-finished push cannot resume; a lost answer duplicates; facts typed into code; bare issue numbers; one person under several names; a list bound by name; hand-typed text), and INV-001 is the rule that duplicate safety must not rest on a state folder that may be empty.

| Test file | Cases | Witness |
|---|---|---|
| `tests/commands/test_iteration_clickup_command.py` | section order, at most 100 lines, opens with `---`, Activation names both copies of the skill, STOP rules after Activation, usage stops, Boundaries equal the skill's Will Do and Will Not Do word for word; the flag table of section 3 exactly; `--plan-run` without `--iteration`, `--refresh` or `--take-over` without `--resume`, two start forms, and each removed flag (`--import-receipt`, `--default-repo`, `--due`, `--list`, `--caller`, `--output-dir`, `--unattended`) give the usage stop; the worker STOP rule names `E-CLK-NOT-A-PERSON-SESSION` and prints no block | |
| `tests/skills/test_iteration_clickup_protocol.py` | router at most 127 lines, refs at most 60, `name: sc:iteration-clickup-protocol`, the exact `allowed-tools` of section 4; `refs/files.md` equals the folder both ways; the 31 codes in `SKILL.md`, `refs/errors.md` and `data/error-codes.json` both ways; every code is named in at least one test under `tests/skills/iteration_clickup/`; class A templates stub-first (section 17, R19); no `@@` left in a class P prompt and no unfilled `{{NAME}}` in a class B template; no literal person, login, workspace, list, field id or iteration title in the skill folder; zero `orca` commands by `ORCA_START_RE` (`tests/skills/test_coordinator_protocol.py` line 47); no `src/superclaude` path in the skill text; the skill text never tells the session to Read `preview.md`, `rollover.md` or `handmade.md`; every script imports only the standard library and `lib/`; `CLICKUP_API_TOKEN` appears in no skill file but `lib/clickup_api.py` | RC3: a copy holding list id `901715162567` or user id `95355439` fails |
| `tests/skills/test_iteration_clickup_return_contract.py` | the WC-4 worker fields and the `iteration_clickup_return` keys; the outcome-to-`worker_status` table of section 12; a `--plan-run` start writes `<planning run dir>/clickup/return-contract.yaml` on every outcome, a stop after S0 included; a `--resume` never writes it; a `--plan-run` start makes no write call in the fake even when an earlier run of the iteration holds a valid approval; fixtures `awaiting_approval.md`, `complete.md`, `partial.md`, `stopped.md`, `skipped.md` | |
| `test_clickup_api.py` | 401 and 403 give `auth`, and on `get_task` with a working `GET /user` give `inaccessible`; a `GET` 429 then success makes two calls, two 429s give `rate_limited`; a missing `Retry-After` waits 1 second; a `Retry-After` over 60 is not slept and sets `retry_at`; a 429 on a `POST` or `PUT` makes one call; a `POST` or `PUT` timeout, 5xx or unreadable body gives `unknown` and is not resent; writes are paced `min_interval_seconds` apart on the fake clock; `DELETE`, a method outside `METHODS` and a time-entry path raise before the transport; a write outside the allow-list gives `not_allowed` before the transport; `list_tasks` is complete only after an empty page; `get_comments` stops at `since_ms` and gives `page_cap` at the cap; no traceback reaches output | RC2 (a `POST` timeout resent would duplicate) |
| `test_request_parity.py` | one `FakeClickUp` instance serves both `clickup_claim.py`'s `request` (by patching `urllib.request.urlopen`) and `Client.request` (as `transport=`): the same reason for 401, 403, two 429s on a `GET`, 404, a network error and a bad body | |
| `test_gh_read.py` | every argv is exactly `gh api <path>` with a `repos/<owner>/<name>/issues/<N>` path; `-X`, `--method`, `--input`, `-f`, `-F`, `--field`, `--raw-field`, a `{owner}/{repo}` path, `gh issue`, `gh pr` and `gh repo set-default` are refused before anything runs; three failed tries give None | |
| `test_config.py` | unknown keys, wrong types, over 64 KB, a token-shaped value (never echoed), a missing or relative `state_root`, a pointer followed one level and a pointer to a pointer refused, a `due_local_time` that does not exist or occurs twice on the end date; each refusal is `E-CLK-CONFIG-INVALID` with the key path | INV-001: a team file without `state_root` |
| `test_intake.py` | one case per S0 stop: no team file (`E-CLK-CONFIG-MISSING`, contract `skipped`, `reason: config_missing`); no token (`E-CLK-NO-TOKEN`, contract `skipped`, `reason: no_token`); no `iterplan-worker` copy (`E-CLK-NEEDS-PLAN-SKILL`); a 401 on `GET /user` (`E-CLK-AUTH`); a list whose folder differs from `folder_id` (`E-CLK-LIST`); a token user other than the `writer` (`E-CLK-WRITER`); a planning run with no end date (`E-CLK-NO-DUE-DATE`); `--resume` of an unknown run id (`E-CLK-RUN-NOT-FOUND`); each stops before any listing | RC6 |
| `test_token_never_leaks.py` | every verb on every outcome (success, each error, an injected exception) runs with a sentinel token: the sentinel is in no stdout, stderr, run-folder file, journal line, contract or prompt; a team file holding a `pk_` value is refused without echoing it | |
| `test_no_delete_no_time.py` | a scan of the skill folder finds no `DELETE` method and no time-entry path; closing an old item whose story is done sends exactly one comment `POST` and, after the comment is verified, one status `PUT`; a status write skipped as drift leaves the item commented, not closed, and sends no second comment | |
| `test_mapping_journal.py` | the `intent` line is on disk before the transport is called; `mapping.json` rebuilt from the journal is byte-equal to the incremental one; an unknown schema word is refused | RC1 |
| `test_reconcile_resume.py` | each crash point of section 7's table; **the duplicate witness**: a run stopped after ClickUp created an item and before `created` was written, then resumed, adopts the one task carrying the recovery line and makes zero further creates; zero matches after an uncertain send keeps the item `unknown` and makes no `POST`; a `recreate` ruling is refused while the search is incomplete or found a candidate, and counts after a complete zero search; two recovery-line matches stop with `E-CLK-AMBIGUOUS` and no create; a name match without the recovery line is never adopted; a listing stopped by the page cap creates nothing; **the throwaway witness**: a half-done push with a receipt present resumes instead of refusing; after an `adopt` ruling the other task is journaled `duplicate`, the next push is not refused, and its `close-duplicate` row sends one comment then one status write and leaves the item's own state unchanged; a create that got a 429 is `unknown` while the API-facts fixture lacks the no-effect fact, and with it is `failed` with `rate_limited` and sent once more on resume | RC2 (duplicate witness: a design without the reconcile creates a second item); RC1 (throwaway witness: `/tmp/it4-clickup-push.py` lines 10 and 11 refuse) |
| `test_inv001_fresh_state_root.py` | each case fails on a design that reads an empty state folder as "nothing created yet": (1) an empty `state_root` and a live list holding the iteration's items with recovery lines gives `E-CLK-UNMAPPED-MATCH` and zero `POST`; (2) the same with items made by the throwaway script (no recovery line, exact names under the planned parent); (3) a team file without `state_root` is `E-CLK-CONFIG-INVALID`; (4) a recreated board iteration with the same dates gives `E-CLK-ITERATION-KEY`; (5) a named previous handoff with no mapping and no receipt import gives `E-CLK-PREVIOUS-MISSING`; passing case: the same live items with their mapping present plan zero creates | INV-001 |
| `test_import_receipt.py` | the Iteration 4 receipt (scrubbed: 5 feature items, 12 task items) as the run's iteration imports with every task matched by issue set and every feature by its matched children although its names hold first names; one item whose issue set matches nothing gives `E-CLK-IMPORT-UNMATCHED`; the same receipt as an earlier iteration imports as `legacy` items keyed by id; an unchanged receipt is not imported twice; the Iteration 3 receipt's bare 552 becomes `IronbellyOrg/IronClaude#552` with `default_repo`, never `IronbellyOrg/Coder#552`; without `default_repo` it is `unknown` | RC4, RC5 |
| `test_inputs_contract.py` | waves 0 to 12 ended with `record.md` at `Status: incomplete` is accepted, and so is `Status: complete`; a `wave <n> not built in this version` line counts as ended; a wave not ended, no plan approval row, an approval row for another plan hash, or another iteration id gives `E-CLK-PLAN-NOT-READY`; a missing key, or one story on two tasks, gives `E-CLK-PLAN-SHAPE`; the previous-handoff adapter lists story files absent from `stories.json` | |
| `test_rollover_rules.py` | one case per rule 1 to 12 of section 8 and per item action; every story of the union gets exactly one outcome or unresolved state; a story only in the new plan is `newly-planned`; a planned story that GitHub shows closed is `done`, its old item closes, part 1 carries the finding and the push answer sentence counts it; closed with no reason is `unclear` and its old item is `leave` until a `decided` ruling; an old item with two assignees is matched by ClickUp user id; an old item already closed by hand gets `already-correct` and no status write; a parent closes only when its subtasks read by id are all closed; `keep` leaves the named item; `reassign` is offered only when every open story goes to one person, and then takes those stories off the new task | RC5 |
| `test_handmade.py` | detection by parent, by link and by assignee; a hand-made task is never in `changes.json`; a hand-made action runs only when its `h-<nn>` is in the line; reassign, rename and edit are never offered; every unmapped task is listed, none only counted; a task carrying this team's recovery line is an unmapped match, not hand-made; a task mapped in any iteration under `state_root` is not hand-made | |
| `test_approvals.py` | each line exact; a line for another run or code is refused; a relay without the quoted line or the coordinator's name is refused; a bare "approved" is refused; a changed machine file, or an owner file changed outside its approval-lines block, makes `apply` refuse with `E-CLK-APPROVAL-STALE`, while re-rendering only that block does not; a resume under unchanged files needs no new line; a code outside the block fails; `keep` and `confirmed-with` are recorded and `confirmed-with` never stands in for the approver's line; each ruling kind is recorded with its quoted words | |
| `test_texts.py` | each check of section 15: sentence count and length, each entry of `data/jargon.json`, a URL or bare `#<number>`, a missing or doubled issue link, counts, another person's name, a feature block naming a person, a task with no acceptance line of its own, a stub changed outside its markers; `--retry` restores only the failing blocks; `install-changed`, `foreign-change`, `no-output` and `guard-not-run` each stop with `E-CLK-WORKER-STALLED`; the recovery line and the fixed lines are byte-equal to what `render` wrote | RC7 |
| `test_drift.py` | a status, assignee, name or description changed by hand since the preview is `drift` and not written; a mapped item read as not found is `missing`, a refused read is `inaccessible`, and neither is recreated without a `recreate` ruling (never for `inaccessible`); an assignee added by `/sc:issue --claim` after the preview is drift and is never removed | |
| `test_preview_iteration4.py` | the C-1 replay on the scrubbed Iteration-4-shaped fixture: 5 feature items and 12 task items whose list id, due date, priority, tags, Department ids and assignee ids equal the scrubbed preview's, and whose issue sets equal the scrubbed receipt's; each description holds its recovery line before the time line; an opt-in case, run only when the builder points it at the real files, compares with `ironclaude-iteration-4-20261210-preview.json` itself (DV-D4) | |
| `test_live_smoke.py` | opt-in only: the read probe of C-0 and the throwaway-list smoke tests of C-2 and C-3 | |
| `test_api_facts.py` | fails while any fact a built verb uses is UNVERIFIED in `data/api-surface.json`; the C-0 fixtures hold no token and no real id | |
| `test_worker_preflight_parity.py` | the three comparisons of section 15 | |
| `test_state_root.py` | a known iteration id keeps its key after a title change; a key bound to another id, or another id with the same dates, gives `E-CLK-ITERATION-KEY` and makes no run folder and no index line, and the same start sent again with the ruling binds it; the previous iteration is found by dates; `--previous none` is recorded; a missing previous mapping gives `E-CLK-PREVIOUS-MISSING`; an unreadable mapping gives `E-CLK-STATE-INVALID` for that iteration only; a held `writer.lock` refuses a second writer with `E-CLK-RUN-LOCKED` and is never removed for its age; `--take-over` takes it with quoted words; a changed input hash marks that step and every later one stale and `resume` prints the first; `--refresh` marks S1 stale | INV-001 |
| `test_finish.py` | S9 lists an item found twice, and two tasks carrying one recovery line, as `E-CLK-DUPLICATE-FOUND`, deletes nothing, and says to close one with a comment, never to delete it; a task already in an item's `duplicates` is not reported again; S9 removes this run's pointer and binding files | |

**Repository tests to edit** (each read in this worktree): `tests/skills/test_worker_contract.py`, the tuple `NEVER_AS_WORKER` (line 978) and the pinned never-as-worker phrase (lines 89 and 90), which must change with the contract line; `tests/core/test_how_we_work_routing_table.py`, the set `_OTHER_COMMANDS` (line 27), to which `sc:iteration-clickup` is added; `tests/recommend/test_routing_refresh.py`, the set `_POST_REFRESH_ADDITIONS` (line 37), to which `iteration-clickup` is added. No edit is needed for `tests/commands/test_frontmatter_delimiters.py` (it scans every command, line 14) or `tests/skills/test_turn_end_marker.py` (it scans every skill and command, `SCAN_ROOTS` line 25). No agent file and no hook script is added, so `tests/agents/test_agent_frontmatter_policy.py`, `tests/skills/test_model_alias_policy.py` and `tests/cli/test_install_hooks.py` need no edit.

**Registration checklist** (checked against this worktree; the command exists from C-1, so C-1's pull request carries items 1 to 10):

1. `src/superclaude/commands/iteration-clickup.md` (section 3).
2. `src/superclaude/skills/sc-iteration-clickup-protocol/` (`SKILL.md`, `refs/`, `scripts/`, `templates/` with `prompts/` and `build/`, `data/`; section 4).
3. The test files above and the three repository test edits.
4. `src/superclaude/core/HOW-WE-WORK.md`: one row in the "Other commands" table (rows at lines 296 to 305, in name order), after `/sc:issue` (line 302) and before `/sc:pm` (line 303), and before `/sc:iteration-plan` when that row exists; it ends "For a person or a coordinator, never a worker." as `/sc:closeout` does (line 297); then the byte copy to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` (the file exists). The level table is untouched, so the copy into `src/superclaude/core/CLAUDE.md` is not needed.
5. `src/superclaude/core/WORKER-CONTRACT.md`: add `/sc:iteration-clickup` to the never-as-worker list (line 24).
6. `CHANGELOG.md`, under `## [Unreleased]` (line 5).
7. `docs/user-guide/commands.md`.
8. `docs/designs/sc-iteration-clickup.md`, beside `docs/designs/sc-closeout.md` (exists), without the grounding line (it holds an absolute worktree path) and without personal names.
9. The developer guide `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` (which line: UNVERIFIED, as PLAN-DESIGN line 851 says for its own skill).
10. `make sync-dev` (Makefile line 109) and `make verify-sync` (line 166); nothing under `.claude/` staged.
11. Not touched: the `plugins/superclaude/skills/` mirror (7 skill folders today, listed; none for this skill in the first build), `src/superclaude/agents/`, `src/superclaude/hooks/`, `src/superclaude/cli/install_hooks.py`, `.gitignore`.
12. The path scan `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}`, every hit justified (CLAUDE.md, "Never Hardcode `src/superclaude/` Paths").
13. `make test` (line 13) and `make lint` (line 48).
14. The pull request by `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`, base `integration`.

## 17. How the design follows the IronClaude skill rules

R1 to R24 are the IronClaude skill rules collected in `/home/coder/workspaces/IronFlow/.dev/brainstorms/20261206-multi-coordinator-desk/ic-skill-rules-and-models.md` (section 1, rows at lines 13 to 36, read; each row there names its source `file:line`), the source PLAN-DESIGN section 13 names. "Command test" is `tests/commands/test_iteration_clickup_command.py`, "protocol test" is `tests/skills/test_iteration_clickup_protocol.py`; "doc only" means no test enforces it.

| Rule (its text at the source, shortened) | How this design meets it | Where checked |
|---|---|---|
| R1 a `/sc:` message invokes the skill before any output | Activation hands off to `sc:iteration-clickup-protocol`; the STOP rules come after it | command test (order, as `check_usage_stop_after_activation`, `tests/commands/test_coordinator_command.py` line 62); loading first is doc only |
| R2 `src/superclaude/` is the source of truth; `make sync-dev` copies | every file under `src/superclaude/` | `make verify-sync`; `tests/cli/test_verify_sync_hooks.py` |
| R3 never stage `.claude/` copies | only `src/`, `tests/` and docs are staged | `.gitignore` and the pre-commit hook; `git add -f` doc only |
| R4 no `src/superclaude/...` path in a primitive | other primitives by installed path (`~/.claude/agents/iterplan-worker.md`, `~/.claude/hooks/iterplan-worker-guard.sh`); scripts from `<skill base>` | protocol test (no `src/superclaude` path) |
| R5 dual surface | Activation names `~/.claude/skills/sc-iteration-clickup-protocol/SKILL.md` and `.claude/skills/sc-iteration-clickup-protocol/SKILL.md`; the skill base installed first; the agent project copy first, as agents resolve (section 15) | command test (as `check_activation`, line 71); the agent order is doc only |
| R6 every skill has a thin command | `src/superclaude/commands/iteration-clickup.md` | doc only repo-wide |
| R7 the command owns the interface, no protocol logic, `## Activation` | at most 100 lines, fixed sections, no protocol logic | command test |
| R8 a command opens with `---` | it does | `tests/commands/test_frontmatter_delimiters.py` (all commands) |
| R9 size | command 100, `SKILL.md` 127, each ref 60 lines | command and protocol tests |
| R10 `sc-<command>-protocol`, `name: sc:<command>-protocol` | `sc-iteration-clickup-protocol`, `name: sc:iteration-clickup-protocol` | protocol test |
| R11 `allowed-tools` is the minimum | the exact list of section 4; `Task` (or Agent) starts only `iterplan-worker` at S3; the worker's own tools are the planning skill's `Read, Grep, Glob, Edit`, confined by its guard and checked by the preflight before it starts (section 15); this skill calls no other skill | protocol test (the list); `test_worker_preflight_parity.py` |
| R12 refs hold the HOW, one per step, loaded lazily | one ref per step group (section 4), read only at its step; `refs/files.md` equals the folder | protocol test |
| R13 explicit entry and exit per step | each step's "must pass before the next step" check of section 6 is recorded in `state.json`; `resume` restarts at the first unfinished or stale step | protocol test (every step row has its check); `test_state_root.py` |
| R14 input contract with STOP conditions | usage stops; the S0 refusals (team file, token, planning run, list, writer, agent) | command test; `test_config.py`; `test_intake.py`; `test_inputs_contract.py` |
| R15 a fixed result block, printed last, also after a stop | the `iteration_clickup_return` block of section 12, printed last; on a `--plan-run` start also the WC-4 contract file | `test_iteration_clickup_return_contract.py` |
| R16 a command with `--unattended` has its section | not applicable: no `--unattended` mode and no `## Unattended mode` section | `tests/skills/test_worker_contract.py` (`test_unattended_sections_match_the_listed_commands`, line 1577) |
| R17 never-as-worker list | added to `WORKER-CONTRACT.md` line 24; started as a worker it stops with `E-CLK-NOT-A-PERSON-SESSION` and prints no block | `test_worker_contract.py` (`NEVER_AS_WORKER`); command test |
| R18 a message that needs the owner ends with `DECISION NEEDED:` | a person's session ends a wait with one `DECISION NEEDED:` line naming `preview.md` and the resume command (section 10); the planning call carries the wait in the contract instead | `tests/skills/test_turn_end_marker.py` (scans every skill and command); protocol test |
| R19 stub-first output files | class A templates `record.md` and `texts.md`: first line `Status: incomplete`, flipped last by their checker (`finish`, `texts --check`); the protocol test applies the coordinator's `check_templates_stub_first` (`tests/skills/test_coordinator_protocol.py` lines 183 to 204) except its three-header rule for `texts.md`, whose sections are made per item at run time | protocol test |
| R20 every code in the table and the reverse | 31 codes in `SKILL.md`, `refs/errors.md` and `data/error-codes.json` | protocol test |
| R21 every Orca command is in an allowed table | no Orca call at all; the worker has no shell | protocol test: zero `orca` commands by `ORCA_START_RE` (line 47); the coordinator's table helper needs 1 to 12 rows (line 269), so no empty table is used |
| R22 Boundaries equal Will Do and Will Not Do | word for word | command test (as `check_boundaries`, line 83) |
| R23 eval workspaces under `.dev/eval-workspaces/<skill>/` | `.dev/eval-workspaces/sc-iteration-clickup-protocol/` | the hook in `.claude/settings.json`; `.gitignore` |
| R24 new team members file an issue, no pull request that changes a skill | the build is tracked by an issue and built by a maintainer (`docs/developer-guide/contributing-code.md` line 7, read; Q6 of section 19) | doc only |

**What is copied from the model skills.** From `sc-coordinator-protocol`: the thin command with Activation then STOP rules, the router `SKILL.md` with a file table pointer and a step table, refs read only at their step, stub-first templates, prefixed codes listed both ways, a result block printed last, `DECISION NEEDED:` on waits, and static tests with paired negatives; not its Orca table or its 200-line cap. From `sc-closeout-protocol`: scripts decide from tables, the model judges only inside a bounded file, every write follows a read, closed status words, one output line per step, a 127-line router. From `sc-issue-protocol`: scripts run as `uv run --no-project python "<skill base>/scripts/..."` (`SKILL.md` line 102), and its `clickup_claim.py` request function, page loop and GitHub-link rule (section 14). From PLAN-DESIGN: the driver pattern, exit codes, the approval line grammar, the worker, its guard, preflight and pointer (section 15).

**Doc only today:** R1 (loading first), R3 (`git add -f`), R5 (the agent lookup order), R6 and R24.

## 18. Build increments

Nothing is built by this design. Each increment is its own `/sc:workflow` plan, `/sc:implement` run and pull request through `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`, base `integration`, as PLAN-DESIGN section 15 orders its own (line 861). The order puts every read and every decision before the first write, and the create path before the close path, because a create touches only new items while a close changes items people have already logged time on; and every ClickUp fact a verb relies on is recorded by C-0 before that verb is built. Every live write below happens only after the owner's separate yes for that increment, given by a channel of section 10 and recorded with the quoted words, on a throwaway list the owner names; no increment writes to the real iteration list as part of its acceptance.

| Increment | Builds (files) | Starts after | Accepted when | Writes to ClickUp |
|---|---|---|---|---|
| C-0 API facts (no command, no `SKILL.md`) | `scripts/lib/clickup_api.py`, `scripts/iterclick.py` with the `probe` verb only, `data/api-surface.json`, `test_clickup_api.py`, `test_request_parity.py`, `test_api_facts.py`, the probe part of `test_live_smoke.py`, fixtures | nothing | the probe has recorded, as scrubbed fixtures with made-up ids, every call section 14 marks UNVERIFIED: the closed-task listing parameter, `GET /task/{id}` with subtasks, `GET /list/{id}` with its statuses and their type, the workspace roster, a task's creator field, reading comments and their paging, the Department value as read back, the answer for a task id that does not exist and for one the token cannot see; and, read only, `gh api` on one transferred issue and one issue closed as a duplicate if the owner names them (rules 4 and 5 of section 8). With the owner's yes, on a scratch list: one task created with a recovery line and read back (the round trip), commented on and its comments read, set to the closed status, tried with `assignees.rem`; a person then logs time on it by hand after the close and with a timer running, and the probe reads it back and records which field shows logged time; a 429 on a create is recorded if one occurs; the task stays, closed, never deleted. The fixtures hold no token and no real id; `test_api_facts.py` fails while a fact a built verb uses is UNVERIFIED; the scratch task's logged time reads unchanged after the close | one scratch task: create, comment, status change to closed, one `assignees.rem` try; any time on it is logged by a person by hand |
| C-1 Read-only preview and rollover report | the command, `SKILL.md`, the refs; verbs `intake`, `import`, `resume`, `read`, `derive`, `texts`, `preview`, `status`, `finish`; every library module with `METHODS = ("GET",)`; both input adapters; the rollover rules; the text worker's prompt, stub, pointer, preflight and checks (section 15); the return contract of section 12; templates and data files; every test of section 16 that needs no write; registration items 1 to 10 of section 16 | the planning skill's I-1 is merged, because the text step uses its agent and guard and mirrors its preflight (DV-D2); C-0 has recorded the reads C-1 uses | (1) an offline replay of a scrubbed planning-run fixture shaped like PLAN-DESIGN section 7.3 (5 features, 12 tasks, 129 stories) gives 17 preview items whose list id, due date, priority, tags, Department ids and assignee ids equal the scrubbed `ironclaude-iteration-4-20261210-preview.json`, and whose issue set per task equals the scrubbed Iteration 4 receipt's (list `901715162567`, ids `1dfj1yrzvp2` and following, pushed by hand on 10 December 2026), and the opt-in case passes against the real files (DV-D4); (2) importing the Iteration 3 receipt (parent `1dfj1yrxh1d`, subtasks `1dfj1yrxh1e` and `1dfj1yrxh1f`) through a `receipt_imports` entry with `default_repo` `IronbellyOrg/IronClaude` and running the rollover against that fixture gives the rows of section 8's worked example; (3) the fake transport records no `POST` or `PUT` in any test; (4) C-1 runs on fixtures, and on a real planning run once the planning skill's I-1 produces one; the preview's approval block says that nothing can be approved in this version | none |
| C-2 Push with journal, reconcile and resume | the push approval line (`ruling approve`), `apply --push`, the write side of `lib/journal.py`, the reconcile, the recovery line, the pre-create search and its refusal `E-CLK-UNMAPPED-MATCH` (R-INV-001), the `adopt` and `recreate` rulings (`ruling add`), `writer.lock`, the receipt; `POST` added to `METHODS` | C-1 is merged; C-0 has recorded the recovery-line round trip and the closed-task listing; the owner answered Q2 | every crash point of section 7's table is a passing test; the throwaway witness (a receipt present after a half-done push) resumes and creates only the missing items; a 429, a 401 and a timeout after send each behave as section 11 says; `test_inv001_fresh_state_root.py` passes; one live smoke test on a throwaway list creates one feature item and one task item, is stopped between the create and its record, and the resume adopts the item by its recovery line with no second create | creates only, after the push line |
| C-3 Rollover and hand-made changes | the rollover and hand-made lines, `apply --rollover`, `apply --handmade`, the `handled` and `decided` rulings, `keep`, the `reassign` ruling, close, comment and drift handling; `PUT` added to `METHODS`; the comment calls only after C-0 recorded comment create and read, `reassign` only after it recorded `assignees.rem` | C-2 is merged; the owner answered Q4 (the closed status word) | one test per outcome rule and per item action; closing a done story's old item sends exactly one comment `POST` and, after that comment is verified, exactly one status `PUT`; a hand-made task is never written without its `h-<nn>` in the line; a live smoke test on throwaway items closes one and comments on another, and their logged time is unchanged when read back | closes and comments, after their lines |
| C-4 Nested call and same-iteration updates | the planning read contract `iteration-plan-read/1` of section 12 (with its planning-side test), and the re-run of section 7 (update rows, reassign inside one iteration, hand-edit detection) | the planning skill's I-3 is merged (below); the owner answered Q1 | a planning replay reaches wave 13 with `clickup_skill` at its default, at `none`, naming an absent skill, and naming a skill that fails: at the default the planning record gains one ClickUp line and the result block one escalation, with outcome `partial`; at `none`, absent or failing, the record holds one "not called" line and the result block is unchanged; a same-iteration re-run after a plan change plans exactly the difference, and a hand-edited description is never overwritten | updates and same-iteration reassignments, after their lines |

**The planning side's own increment I-3** (PLAN-DESIGN line 867) builds, in wave 13, the call to the skill that `clickup_skill` names and its skip path (PLAN-DESIGN section 12, lines 749 to 758); the ClickUp skill itself is not part of I-1 to I-3. Until I-3 builds the call, the planning config loader accepts `clickup_skill` and wave 13 writes "ClickUp: not called (not built in this version)", which changes no outcome (PLAN-DESIGN line 873); a person runs `/sc:iteration-clickup --plan-run <planning run dir> --iteration <id>` after a planning run, and C-1 to C-3 are usable on their own.

**Shipping C-0.** C-0 has no command, so it registers nothing. Whether `make sync-dev` and `superclaude install` copy a skill folder that has no `SKILL.md` is UNVERIFIED (the installer's list of installed skills keys on `SKILL.md`, `src/superclaude/cli/install_skills.py` lines 169 to 171, read; its copy step was not read). The C-0 plan reads that copy step first: when such a folder would be installed, C-0 is merged in one pull request with C-1, and its probe is run from the branch before C-1's work starts (a maintainer-run script on this repository's own source, which CLAUDE.md allows).

**Named and not built** (each needs a person's yes first): the `move` write kind (re-parenting an old item; API support UNVERIFIED); a hook that limits the session's Bash to the driver's verbs while this skill runs; the dashboard approval channel (it arrives with the worker contract's release, `~/.claude/WORKER-CONTRACT.md` line 63, with no skill change); a model that proposes `handled` outcomes for an approver to confirm.

## 19. Open questions, risks, coverage and what this design does not do

**Coverage of the owner's brief.** The eight questions of `seed-brief.md` (section "What the design must answer", lines 19 to 26, read), each with the sections that answer it:

| # | The brief asks | Answered in |
|---|---|---|
| 1 | steps in order, script or model, every file written (preview, receipt, mapping, rollover report); workers write files | section 6 (steps), section 5 (every file), section 14 (verbs), section 15 (the one model job, written into a stub) |
| 2 | re-runs never duplicate; the mapping file is the proof; how a half-finished push resumes | section 7 (journal, recovery line, reconcile, pre-create search of R-INV-001, crash points), section 14 (no write retried, `unknown`) |
| 3 | the rollover review against Iteration 3, the outcome per story and the ClickUp action per outcome, never delete, close with a comment | section 8 (rules, actions, closing order, the worked example), section 14 (no `DELETE`, no time path) |
| 4 | hand-made tasks listed, never changed without a named approval | section 9 |
| 5 | approval points, a plain-English file the owner reads first | section 10 |
| 6 | a failed call, a rate limit, an item changed by hand since the preview | section 11, section 14 (the helper's answer table) |
| 7 | how the planning skill calls it, what it passes and reads back, the skip path | section 12 |
| 8 | the smallest first build and what follows | section 18 |

**Open questions for the owner**, one at a time.

- **Q1. May a planning revision add the read contract `iteration-plan-read/1` and the `clickup/` folder entry of section 12?**
  - Research: the planning skill is not built, so the keys this skill reads (wave ends, plan hash, iteration dates, time zone) are taken from PLAN-DESIGN's prose, not from a file (REQ "What I could not verify"); PLAN-DESIGN already has the `Skill` tool (line 93), `clickup_skill` and wave 13 (lines 749 to 758).
  - Overview: with the contract a planning change that renames a key fails a planning test; without it the first such change stops every call with `E-CLK-PLAN-SHAPE`.
  - Recommendation: yes, as the one paragraph section 12 gives.
  - Yes: C-4 can be accepted and the planning side pins the files. No: this skill reads the planning files through its own adapter and recorded fixtures only, and C-4 waits.
- **Q2. May every created item's description carry one extra line, `Sync reference: [...]`, just before the line about time?**
  - Research: a lost answer after a create is the throwaway push's duplicate path (`/tmp/it4-clickup-push.py` line 23, no timeout and no lookup); a name match cannot tell this skill's item from a person's (section 7).
  - Overview: the line makes a lost create provable; it adds one line to the owner's fixed text shape.
  - Recommendation: yes.
  - Yes: a lost create is settled exactly, and `recreate` can release one after a complete search. No: a lost create is settled only by an `adopt` ruling on a name candidate, `recreate` is never offered for an unknown create, and C-2 changes its acceptance accordingly.
- **Q3. Should a person publish `receipt.json` beside the published handoff?**
  - Research: the Iteration 3 and 4 receipts live outside every repository (`/home/coder/workspaces/IronFlow/.dev/onboarding-doc-20260831/clickup/`, listed); a receipt holds ClickUp ids and links only.
  - Overview: a published receipt lets a lost or copied `state_root` be rebuilt through `receipt_imports`.
  - Recommendation: yes.
  - Yes: the skill's result names the receipt to copy; the person copies it. No: the records live only under `state_root`, and the pre-create search is the only guard when it is lost.
- **Q4. Which status word closes an item in list `901715162567`?**
  - Research: no file read holds it (REQ section 11, `status_closed`); the ClickUp reference shows statuses with a `type` of `open` or `closed` (Context7, UNVERIFIED live).
  - Overview: the word must be one of the list's own statuses, because the skill never creates a status; a wrong word leaves every item at `leave` with that reason (section 8).
  - Recommendation: the owner names the word; C-0 records the list's statuses so the answer can be checked.
  - Yes (a word is given): it fills `status_closed`, and S0 and the preview check it live. No (no word): C-3 cannot start; C-0 to C-2 are not affected.
- **Q5. Will the owner give the separate yes for C-0's writes, and name the scratch list?**
  - Research: closing, commenting, `assignees.rem` and logged time after a close are UNVERIFIED (section 14); only a live write settles them.
  - Overview: the writes touch one scratch task only, which stays closed and is never deleted; without them every write kind stays off.
  - Recommendation: yes, a scratch list outside every iteration.
  - Yes: C-0 makes the one scratch task of section 18 and every write kind can be switched on. No: C-0 records reads only, and C-2 and C-3 cannot start.
- **Q6. Will a maintainer build the increments and open their pull requests?**
  - Research: `docs/developer-guide/contributing-code.md` line 7 (read) says new team members file an issue and do not open a pull request that changes a skill, command or agent yet (rule R24).
  - Overview: the increments change a command, a skill and two shared documents (`HOW-WE-WORK.md`, `WORKER-CONTRACT.md`), so a maintainer's pull request is the route the rule allows.
  - Recommendation: yes.
  - Yes: that person runs each increment's plan and pull request. No: whoever is asked files an issue pointing at this design, and nothing is built until a maintainer takes it.

**Unverified facts.** Each is marked UNVERIFIED where it is used; none is assumed silently.

| Item | Why it matters | How to settle |
|---|---|---|
| The ClickUp calls beyond the four verified in section 14: the closed-task listing, `GET /task/{id}` and subtasks by id, `GET /list/{id}` statuses, status change by `PUT`, `assignees.rem`, comment create and read and their paging, the not-found and hidden-task answers, the roster, the creator field, the Department value as read back | a verb built on a wrong guess fails live, or the reconcile misreads a field | C-0 records each; `test_api_facts.py` keeps each verb off until then |
| Whether the recovery line survives a round trip through `markdown_description` | the reconcile and `recreate` rest on it | C-0's scratch task; the create path stays off until it is recorded |
| Whether a 429 on a create can have taken effect | decides `unknown` versus `failed` with `rate_limited` | recorded by C-0 if one occurs; until then a 429 on a create is `unknown` |
| Whether a closed task still accepts time, and which field shows logged time | the close comment promises only that logged time stays | C-0, a person logs time by hand after the close |
| Automations on list `901715162567`; closing a parent with open subtasks | a close could change other tasks | the owner states it; the parent is read again after each close (section 8) |
| GitHub's `duplicate` state reason for these repositories; how `gh api` reports a transferred issue | rules 4 and 5 of section 8 | C-0's read of two issues the owner names |
| The planning run's keys (`plan/map.json`, `facts.json` end date, wave ends, the plan hash of an approval row, the time zone) | the intake test and the due date | the planning skill's I-1, then the read contract (Q1) |
| Whether the guard accepts a pointer that holds a step (`S3`) in the place of a wave, whether the agent's body names a closed list of prompt kinds, and whether every hook input carries `agent_id` | the text step cannot start | `test_worker_preflight_parity.py` against I-1's guard; PLAN-DESIGN section 18 tracks `agent_id` |
| Whether `make sync-dev` and the installer copy a skill folder with no `SKILL.md` | how C-0 ships | the C-0 plan reads the installer first (section 18) |
| The ids and place of the "[Placeholder] William Surmak ..." subtasks; the live state of the Iteration 3 issues (reads of 10 and 11 December 2026) | the worked example and the parent's close | the first real C-1 run reads them live |
| Whether the installed Claude Code names the worker tool Task or Agent; the real length of `SKILL.md` and each ref; which line of the developer guide gets the entry | the tool list, the size caps, registration item 9 | the first build reports each |

**Risks, highest first.**

| # | Risk | Effect | What this design does |
|---|---|---|---|
| 1 | ClickUp calls beyond create and `assignees.add` are unrecorded | a write kind fails live, or a field is misread | C-0 first; `data/api-surface.json`; `test_api_facts.py`; `METHODS` widened one increment at a time |
| 2 | The state folder is lost, copied or not shared | the next run cannot tell its own items from hand-made ones | `state_root` required and shared; the pre-create search refuses with `E-CLK-UNMAPPED-MATCH` (R-INV-001); receipts can be imported (Q3) |
| 3 | The session holds the token and has Bash, and reads text written by other people | an instruction hidden in a title could reach the token | the worker has no shell; the session reads only verb lines and relays file paths; the token is read only inside `lib/clickup_api.py`; a Bash-limiting hook is named and not built (section 18) |
| 4 | The text step depends on the planning skill's agent and guard | C-1 waits for I-1, and a change to the guard's pointer or preflight stops S3 | nothing imported; the preflight, pointer and checks are mirrored and pinned by `test_worker_preflight_parity.py`; a missing agent stops at S0; a refused preflight never falls back to an unguarded writer |
| 5 | A guard that exists but does not run (switched off, or a project copy whose folder is not trusted) | a worker's `Edit` is not confined | the guard log check, the foreign-change check and the install hashes stop S3 after the job (section 15); they run in the driver they protect, so they cannot prove a changed driver hid nothing (PLAN-DESIGN line 484) |
| 6 | The reconcile adopts a task a person made with the exact intended name | a person's task is taken for this skill's | only a recovery line adopts; a name match is only a candidate for `adopt` |
| 7 | The planning files change shape | intake breaks | the read contract (Q1); unknown shapes are `E-CLK-PLAN-SHAPE` |
| 8 | One list holds several iterations and other work | a noisy hand-made list | the relevance rule of section 9; the preview shows whether the list id equals the previous iteration's |
| 9 | Another tool writes ClickUp (`/sc:issue --claim` adds an assignee, `clickup_claim.py` line 236) | an item changes between preview and apply | drift, listed, never undone; people matched by ClickUp user id |
| 10 | A rate limit mid-push | a 429 on a write | pacing; no write retried; a long `Retry-After` stops the step with its time |
| 11 | Closing a task may stop people logging late time on it | late time cannot be logged | C-0 tests it; until then the preview says so and the comment promises only that logged time stays |

**Follow-up candidates of the re-scan** (`brainstorm/nested/adversarial-1/adversarial/merge-fix-log.md`, section "Follow-up candidates found while repairing", lines 138 to 142, read), not fixed there:

| Candidate | Status in this design |
|---|---|
| Who removes the worker's pointer file and the guard's `.binding` file after S3 and before a replacement worker | settled by section 15: a replacement removes the previous pair first; `texts --check` and `finish` remove this run's pairs |
| A `writer.lock` left during an S0 `iteration-key` ruling holds a null run id, so `--resume <run id> --take-over` cannot name its run | open; recommendation for a later revision: accept `--take-over` with `--plan-run` only for a `writer.lock` whose run id is null, recorded with the quoted words |
| The previous iteration's items are listed as hand-made while its `mapping.json` is unreadable, because hand-made means "in no mapping" | open; nothing is written to them without an `h-<nn>` line; recommendation: while any iteration's records read `E-CLK-STATE-INVALID`, `derive` builds no hand-made list and says why |

**What this design does not do.** It builds, installs, commits and pushes nothing, makes no ClickUp call and no GitHub write, and does not edit PLAN-DESIGN (section 12 gives the one paragraph a later planning revision adds). The skill it describes never deletes a task, comment, list or time entry, never logs or moves time, never moves or re-parents an item, never creates a list, status, tag, field or option, never searches a whole workspace, never undoes `/sc:issue --claim`'s assignee, never lets a model decide an outcome, has no `--unattended` mode, never runs as a worker and calls no Orca command. It builds no generic tracker interface, no second tracker and no sync process. The next step after review is a written plan for C-0 with `/sc:workflow` (level 3 of `HOW-WE-WORK.md`), after the owner answers Q5.

### Names added by this part

- `resume`: the driver verb behind `--resume` (finds the run, takes or takes over the locks, checks the plan hash, prints the next verb).
- `--run-id`: the argument of `resume` and `status` that names a run by its id.
- `--ruling`: the `intake` argument that carries an `iteration-key` ruling line given with a `--plan-run` start.
- `--line`: the `ruling add` argument that carries the exact ruling line.
- `--retry`: the `texts --prepare` argument that gives failing blocks back to a replacement worker.
- `--scratch-list`: the `probe` argument naming the owner's scratch list for C-0's writes.
- `--out`: the `probe` argument naming the fixture folder.
- `ok`: the status word of a verb line that ended normally.
- `wait`: the status word of a verb line that waits for a person.
- `stop`: the status word of a verb line that stopped on a code.
- `METHODS`: the closed method set of `lib/clickup_api.py`.
- `ClickUpError`: the exception of `lib/clickup_api.py` carrying a closed reason (the name of `clickup_claim.py`'s, line 80).
- `retry_at`: the earliest retry time carried by a `rate_limited` error.
- `token_present`: the driver's only view of `CLICKUP_API_TOKEN`.
- `Client`: the ClickUp client class of `lib/clickup_api.py`.
- `allow`: the `Client` method that sets a step's write allow-list.
- `get_user`: `Client` call `GET /user`.
- `get_list`: `Client` call `GET /list/{list_id}`.
- `list_tasks`: `Client` call for the paged listing of the search scope.
- `get_task`: `Client` call `GET /task/{task_id}`.
- `create_task`: `Client` call `POST /list/{list_id}/task`.
- `update_task`: `Client` call `PUT /task/{task_id}`.
- `get_comments`: `Client` call reading a task's comments back to a time.
- `since_ms`: the time `get_comments` reads back to.
- `post_comment`: `Client` call `POST /task/{task_id}/comment`.
- `not_found`: helper reason for a task id that does not exist.
- `not_allowed`: helper reason for a write outside the step's allow-list.
- `page_cap`: helper reason for a paged read stopped by `max_pages` (the claim script's word, line 206).
- `issue`: the one public function of `lib/gh_read.py`.
- `READ_CONTRACT`: the constant naming `iteration-plan-read/1` in `lib/inputs.py`.
- `InputError`: the exception of `lib/inputs.py`.
- `intake_test`: `lib/inputs.py` function that applies the intake test.
- `plan_hash`: `lib/inputs.py` function that reads the planning run's current plan hash.
- `plan_projection`: `lib/inputs.py` function that builds `inputs/plan-projection.json`.
- `previous_projection`: `lib/inputs.py` function that builds `inputs/previous-projection.json`.
- `read_receipt`: `lib/inputs.py` function that reads a hand-made receipt.
- `SCHEMA`: the constant `iteration-clickup-map/1` in `lib/journal.py`.
- `append`: `lib/journal.py` function that appends and flushes one event.
- `events`: `lib/journal.py` function that reads an iteration's events.
- `rebuild`: `lib/journal.py` function that rebuilds `mapping.json`.
- `parse_recovery_line`: `lib/journal.py` function that reads a recovery line from a description.
- `unmapped_matches`: `lib/journal.py` function of the pre-create search.
- `review`: `lib/rollover.py` function that builds `rollover.json`.
- `outcome`: `lib/rollover.py` function for one story's outcome and rule.
- `item_action`: `lib/rollover.py` function for one old item's action.
- `clean_title`: `lib/texts.py` function holding the title-cleaning rule.
- `make_stub`: `lib/texts.py` function that builds `texts.md`.
- `check`: `lib/texts.py` function behind `texts --check`.
- `pointer`: `lib/texts.py` function that builds the worker's pointer file.
- `install_hashes`: `lib/texts.py` function for the install-folder hashes.
- `code`: `lib/approvals.py` function giving the 12-character code of a digest.
- `strip_block`: `lib/approvals.py` function that removes the approval-lines block before hashing.
- `parse`: `lib/approvals.py` function that reads an approval line.
- `record`: `lib/approvals.py` and `lib/state.py` function that records a row.
- `current`: `lib/approvals.py` function that says whether a line's digest is still current.
- `DEFAULT_PATH`: the default team file path constant of `lib/config.py`.
- `ConfigError`: the exception of `lib/config.py`, carrying the key path.
- `load`: `lib/config.py` function that loads the team file.
- `new_run`: `lib/state.py` function that makes a run folder.
- `lock`: `lib/state.py` function that takes a lock.
- `release`: `lib/state.py` function that releases a lock it owns.
- `writer_lock`: `lib/state.py` context manager for `writer.lock`.
- `take_over`: `lib/state.py` function behind `--take-over`.
- `iteration_key`: `lib/state.py` function that looks up or assigns the iteration key.
- `add_ruling`: `lib/state.py` function that appends to `rulings.tsv`.
- `sha256`: `lib/state.py` file hash function.
- `texts-stub.md`: the driver's byte copy of the stub, in the run folder.
- `{{RF_PLACEHOLDER:what_why}}`: the stub marker for the worker's sentences.
- `{{RF_PLACEHOLDER:acceptance}}`: the stub marker for the worker's acceptance lines.
- `prompts/clickup-text-r2.md`: the prompt of a replacement text worker.
- `clickup-text-1`: the first text worker's id (`clickup-text-2` for a replacement).
- `<run id>-<worker id>.binding`: the guard's binding file beside a pointer (PLAN-DESIGN line 471).
- `guard/<worker id>.log`: the guard's decision log in the run folder (PLAN-DESIGN line 473).
- `install-changed`: `E-CLK-WORKER-STALLED` cause, an installed file changed during S3.
- `foreign-change`: `E-CLK-WORKER-STALLED` cause, a run or record file changed during S3.
- `no-output`: `E-CLK-WORKER-STALLED` cause, the stub was not filled.
- `guard-not-run`: `E-CLK-WORKER-STALLED` cause, the guard left no log line.
- `test_intake.py`: the test file for the S0 stop codes.
- `tests/skills/iteration_clickup/fixtures/recorded/`: the folder of scrubbed recorded responses.
- `FakeClickUp`: the fake transport shape, as in `tests/skills/test_clickup_claim.py` line 101.
- `Crash`: the test-only exception that stops a verb at a named point.
- `test_script_imports_only_standard_library`: existing test in `tests/skills/test_clickup_claim.py` line 561.
- `_retry_after`: existing helper of `clickup_claim.py`, lines 97 to 101.
- `_REPO`: existing repository pattern of `clickup_claim.py`, line 77.
- `ORCA_START_RE`: existing pattern in `tests/skills/test_coordinator_protocol.py` line 47.
- `check_templates_stub_first`: existing check in `tests/skills/test_coordinator_protocol.py` line 183.
- `check_usage_stop_after_activation`: existing check in `tests/commands/test_coordinator_command.py` line 62.
- `check_activation`: existing check in the same file, line 71.
- `check_boundaries`: existing check in the same file, line 83.
- `test_unattended_sections_match_the_listed_commands`: existing test in `tests/skills/test_worker_contract.py` line 1577.
- `_OTHER_COMMANDS`: existing set in `tests/core/test_how_we_work_routing_table.py` line 27.
- `_POST_REFRESH_ADDITIONS`: existing set in `tests/recommend/test_routing_refresh.py` line 37.
- `SCAN_ROOTS`: existing tuple in `tests/skills/test_turn_end_marker.py` line 25.
- `tests/commands/test_frontmatter_delimiters.py`: existing test that every command opens with `---`.
- `tests/skills/test_turn_end_marker.py`: existing test of the `DECISION NEEDED:` marker.
- `tests/skills/test_clickup_claim.py`: existing tests of the claim script.
- `tests/hooks/test_estimate_agent_guard.py`: existing guard test whose shape the parity test copies.
- `tests/skills/test_coordinator_protocol.py`: existing coordinator protocol test.
- `tests/commands/test_coordinator_command.py`: existing coordinator command test.
- `tests/cli/test_verify_sync_hooks.py`: existing sync test.
- `tests/agents/test_agent_frontmatter_policy.py`: existing agent pin test (not edited).
- `tests/skills/test_model_alias_policy.py`: existing model pin test (not edited).
- `tests/cli/test_install_hooks.py`: existing hook install test (not edited).
- `test_worker_preflight.py`: PLAN-DESIGN's planning-side preflight test (line 808), not built.
- `src/superclaude/cli/install_skills.py`: the installer module read for C-0's shipping question.
- `docs/developer-guide/contributing-code.md`: the contributor rule of R24.
- `ic-skill-rules-and-models.md`: the source of R1 to R24.
- `docs/designs/sc-closeout.md`: the existing design beside which this design's copy goes.
- `docs/user-guide/commands.md`: the user guide registration file.
- `CHANGELOG.md`: the changelog registration file.
- `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`: the developer guide registration file.
- `src/superclaude/core/HOW-WE-WORK.md`: the routing guide that gets one row.
- `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`: the byte copy of the routing guide.

### Departures from the requirements found in this part

- **DV-D1. More causes for `E-CLK-WORKER-STALLED`.** REQ section 3 (S3 row, "Stub first") gives `E-CLK-WORKER-STALLED` only for a refused preflight or a replacement that also failed; this design also gives it, after the worker job, for an installed file changed (`install-changed`), a run or record file changed outside its writer (`foreign-change`) and a worker that left no guard log line (`guard-not-run`), section 15. Why: REQ asks the safety code to mirror the planning skill's, and PLAN-DESIGN lines 473 and 484 name these checks as the only control for a guard that exists but does not run; the session that runs the driver holds the token, so an unconfined `Edit` of `lib/clickup_api.py` would later run with it.
- **DV-D2. C-1 starts after the planning skill's I-1.** REQ section 12 lets C-1 run on fixtures before the planning skill produces a run; this design starts C-1 only once I-1 is merged. Why: C-1 builds S3, which needs I-1's `iterplan-worker` and guard (PLAN-DESIGN line 865; no agent file exists today, checked), and `test_worker_preflight_parity.py` loads I-1's preflight.
- **DV-D3. The planning preflight is not in `lib/worker.py`.** REQ section 9 says this skill imports nothing from the planning skill's `lib/worker.py`; PLAN-DESIGN's library list (lines 437 to 446) has no such module, and its preflight sits in the `worker` verb of `scripts/iterplan.py` (lines 430 and 475). This design names that verb, and the parity test loads the preflight from whichever file I-1 builds.
- **DV-D4. Fixtures hold made-up values only.** REQ sections 12 (C-1 acceptance 1) and 13 (`test_preview_iteration4.py`) compare with the real Iteration 4 field values; this design compares a consistently scrubbed copy in the repository and compares the real files only in an opt-in case the builder runs. Why: `tests/skills/test_clickup_claim.py` lines 3 to 5 set that no live value is copied into a fixture, and the real files are outside the repository (`/home/coder/workspaces/IronFlow/.dev/onboarding-doc-20260831/clickup/`), so they are absent in CI.
- **DV-D5. One or two acceptance lines from the worker on a task.** REQ section 3 lets a task block hold 0 to 2 acceptance lines of the worker's own; this design requires 1 or 2 beside one fixed task line. Why: the owner's fixed shape asks for 2 to 3 acceptance lines on every item (`seed-brief.md` line 13; PLAN-DESIGN section 11.3, item 4), and 0 lines of the worker's would leave a task with one.
- **DV-D6. A feature block names no person.** REQ section 3 checks names only in task blocks; this design also refuses a configured person's name or alias in a feature block's sentences. Why: a feature item has no assignee (PLAN-DESIGN section 11.3), and its task list, written by the script, already names each person with their issue count.
- **DV-D7. `gh` is closed to `gh api <path>`.** REQ section 10 refuses `-X`, `--method`, `--input`, `gh issue`, `gh pr` and `gh repo set-default`; this design builds every argv as exactly `gh api <path>`, which also excludes `-f`, `-F`, `--field`, `--raw-field` and the `{owner}/{repo}` placeholder. Why: `gh api` switches to `POST` when a field is added (`gh api --help` lines 20 to 26, read on 11 December 2026), and CLAUDE.md forbids the placeholder.
- **DV-D8. A hidden task is `inaccessible`, not an authentication stop.** REQ section 3 maps every 401 and 403 to `auth` (a stop, REQ section 8), while REQ section 8 wants a refused direct read of a mapped id recorded as `inaccessible` with the run going on; this design has `get_task` read `GET /user` at once after a 401 or 403 and record `inaccessible` when that succeeds, and `auth` otherwise (section 14). Why: without it the two REQ rules contradict each other on the same answer.
