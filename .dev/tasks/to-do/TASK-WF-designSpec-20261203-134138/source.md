# Design: Observer follow-up for #706 (items 1 to 5 and 7, plus the guide fixes and the scale tests)

Grounding: codegraph tools were not listed in this run (`graph:unlisted`); every step ran on Glob, Grep and Read. Every `file:line` below was read in this run, except where marked UNVERIFIED.
Input: `merged-requirements.md` (the debated spec, status partial) and `.dev/issues/706/issue-summary.md`.
Date: 2026-12-03. Type: architecture plus interface definitions. No implementation code is written here.
Status: design for owner approval. Nothing in the repository's source, tests or docs is changed by this document.

## 0. Plain-English summary

The observer dashboard and the sweep report on the same sessions but know different things. The design adds one small bridge: the sweep also saves its JSON as a file, with a few extra facts per session, and the observer reads the newest file, matches sessions by their dispatch id, and shows the extra facts in the row detail. The observer stays read-only and runs no new Orca command.

What the owner gets with the recommended answers (the shortfall, stated before approval):
- Item 3: an issue number taken from the branch name, and a link only for the fork repository. No pull request link.
- Item 4: one lifecycle word per session. No named steps.
- Item 5: the view says it cannot open sessions and shows a path and dispatch id to copy.
- Item 2: a one-line summary built from the sweep's own class, rule and evidence, which is machine wording, not plain English.
- Items 6 (scale tests) and the three guide fixes: independent of every answer; they can start now.

## 1. Decisions this design assumes (owner answers still pending)

| # | Question (full text in `merged-requirements.md` section 2) | Assumed answer | If the answer differs |
|---|---|---|---|
| Q1 | Data source (2.1 i) | (a) the sweep's v1 JSON plus additive keys, also saved as a file | (b) v2: WP-1 becomes a version bump and every reader (ask relay) changes first; (c) report parsing: WP-1 and WP-2 are dropped and a text parser is designed instead; (d) own collection: this design does not apply |
| Q2 | May the observer read one local file besides Orca (2.1 ii) | Yes | No: only WP-0 and WP-4 (without sweep-file cases) can proceed |
| Q3 | May four dimensions become JSON keys (2.1 iii) | Yes | No: `detail.dimensions` is dropped; item 4 shows nothing new |
| Q4 | Who runs the sweep, how often (2.1 iv) | Open; no assumed answer | Sets the age limit (section 5.4); until answered, the view shows ages, never says "stale", and shows "unknown" after a failed read |
| Q5 | Item 5 (2.2) | (b) disclose; path and dispatch id to copy | (a) needs an Orca verb nobody has verified; blocked on #727 |
| Q6 | Item 7 (2.3) | Facts only, watcher unavailable, ask-relay line | (b) advice text needs a text owner and a review; not designed here |
| Q7 | Read-only boundary (2.4) | Read-only here; stable ids only | Not designed here |

## 2. Architecture

```
  superclaude sweep run                              superclaude observe
  ---------------------                              -------------------
  probes.collect  (Orca, transcripts,                 adapter.py  (3 Orca argv shapes, unchanged)
   contracts, git status/config)                           |  worker-list rows
        |                                                  v
  classify_all  -> SweepResult                        Collector.run_once (15 s cycle)
        |                                                  |-- Snapshot (Orca rows)  --+
        +-> render -> <stem>.md   (_publish, today)        |                           |
        +-> to_json -> <stem>.json  (_publish, NEW) -----> sweepfile.read (NEW, local file)
        +-> to_json -> stdout (unchanged)                       |  SweepRead (rows by dispatch id, scope, age)
                                                                v
                                              view.build_view: join on dispatch id  (NEW)
                                                                |
                                         RowView.inspector + LINKED SESSION pane + notices
```

Boundaries kept:
- The observer reads one file in one folder, runs no sweep, no git, opens no transcript (FR-2, V-2).
- The Orca adapter is untouched: still the three argv shapes at `adapter.py:29-32`, and `FORBIDDEN_PREFIXES` (`adapter.py:34-50`) is unchanged (FR-16, V-6, V-11).
- The sweep gains one extra published file and extra JSON keys; it gains no new git argv (section 3.3).

## 3. Components

| Component | Location (existing unless marked NEW) | Change |
|---|---|---|
| Sweep publish | `sweep/commands.py` `_publish` (155-210), run body (307-320) | publish a second file `<stem>.json` after the report; JSON still printed to stdout |
| Sweep JSON | `sweep/report.py` `to_json` (809-927) | add `detail` per row, `origin_repo` and `branch` per worktree; `schema_version` stays 1 |
| Sweep git facts | `sweep/probes.py` (allow-list 89-101), `sweep/models.py` `WorktreeState` (275-288) | carry `branch` and `origin_repo` from output the sweep already reads |
| Observer reader | `observe/sweepfile.py` NEW | find newest file, open safely, parse, validate, return `SweepRead` |
| Collector | `observe/collector.py` `CycleResult` (38-68), `run_once` | one new optional field `sweep: SweepRead | None` (default None, so old callers are unaffected) |
| View | `observe/view.py` `_inspector` (491-537), `_desk`, `UNAVAILABLE_FACTS` (134), `build_view` (968) | join, inspector lines, notices |
| Export | `observe/export.py` `record_path` (247), `write_atomic` (257) | allow-list: no paths, branch, links or question text in the record (section 5.6) |
| CLI | `observe/commands.py` | two options: `--sweep-dir`, `--sweep-max-age` |
| Docs | `docs/user-guide/observer.md`, `docs/user-guide/orchestrator-mode.md` | WP-0 fixes |

## 4. Sweep side (work package WP-1)

### 4.1 Publication of the JSON file (prerequisite P-1)

Today `run` publishes the report with `_publish` (a temp file, then a hard link to the first free `<stem>.md` or `<stem>-N.md` name; the link never overwrites) and then prints the JSON (`commands.py:317-320`). The module docstring says `_publish` is "the only function in the package that writes" (`commands.py:5-6`).

Design:
1. The report is published first and stays the commit point (unchanged).
2. The JSON text is built after that, because it carries `report_path`. It is then published by the same function, generalised by one parameter (the suffix), under the name `report.stem + ".json"`. So `<stem>-2.md` pairs with `<stem>-2.json`. The pairing is by name, never by guess.
3. The same temp-file-then-link rule applies: a half-written JSON file is never visible, and an existing name is never overwritten.
4. The JSON is still printed to standard output, unchanged, so the ask relay and any script keep working.
5. A failure to publish the JSON file is not fatal: one stderr line `[sweep publish] json file not written: <reason>`, exit 0, report and stdout unchanged. Reason: the file is a new optional output; a failure in it must not turn a good report into exit 1 for existing callers. The observer then shows "sweep data unavailable" (FR-12).
6. `tests/sweep/test_readonly.py:445` asserts the folder holds exactly `[report.name]`; it changes to the report name plus the JSON name. The write stays inside `<root>/.dev/sweeps/` through the same checks (`_check_output`, `_sweeps_base`, `commands.py:101-136`).

Readers pick files by modification time (section 5.1), so name order never matters (`-10` sorts before `-2` as text).

### 4.2 JSON additions (additive, `schema_version` stays 1)

Precedent: `asks` and `safety_net` were added with the schema at 1 (`report.py:8`, `report.py:18-21`, `models.py:20`). A survival test (V-1) pins every current key and its type.

Per row, one new object. Its name is chosen here: `detail`.

```
rows[i].detail = {
  "worktree_path": str | null,        # row.orca.worktree_path (models.py:150), after the sweep's own path normalisation
  "branch":        str | null,        # from the worktree's status header
  "origin_repo":   str | null,        # "owner/name" parsed from remote.origin.url, lower-cased; null when unreadable
  "links": {
     "issue":        {"number": int, "url": str | null, "basis": "branch name"} | null,
     "pull_request": null            # stays null until a source is verified (V-10)
  },
  "dimensions": {"lifecycle": str, "health": str, "result": str, "freshness": str},   # string values as in SessionRow, "unknown" stays "unknown"
  "summary":  str | null,             # section 4.4
  "source":   {"worktree_path": "orca", "branch": "git", "origin_repo": "git", "links": "derived", "dimensions": "sweep", "summary": "derived"}
}
```

- Every field is `null` or `"unknown"` when the sweep does not have it. Absent means unknown, never empty (FR-3, FR-4, C-2).
- `source` is the per-field source tag the debate asked for (FR-3). Values come from the closed set `orca`, `git`, `derived`, `sweep`.
- Per worktree (existing `worktrees[]` entries, `report.py:858-877`): two new optional keys, `branch` and `origin_repo`, same meaning as above.
- Only `lifecycle`, `health`, `result` have a producer for Orca rows (`classify.py:935-937`); `freshness` is set only on `transcript:` rows (`classify.py:969`). So for the rows the observer lists, `freshness` is always "unknown". It is included because Q3 names four dimensions; the view does not render it for Orca rows. `phase`, `approval`, `admission`, `evidence_packet` and `tests_review` are never set and are not exported.

Refinement of the debated spec: FR-9 asked for one top-level `repository` key. The design puts `origin_repo` on each worktree and copies it into the row, because a session's worktree can have a different remote than the checkout the sweep ran from, and the link must follow the session's own worktree. The intent is unchanged: no URL without a repository read from `origin`.

### 4.3 Where the repository facts come from (no new command)

The sweep already runs two read-only calls on every worktree: `status --porcelain=v1 -z --branch ...` and `config --show-origin --list -z` (`probes.py:89-101`). The allow-list `ALLOWED_GIT` and `check_git_args` (`probes.py:312-315`) stay exactly as they are.
- Branch: the status header is already parsed into `StatusParse.branch_header` (`models.py:258`). Whether it is carried into `WorktreeState` (`models.py:275-288`) is UNVERIFIED (not read): WP-1 step 1 checks, and adds a `branch` field if it is not.
- Origin: the config output is already parsed for filter drivers in `_filter_drivers` (`probes.py:1076-1098`), which keeps each key's last value. `remote.origin.url` is in that same output. WP-1 adds a second reader over the same bytes and stores a normalised `owner/name` in `WorktreeState.origin_repo`. A URL that is not a plain GitHub https or ssh form gives null.
- Row to worktree: the sweep already maps a row to its worktree through `row.orca.worktree_path` (`classify.py:1006-1007`).

### 4.4 Derived fields (all deterministic, all in the sweep, one place)

- Summary (item 2). One fixed template over fields already in the row: `"{class}: {evidence}"`, where `class` is `classification.class_name` and `evidence` is `classification.evidence` (`report.py:841-844`). No free text and no advice. Open point resolved: the sweep builds it, not the observer, so the rule exists once and the observer holds no classification logic. Known limit, stated in section 0: `evidence` interpolates paths, ids and worker outcome (`classify.py:188,202-203,363`), so this is not the plain-English summary the issue asks for. Closing that needs an owner-approved wording step; not designed here.
- Issue number (item 3). From the branch name with this pattern: an optional `<login>/`, then `issue-<N>`, then optionally `-<words>`. The repository's own naming rule leaves a login out of the branch name when it contains a run of 2 to 4 digits (project `CLAUDE.md`, section "Names"), so the debated spec's exact `<login>/issue-<N>` would miss those branches; this design uses the optional login. `basis` is always "branch name"; it is never called a verified association.
- Issue URL. Built as `https://github.com/<origin_repo>/issues/<N>` only when `origin_repo` is in a one-entry constant `LINKABLE_REPOS = {"ironbellyorg/ironclaude"}` kept in one place in the sweep. Any other value, or null, gives `url: null` and the view shows the number alone. The value never comes from Orca's stored project id, which still reports the upstream repository for 25 older worktrees (project `CLAUDE.md`, "PR Target = Fork"; UNVERIFIED here, no Orca command was run).
- Pull request link: null until a source is verified (V-10).

### 4.5 Tests for WP-1

| Test | Proves |
|---|---|
| Key survival: load the current JSON shape, assert every existing key and type remains (V-1, FR-1) | additive only |
| Reader compatibility: feed the new JSON to every reader of the sweep JSON, starting with the ask relay (V-15) | old readers still pass; list of readers found by search, not assumed |
| `test_readonly.py` updated: folder holds exactly the report and its `.json` pair; the snapshot diff still finds no other write (V-14) | the new write stays inside the sweeps folder |
| Pair naming: same-second second run gives `-2.md` and `-2.json` | pairing by name |
| JSON publish failure: report published, exit 0, one stderr line, stdout unchanged | non-fatal rule |
| Derivation table: branch to issue number cases (login, no login, login-less with words, no match, `main`) and URL only for the allow-listed repository | section 4.4 |
| Allow-list unchanged: `ALLOWED_GIT` equals a stored copy | no new command |
| Report-section to JSON-key inventory (V-13) | "same facts as the sweep" is claimed only for mapped sections |

## 5. Observer side (work packages WP-2 and WP-3)

### 5.1 Finding the file

- Folder: `--sweep-dir <path>` if given; otherwise the nearest ancestor of the current directory that holds `.dev/sweeps` (a filesystem check only; the observer runs no git). With neither, the state is `NOT_CONFIGURED` and the view says "sweep file: not configured". This never stops the observer.
- File: names matching `^\d{8}-\d{6}-sweep(-\d+)?\.json$` in that folder only (no recursion), taken with `scandir` and `is_file(follow_symlinks=False)`. Hidden `.tmp` files never match. The newest is chosen by modification time (`st_mtime_ns`), ties broken by the numeric suffix, never by text order.

### 5.2 Opening and validating (FR-11, FR-12)

1. Open once with `O_RDONLY | O_NOFOLLOW | O_CLOEXEC`; check `S_ISREG` on the opened descriptor (`fstat`), not on the path (closes the check-then-open gap the probe found, V-5).
2. Read at most `SWEEP_FILE_MAX_BYTES + 1` bytes from that descriptor. The limit is a named constant set in WP-2 from a real file: build the 100-session fixture at the largest scale of the item 6 grid, measure the JSON, and set the limit at a stated multiple of it. The number is recorded in the test, not guessed here. Longer input gives `UNAVAILABLE` with reason `too-large`.
3. Parse with a hook that rejects duplicate object keys. Require `schema_version == 1`, and `observed_at`, `collected`, `scope`, `rows` with the right types.
4. Drop `asks` immediately after parsing so question text is never held by the observer's new code (FR-15). Ignore every other unknown key.
5. A row that is not an object or has no string `row_id` is skipped and counted, not fatal. A `row_id` seen twice is dropped for both copies (the sweep itself merges duplicate dispatches into one row with a note, `classify.py:553-570,944-945`, so this is a safety net, not an expected case).
6. Every string kept (including `report_path`, paths, `evidence`, `summary`) passes `observe/sanitize.sanitize` (`sanitize.py:27`) inside the reader, so no raw string leaves it (FR-14, V-12).
7. Reasons are fixed codes (`no-file`, `not-regular`, `too-large`, `parse`, `duplicate-key`, `schema`, `unreadable`). A message never quotes file content (FR-15).

### 5.3 Interface the reader returns (definition only)

```
SweepRead (frozen):
  state          "NOT_CONFIGURED" | "ABSENT" | "OK" | "UNAVAILABLE"
  reason         fixed code or None
  file_name      sanitized base name or None
  collected_end  epoch seconds or None            # from collected.end
  age_s          float or None                    # now_wall - collected_end, from the injected clock
  skew           bool                             # collected_end is in the future
  stale          bool                             # only when a limit is set
  scope_runs     tuple[str, ...]; scope_root str
  rows           mapping dispatch id -> SweepRowFacts   # key is the text after "orca:" in row_id
  sweep_rows     int; bad_rows int
  cut            bool                             # bound_reached or total_is_lower_bound
  ask_relay_scan str or None; ask_relay_lapsed bool or None   # safety_net, shown under its true name
  from_last_good bool

SweepRowFacts (frozen):
  cls, rule, evidence, lifecycle, health, result, summary,
  worktree_path, branch, issue_number, issue_url, duplicate_note
```

### 5.4 Age, stale, last good data (FR-13)

- Age comes from `collected.end`, computed with the injected clock the view already uses (`view.py:559`). A `collected_end` more than `SKEW_TOLERANCE_S` in the future shows "clock skew". The constant is 1.0 s: the file is written on the same host, so skew beyond clock rounding is a fault; the number has no field evidence and is revisited if the file ever crosses hosts.
- "stale" is shown only when `--sweep-max-age <seconds>` is given. With no limit the view shows the age and the note "no age limit set". The limit comes from the owner's answer to Q4 (P-2); no number is built in, and `safety_net.limit_seconds` is never used for it (it is the 600 s ask delivery limit, `report.py:18-21,69`).
- With a limit set, after a failed read the collector keeps the previous `OK` read as last good. The view shows its facts labelled "stale (last good, read <age> ago)" only while both hold: the scope root and Runs equal those of the failed read's folder, and the age is under four times the limit. After that the facts show "unknown". With no limit set, no last good data is shown: after a failed read the sweep facts show "unknown" at once, and nothing is labelled stale. Orca facts are never touched by any of this (FR-12).

### 5.5 Join and what the row shows (FR-4 to FR-7, FR-17 to FR-19)

- Join key: the observer row's `dispatch_id` against the sweep key `orca:<dispatch>` (`classify.py:934`). An empty, absent or `UNKNOWN` dispatch id (`view.py:480` makes it `""`) never joins. UNVERIFIED at runtime: that the observer's dispatch id has the same text form as the sweep's `<dispatch>`; V-8 is a release gate for the join and for nothing else.
- Outcomes per observer row, shown as the value of every sweep line in the inspector: matched; "unknown (no sweep row)"; "unknown (outside sweep scope)" when the row's Run is not in `scope_runs`; "sweep data unavailable"; "not configured".
- Counts: one inspector line "sweep rows N, observer rows M, sweep cut: yes or no". They need not be equal: the sweep also lists person sessions (`transcript:<sid>`, `classify.py:968`) and may cut at its own caps (`report.py:911-918`), while the observer pages 100 rows (`adapter.py:29`).
- Where it shows: the row detail (`_inspector`, `view.py:491-537`) gets a "sweep" group inserted before the `UNAVAILABLE_FACTS` lines, and the LINKED SESSION desk pane reuses it. No new list column in this issue: a column changes the 160, 116 and 80 column layouts and the height budget (`tests/observe/test_height_budget.py`); WP-3 checks that and decides.
- Inspector lines, in order: sweep file and age; class and rule; summary; lifecycle word with a text label (reads under NO_COLOR and ASCII); issue "#N (from branch name)" plus the URL when `issue_url` is set; pull request "unknown (no source)"; branch; worktree path (copyable text); dispatch id; the duplicate note when present.
- Items 5 and 7 notices: `("open session", "cannot open sessions from here")` and `("watcher state", UNAVAILABLE)` join the unavailable-facts list (pattern at `view.py:134`). The ask-relay line "ask relay: last complete scan <time>" with its lapsed flag as an "ask delivery overdue" warning is added to the snapshot meta (`SnapshotMeta`, `view.py:204`). Neither is ever called sweep freshness or watcher health. No advice sentence is added anywhere.
- Row facts shown verbatim from the file: class, rule, evidence, policy, `safe_to_close.reason` (FR-18).

### 5.6 What is exported and logged (FR-15)

The export record and snapshot (`export.py:247`, `257`; the probe cited `export.py:89-102,158-159,207-208`, to be re-read in WP-2) gain only: the sweep state code, the file age in whole seconds, and per row the lifecycle word. They never gain evidence, summary, worktree path, branch, links, asks or question text. Paths and branches are screen-only. Diagnostics use fixed reason codes only.

### 5.7 Collector and command wiring

- `CycleResult` gets one optional field `sweep: SweepRead | None = None` (`collector.py:38-68`); every existing caller and test is unaffected.
- `Collector.run_once` reads the file after the Orca read, in the same thread. The read is skipped when the chosen file's `st_mtime_ns` and size are unchanged since the last read, so a 15 s cycle normally costs one `scandir` and one `stat`. This is a file read, not an Orca call: the 5-call cap and the 15 s budget (`adapter.py:57`, `collector.py:28-32`) are untouched (C-4).
- `observe/commands.py` gets `--sweep-dir` and `--sweep-max-age`; both optional.
- Fixture mode (`FixtureSource`, `collector.py:92`) gets matching sweep fixtures so scale tests can run with no live sweep (section 6, WP-4).

### 5.8 Tests for WP-2 and WP-3

| Test | Proves |
|---|---|
| Reader: absent folder, empty folder, `-10` and `-2` names, `.tmp` file, symlink, directory with a `.json` name, oversize, malformed JSON, duplicate keys, wrong `schema_version` | each gives the stated state and reason, never an exception (V-5, V-14) |
| Reader: a file with `asks` and a marker string | the marker is in no record, snapshot, log or reason code; at most on screen via the existing question channel (V-4) |
| Reader: control sequences in `report_path`, a path and `evidence` | sanitized before display, export and log (V-12) |
| Join: empty id, unknown id, no sweep row, outside scope, matched, duplicate row id | stated outcomes; no merge by guess (FR-5, V-3) |
| View: no sweep file, stale, skew, last good then expiry | labels and Orca facts unchanged (V-5, FR-12, FR-13) |
| View, failed read after a good read, with `--sweep-max-age` unset | the sweep facts show "unknown" at once, no last good fact stays on screen, no fact is labelled "stale", the age note reads "no age limit set", and Orca facts are unchanged; the same failure with a limit set shows the last good facts labelled "stale (last good, read <age> ago)" until the expiry, then "unknown" (V-5, FR-12, FR-13) |
| Allow-list: adapter templates and `FORBIDDEN_PREFIXES` equal a stored copy; a grep of `observe/` finds no new Orca template and no new hit for `subprocess`, `git`, `transcript` or `sweep run` compared with a stored baseline, other than the file reader (V-2, V-6, V-11) | read-only and file-only boundary |
| Render at 160, 116, 80 columns, NO_COLOR and ASCII, with the sweep group present and absent (V-7) | lifecycle word readable by text alone; height budget holds |

## 6. Work packages, order and gates

Each package is one pull request. Sizes are relative (S, M, L), not hours.

| WP | Scope | Depends on | Gate before it starts | Size |
|---|---|---|---|---|
| WP-0 | Three guide fixes (item "Guide fixes left by #708"): (1) `docs/user-guide/observer.md` line 47 says a frozen worker carries the frozen marker; the view shows it only in fixture mode (`view.py:560`: `frozen = bool(row.fixture_frozen) and mode == "fixture"`), so the sentence gets that condition; (2) the `e` key row (line 103) and the Files table (line 123) say two exports in the same second overwrite each other (check `record_path` and `write_atomic`, `export.py:247-270`, before writing the sentence); (3) `docs/user-guide/orchestrator-mode.md` line 24, child-worktree bullet, gets the parallel-experiment case that rule WC-11 in `src/superclaude/core/WORKER-CONTRACT.md` states (read WC-11 and quote its condition; the issue cites line 49, the summary line 47, neither was confirmed here) | none | none | S |
| WP-1 | Section 4: JSON file, `detail`, branch and origin facts, tests | none | Q1 (a), Q3 | M |
| WP-2 | Sections 5.1 to 5.4, 5.6, 5.7: reader, validation, collector field, CLI options, export allow-list | WP-1 | Q2; V-8 runtime join check before the join ships | M |
| WP-3 | Section 5.5 and the notices: join, inspector group, desk pane, unavailable-facts entries, ask-relay line, `inspector_line_bound` update (`view.py:1227`) and the inspector scroll tests | WP-2 | Q4 for the stale label; Q5, Q6, Q7 for wording | M |
| WP-4 | Item 6 scale tests. Step 1 (can start now): inventory `tests/observe/test_fixtures.py` `make_rows` and the fixture variants in `observe/fixtures/` against the 5, 8, 10 Runs by 50, 80, 100 sessions grid and the cases (uneven ownership, shared or unmapped worktrees, historical, duplicate or out-of-order, stale source, missing fields); step 2: add only the missing combinations; step 3 (after WP-2): add the sweep-file cases (absent, stale, oversize, ambiguous join). Never call synthetic Run counts real orchestrator capacity | step 3 needs WP-2 | none for steps 1 and 2 | M |

Order: WP-0 and WP-4 steps 1 and 2 start now; WP-1, then WP-2, then WP-3; WP-4 step 3 last. Nothing here changes the Orca adapter, so no package needs #727.

## 7. Traceability (requirement to package to check)

| Requirement (`merged-requirements.md`) | Package | Check |
|---|---|---|
| P-1, FR-1, FR-3, FR-4, FR-8, FR-9 | WP-1 | V-1, V-10, V-13, V-14, V-15 |
| P-2, FR-13 | WP-2, WP-3 | V-14, V-5 |
| FR-2, FR-11, FR-12 | WP-2 | V-2, V-5 |
| FR-14, FR-15 | WP-2 | V-12, V-4 |
| FR-5, FR-6, FR-7 | WP-2, WP-3 | V-3, V-8 |
| FR-10, FR-17 to FR-20 | WP-3 | V-7, V-9 |
| FR-16 | WP-3 | V-6, V-11 |
| C-5, item 6 | WP-4 | V-16 |

## 8. Risks and open points

- Runtime join (UNVERIFIED): the observer's dispatch id and the sweep's `<dispatch>` may differ in form. If V-8 fails, the join falls back to "unknown (no sweep row)" for every row and WP-3 ships with nothing joined; no guess is allowed.
- Branch carry-over (UNVERIFIED): `StatusParse.branch_header` may not reach `WorktreeState` (section 4.3). WP-1 step 1 settles it; if it needs a wider change in `probes.py`, WP-1 grows from M to L.
- Who runs the sweep (Q4): without an answer every sweep fact is old or missing; the view says so with an age and never claims freshness.
- Plain wording: `evidence` text is not plain English; the owner must accept that (section 0) or fund a wording step.
- Sweep folder growth: the sweep never deletes old reports and now leaves a second file per run. Pruning is not designed here; the observer reads only the newest.
- A guard test changes: editing `test_readonly.py:445` loosens a read-only guard by one named file. The review of WP-1 checks the new expectation names exactly the pair and nothing else.
- Size limit: set from the largest scale fixture in WP-2 (section 5.2); a later 10 to 20 times larger fleet needs the constant raised.
- Not designed because no producer or decision exists: named steps (item 4), a pull request link, a way to open a session, advice text, watcher state, and the two-way write path (#727).

## 9. Next step

Owner answers to Q1 to Q4 (one line each, package form in `merged-requirements.md` section 7). After that each work package can be claimed. This design does not run `/sc:implement`.

## Revision 1: review findings the new plan must fix (added 2026-12-03)

The first plan for this design (package TASK-WF-designSpec-20261203-120201, archived after this plan passes its gate) was reviewed by `/sc:reflect --mode pre`. The report is `.dev/tasks/archive/TASK-WF-designSpec-20261203-120201/reflect/REPORT.md` and the merged findings are `.dev/tasks/archive/TASK-WF-designSpec-20261203-120201/reflect/adversarial/merged-output.md`. It had 9 Blocking and 11 Medium findings, so the plan is regenerated. This section is part of the source. The three owner points stay open: the plan does not decide them.

Blocking findings to fix (finding id, what the new plan must do):
- M-01: gate the sweep-JSON dimension keys on a recorded answer to Q3 (separately from the data-source answer), and say in the plan that with Q3 answered no every task that shows or exports the lifecycle word drops it.
- M-02: give one task the sweep file's age (convert `collected.end` from ISO text to epoch), the clock-skew label with `SKEW_TOLERANCE_S` of 1.0 s, the stale label on a good read over the limit, and the note "no age limit set", each with a test.
- M-03: carry `policy` and `safe_to_close.reason` (and evidence) as verbatim row facts: reader type, row detail and tests; the design's reader type lacks them, so the plan states that it overrides the design there.
- M-04: the reader checks `observed_at`, `collected`, `scope` and `rows` for presence and type besides `schema_version`.
- M-05: the export task depends on the join task.
- M-06: Task for the branch carries the branch name, not the whole status header: handle `name...upstream [ahead N]`, `No commits yet on <name>` and `HEAD (no branch)`.
- M-07: a row without a worktree has null path, branch, origin and issue link only; dimensions, summary and source tags stay.
- M-08: a test runs the ask relay's `run_sweep` over JSON produced by the changed sweep, and the plan lists every reader of the sweep JSON found by search; `tests/sweep/test_asks.py` is not an output reader.
- M-09: the row-detail wording tasks wait for a recorded answer to Q7 (read-only boundary, stable ids only).

Defects the new plan must not repeat (Medium and Note findings):
- M-10: owner answers quoted by a plan must be readable by the executor; a quoted answer the executor cannot find is unrecorded, and two conflicting recorded answers mean stop and report.
- M-11: the render-check task depends on the item-5 disclosure task, not on the item-7 task, which can end as a stop report.
- M-12: name where the ask-relay line is drawn and say it never enters the snapshot or record.
- M-13: the collector only keeps the last good read; the view decides staleness and expiry.
- M-14: say plainly that the join release gate is a merge hold, because no switch exists.
- M-15: say that the items 5 and 7 lines ship inside the same row-detail group on purpose.
- M-16: bad rows are skipped and counted; the boundary grep includes `transcript`.
- M-17: the last-good rule compares with the recorded scope root and Runs of the last good read.
- M-18: the export forbidden list and marker test cover `policy`, `safe_to_close.reason`, summary, branch and links.
- M-19: the size-limit fixture holds person rows, asks and `detail`.
- M-20: rows whose id does not start with `orca:` are counted in the sweep row count, never joined, and not counted as bad rows.
- M-21: the stale label exists only behind `--sweep-max-age`; the limit path is built before the Q4 answer, only the number waits.
- M-22: list every prerequisite in `Depends on`.
- M-23: `inspector_line_bound` already sums over any number of fields: check it, do not rewrite it.
- M-24: the export row builders are `_row_line`, `_row_dict` and `snapshot_dict` in `export.py`.
- M-25: a task never depends on a higher-numbered task.
- M-26: the open-session line joins the unavailable-facts entries where the design places it; the join task depends on the report inventory before it claims "the same facts as the sweep".

## Revision 2: review findings of the second review the new plan must fix (added 2026-12-03)

The second plan (package TASK-WF-designSpec-20261203-123603, merged to `integration` by the owner in pull request 1137 and archived after this plan passes its gate) was reviewed again. The report is `.dev/tasks/to-do/TASK-WF-designSpec-20261203-123603/reflect/REPORT.md` and the merged findings are `.dev/tasks/to-do/TASK-WF-designSpec-20261203-123603/reflect/adversarial/merged-output.md` (6 Blocking M2-01 to M2-06, 9 Medium M2-07 to M2-15, 5 Note M2-16 to M2-20; the three DECISION NEEDED points stay open and are not decided by this plan). The second plan already carries text meant to fix M2-01 to M2-06, written after the Augment review of pull request 1137 and not re-reviewed; the new plan keeps that text where it holds and fixes the rest. Two review comments of that pull request were still open when it was merged: the `_meta` pointer of Task 15 and the acceptance check for the Q6 gate of Task 15.

Blocking findings to fix:
- M2-01: the JSON file is published under the exact path of the report just published, tried once, never probed; a test covers a failed JSON publish followed by a same-second second run.
- M2-02: the ask-relay line is gated on a recorded Q6 answer; without one the open-session line only is built, and the acceptance criteria test both branches of that gate.
- M2-03: the text check "sweep file: not configured" belongs to the view task, not to the collector and command task; the command test asserts the reader state from a folder with no ancestor `.dev/sweeps`.
- M-04 style forward references: no acceptance criterion names tests of a later task; Task 16 re-runs the existing render and height tests.
- M2-05: the failed-read criteria carry the note "no age limit set" in both view tasks.
- M2-06: the V-8 hold covers only the line that enables the join, behind a constant `JOIN_ENABLED`; the group, fallbacks and later tasks ship without it.

Defects the new plan must not repeat (Medium and Note findings):
- M2-07: a skewed read is not last good; a test covers a skewed read followed by a failed read.
- M2-08: the "current" side of the last-good comparison names a real source in the observer, not a scope root it lacks.
- M2-09: the boundary grep keeps the design's exception for the file reader.
- M2-10: the sweep-file grid task depends only on the view tasks its cases need; only the ambiguous-join case waits for the join task.
- M2-11: the config bytes reach the worktree state; a worktree blocked by a filter driver keeps branch and origin None.
- M2-12: the join task's "no sweep data" test stays true after the later row-detail lines land.
- M2-13: a valid version-1 file whose rows lack `detail` reads as OK with unknown facts.
- M2-14: the reader bounds the number of folder entries it scans, not only the bytes it reads.
- M2-15: the skipped-read rule states what happens when the file is deleted, replaced or its previous read failed.
- M2-16: name a screen-only place for the ask-relay line, not `_meta`; `_meta` builds typed snapshot values and draws nothing.
- M2-17: the reader tests include missing and wrong-type `observed_at`.
- M2-18: the item-7 task says its wait for the data-source chain is deliberate.
- M2-19: the scale-grid inventory names `tests/observe/conftest.py` as the home of `make_rows` and `tests/observe/test_fixtures.py` as a caller.
- M2-20: fixture mode never reads the real sweep folder: the automatic folder search is off when a fixture is replayed.

## Revision 3

- Replaces package: TASK-WF-designSpec-20261203-132054 (archived under .dev/tasks/archive/TASK-WF-designSpec-20261203-132054/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-706/.dev/tasks/archive/TASK-WF-designSpec-20261203-132054/reflect/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 4

- Replaces package: TASK-WF-designSpec-20261203-133402 (archived under .dev/tasks/archive/TASK-WF-designSpec-20261203-133402/)
- Review report: /tmp/wf706_rereview_report.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
