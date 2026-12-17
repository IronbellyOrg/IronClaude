---
adversarial_status: partial
convergence_score: 1.0
unaddressed_invariants: [INV-001, INV-006, INV-016]
source_seed_brief: seed-brief.md
status_note: "Debate points all converged; three HIGH invariant findings are carried as prerequisites P-1, FR-14 and FR-9 and still need the owner or a sweep change."
---

<!-- Produced by /sc:adversarial. Base: Variant 2 (sonnet:analyzer, variant-2-sonnet-analyzer.md). Merge date: 2026-12-03. Plan: adversarial/refactor-plan.md (16 changes applied, 7 rejected changes not applied). -->

# SPEC: Observer follow-up for #706, owner decisions on items 1, 5 and 7

<!-- Source: base original (header), base modified: sources line extended for the sweep files read during the merge (Change 1) -->
Status: merged draft for owner decision. Date: 2026-12-03.
Sources read: seed-brief.md, enrichment/codebase-context.md, the debate files, and these code files: `src/superclaude/cli/observe/adapter.py`, `observe/view.py`, `sweep/models.py`, `sweep/report.py`, `sweep/classify.py`, `sweep/commands.py`.
Orca rule: no `orca` command was run. Every Orca-capability claim is tagged VERIFIED (file:line) or UNVERIFIED. A VERIFIED tag on an adapter line proves what the observer's code allows, not what installed Orca does.

## 1. Root cause of the blockage

<!-- Source: base modified (Change 1): premise corrected, the sweep writes no JSON file today (probe INV-001, INV-013) -->
The observer and the sweep were built on different premises. The observer reads Orca only through three fixed command shapes and refuses a growing list of verbs (`adapter.py:29-50`). The sweep reads Orca plus transcripts, contract files and git, and publishes one Markdown report; its JSON v1 object goes to standard output only and is never written to disk (`commands.py:155-210`, `commands.py:317-320`). Items 2 to 4 (per-session summary, issue and pull request links, named steps) need facts that only the sweep side has, or that nobody has yet. So the real question behind item 1 is two questions: "may the sweep also write its JSON as a file" and "may the observer read that file". Items 5 and 7 are separate: they ask whether the view may do or say more than it can prove.

Evidence table:

| Fact | Status and evidence |
|---|---|
| Observer runs only worker-list, the discovery probe and the question check | VERIFIED, repository only: `adapter.py:3-6`, `adapter.py:29-32` |
| A forbidden verb set exists and "only ever grows" | VERIFIED: `adapter.py:6`, `adapter.py:34-50` |
| No allow-listed verb opens or focuses a session | VERIFIED by absence: `adapter.py:29-50` |
| The sweep publishes only `<stem>.md` (temp file, then a hard link that never overwrites) | VERIFIED: `commands.py:155-210` |
| The JSON v1 object is printed to standard output only | VERIFIED: `commands.py:317-320` |
| Report names are `<ts>-sweep.md`, then `<ts>-sweep-N.md`; hidden `.<stem>.<pid>.tmp` files sit in the same folder | VERIFIED: `commands.py:157`, `commands.py:170`, `commands.py:184` |
| The output folder is per checkout root, `<root>/.dev/sweeps/` or below | VERIFIED: `commands.py:101-114` |
| JSON rows have `row_id` but no worktree path, branch, summary, links or steps | VERIFIED: `report.py:838-857` |
| Worktrees carry `path` and git flags, but no row id and no remote | VERIFIED: `report.py:858-877` |
| Orca rows have `row_id` `orca:<dispatch>`; person rows have `transcript:<sid>` | VERIFIED: `classify.py:934`, `classify.py:968` |
| Duplicate dispatches are merged into one row with a duplicate note | VERIFIED: `classify.py:553-570`, `classify.py:944-945` |
| Orca rows set only `lifecycle`, `health`, `result`; `freshness` is set only on `transcript:` rows | VERIFIED: `classify.py:935-937`, `classify.py:969` |
| `phase`, `approval`, `admission`, `evidence_packet`, `tests_review` are never set | VERIFIED by absence: no assignment in `src/superclaude/cli/sweep/` (grep); defaults at `models.py:239-248` |
| The nine #409 dimensions are "never JSON keys" (OQ-11) | VERIFIED: `models.py:237-238` |
| `asks` is an additive key, schema left at 1 (issue 980) | VERIFIED: `models.py:249-251`, `report.py:882-910` |
| `asks[].question` is full text, never cut | VERIFIED: `report.py:887-889` |
| `safety_net` is the ask relay's last complete scan and the ask delivery limit, not the sweep's scan | VERIFIED: `report.py:18-21`, `report.py:919-925` |
| `report_path` is written unsanitized | VERIFIED: `report.py:926` |
| The JSON says when the sweep was cut (`bound_reached`, `total_is_lower_bound`) | VERIFIED: `report.py:911-918` |
| View has a READ ONLY badge and a list of facts shown as unavailable | VERIFIED: `view.py:124`, `view.py:134`, `view.py:532` |
| An observer row's dispatch id is `""` when unlinked | VERIFIED: `view.py:240`, `view.py:480` |
| Observer's runtime dispatch id has the same form as the sweep's `<dispatch>` | UNVERIFIED (no runtime check) |
| Orca has a deep link, focus or activate verb | UNVERIFIED (#409 register; no command run) |
| Orca `worker-list` returns issue, pull request or branch per worker | UNVERIFIED |
| Orca provides a watcher-state feed | UNVERIFIED |
| Orca's stored project id reports the upstream repository for 25 older worktrees | UNVERIFIED here (source: project CLAUDE.md fork rule; no Orca command run) |
| Where a pull request link would come from (git remote, `gh`, contract) | UNVERIFIED |

## 2. Decisions

### 2.0 What this package delivers, and what it does not

<!-- Source: incorporated from probe INV-018 (Change 13) -->
With the recommended answers below, item 3 delivers an issue number and no pull request link, item 4 delivers one lifecycle word and no named steps, item 5 delivers a disclosure and a path to copy, and item 2 delivers machine wording built from `class`, `rule` and `evidence`, not plain English. The owner either approves that shortfall, or items 3 to 5 stay open. Any acceptance check that a pull request link renders, that a step shows a state colour, or that a person can open a session from the view fails under this package.

### 2.1 Item 1, data source

<!-- Source: base modified (Change 1: option (a) now needs the sweep to write a JSON file; Change 2: owner questions split into four, from V1 U-001 and debate S-003) -->
Options: (a) sweep JSON v1 plus new additive keys; (b) sweep JSON v2; (c) parse the human report; (d) observer collects its own data.

Recommended: (a). The sweep also writes `<stem>.json` beside the report, through the same atomic publish, and the observer reads the newest one (prerequisite P-1, section 3.1). The observer never runs the sweep.

Why (root cause view):
- (d) rebuilds transcript, contract and git readers inside the observer. That duplicates the sweep, breaks the Orca-only rule far more than reading one file, and gives two sources that can disagree.
- (c) ties the dashboard to report wording; any wording fix breaks it. Worst failure mode: silent misparse.
- (b) is a breaking change with no breaking cause. Nothing in items 2-4 renames or removes a key. The `asks` precedent shows additive keys at version 1 are the house practice (`models.py:249-251`).
- (a) is the smallest change that reaches the data. Its real costs are that the sweep gains a second published file and the observer gains a file source.

Cost: sweep side writes one JSON file per run and adds one per-row object plus one top-level `repository` key (FR-3, FR-9), plus tests; observer side adds one read-only file reader and a source line in the view. Estimate: small, two modules each side.
Risk: (1) the observer's "reads Orca only" statement becomes "Orca plus one sweep file", a rule change the owner must accept; (2) the file is a snapshot and can be much older than the 15 s Orca poll, and nobody is named to run the sweep (P-2); (3) the row-to-worker join is unverified at runtime and could fail to match (V-8); (4) the sweep package tests as read-only (`tests/sweep/test_readonly.py`), so the new write must go through the existing publish function.
Mitigations: show the file's age next to every sweep-derived fact; show "unknown" on a failed join; never let the sweep file overwrite an Orca-derived fact.
Unlocks: item 2 (deterministic summary), item 3 (issue number), item 4 (lifecycle word only). The pull request link source stays UNVERIFIED; the view shows "unknown".

Owner question (i), which source: "To show summaries, links and steps the dashboard needs facts that only the sweep has. Where should it get them?"
- (a) New fields in the sweep's version 1 JSON, which the sweep also saves as a file: old readers keep working. (Recommended)
- (b) A new version 2 JSON: every reader, including the ask relay, is updated first.
- (c) The observer reads the text report: breaks when the report wording changes.
- (d) The observer collects its own data: it gets its own transcript and git readers, and two copies of the rules can disagree.

Owner question (ii), the file boundary: "May the observer read one local file written by the sweep, besides Orca? It still runs no git commands and reads no transcripts."
- Yes: the "reads Orca only" rule becomes "reads Orca, plus the sweep's JSON file". (Recommended)
- No: items 2 to 4 stay blocked until the sweep's facts reach Orca some other way.

Owner question (iii), the dimension keys: "May the four dimensions the sweep fills (lifecycle, health, result, freshness) become JSON keys? This reverses the OQ-11 rule that they are report-only (`models.py:237-238`). Freshness is filled only for person sessions, so it reads unknown on every Orca row."
- Yes: the four values are added inside the new per-row object; item 4 can show the lifecycle word. (Recommended, because FR-10 needs `lifecycle`)
- No: OQ-11 stands; item 4 shows nothing new and stays blocked.

Owner question (iv), who runs the sweep: "The observer never runs the sweep. Who runs it, and how often?"
- A scheduled job: a new file at a fixed interval; the age limit is set from that interval.
- The coordinator, in its loop: fresh while the coordinator runs, stale when it stops.
- By hand only: sweep facts are often old; the view shows each fact's age and the note "no age limit set", and never labels them stale.
No recommendation: this is an operating fact only the owner can give.

### 2.2 Item 5, open a session from the view

<!-- Source: base modified (Change 10): the fallback adds the dispatch id, from debate C-006 and V1 FR-10 -->
Options: (a) a supported Orca mechanism, once verified; (b) disclose that the view cannot open sessions.

Recommended: (b) now, with (a) kept as a gated later change.

Why: the only evidence is absence. The allow-list has no open or focus verb (`adapter.py:29-50`, VERIFIED by absence) and an Orca deep link or focus verb is UNVERIFIED. An invented mechanism would break the rule "never present synthetic fields as Orca API fields". Even if a verb exists, running it is a new argv shape on a list gated by #727, and it changes Orca's window state, which the owner may or may not count as read-only.
Cost: very small. One line ("cannot open sessions from here"), one entry in the unavailable-facts list (`view.py:134` pattern), plus the session's worktree path as copyable text and its dispatch id (needs the FR-4 and FR-5 join).
Risk: low. The person does one manual step. Risk of choosing (a) now: high, a guess at an Orca verb.
Re-open condition: someone with Orca access records the exact verb and its output in `.dev/` evidence (V-9), and #727 rules that opening a session is allowed.

Owner question: "Orca has no confirmed way to open a session from outside. Should the view say so plainly and show the folder path and dispatch id to copy, or should we wait for a confirmed Orca command first?"
- Say so and show the path: ships now, no Orca change. (Option b, recommended)
- Wait for a confirmed command: the open-session feature waits until someone proves the command exists and you allow it. (Option a)

### 2.3 Item 7, recommendation text and watcher state

<!-- Source: base modified (Change 9: ask relay line from debate X-004; Change 10: facts-only kept, debate X-001) -->
Options: (a) navigation only, (b) read-only recommendation text; watcher state (c) show, (d) leave out.

Recommended: (a) and (d), plus one correctly named ask relay line.

Why for text: the sweep "recommends nothing" (sweep skill description). What exists is facts: `class`, `rule`, `evidence`, `policy`, `safe_to_close.reason` (`report.py:841-854`). Option (a) shows those facts verbatim and points to the row. Option (b) needs someone to write recommendation sentences, which is new product logic with a wrong-advice risk, and in the two-way future those sentences become action labels that #727 has not designed.
Why for watcher state: no verified source in the three allowed commands or the sweep JSON keys; an Orca watcher feed is UNVERIFIED. List "watcher state" with the unavailable facts, so a missing fact reads as unknown, not as healthy. The JSON's `safety_net` is the ask relay's scan (`report.py:18-21`), so it is shown only under its own name (FR-19), never as watcher health or sweep freshness.
Cost: (a) none beyond item 2-4 work; (d) one tuple entry; the ask relay line is one rendered row.
Risk: low. The owner may expect advice on screen; the facts-only view is less guiding.

Owner question: "Should the dashboard only show what each session is and why it needs a person, or also a sentence telling you what to do? And should it show watcher state, which has no known data source yet?"
- Facts only, no watcher: shows class, rule, evidence and policy as they are, plus "ask relay: last complete scan"; watcher listed as "unavailable". (Options a + d, recommended)
- Add advice sentences: someone must write and maintain them; a wrong sentence misleads. (Option b)
- Add watcher state: needs a new data source first; blocks until one exists. (Option c)

### 2.4 Read-only boundary

<!-- Source: base modified (Change 11): two labels replaced by one boundary, debate X-003 -->
Recommended boundary: read-only in this issue; stable ids only; no action code; #727 decides writing. #726 (2026-11-22) rules two-way later, and #727 gates all writing. The ids a later write path needs (`row_id`, dispatch id, worktree path) are already needed for items 2-5, so nothing extra is built.
Cost: none. Risk: a later retrofit of the action layer; accepted.

Owner question: "Keep the dashboard strictly look-only in this issue, with stable ids only and no action code, and let #727 decide writing?"
- Yes: no send, approve, dispatch, retry, merge or message path, and no disabled buttons. (Recommended)
- No, build the action layer now: buttons and confirmation without the #727 design, code #727 may throw away.

## 3. Requirements

<!-- Source: base modified (renumbered; Changes 1, 3 to 9, 12 applied; see merge-log.md) -->
Numbered so each is testable. [item n] refers to the issue's item numbering.

### 3.1 Prerequisites

<!-- Source: incorporated from probe INV-001, INV-013 and debate A-003 (Change 1) -->
- P-1 The sweep writes its JSON v1 object to `<stem>.json` beside `<stem>.md`, through the same temp-file-then-link publish (`commands.py:155-210`), and still prints it to standard output. A reader picks the newest file by modification time, never by name order (`-10` sorts before `-2`), and ignores `.tmp` files. `tests/sweep/test_readonly.py` still passes. Release gate (V-14).
- P-2 The owner names who runs the sweep and how often (question 2.1 (iv)). The age limit in FR-13 is set from that cadence. Release gate (V-14).

### 3.2 File and keys

<!-- Source: base FR-1, FR-2 kept with FR-2 modified (Change 1); FR-3 incorporated from debate C-003 (Change 12); FR-4 base FR-3 -->
- FR-1 The sweep JSON keeps `schema_version` 1 and every existing key with unchanged meaning and type; any added key is additive. A test loads a pre-change fixture and passes. [item 1]
- FR-2 The observer reads the newest sweep JSON file (P-1) from the sweep folder of one checkout root; it never starts `superclaude sweep run`, never runs git, and never opens transcripts. The file path is shown in the view's source line. [item 1]
- FR-3 New per-row fields live in one namespaced per-row object (name chosen at design time), each field with a source tag; the existing top-level `sources` key stays unchanged. Minority view (debate C-003): flat additive keys, as `asks` used. [items 1-4]
- FR-4 The per-row object holds `worktree_path` (string or null) so a row joins to a `worktrees[]` entry. A row with no match carries null and the view prints "unknown". [items 1-3, 5]

### 3.3 Join between observer rows and sweep rows

<!-- Source: incorporated from V1 FR-6 (corrected) and probe INV-008, INV-009, INV-010 (Change 5) -->
- FR-5 A sweep row with `row_id` `orca:<dispatch>` joins to the observer row with the same dispatch id. An empty or unknown dispatch id never joins. An observer row with no match shows every sweep fact as "unknown (no sweep row)". The join ships only after V-8.
- FR-6 The sweep already merges duplicate dispatches into one row with a duplicate note (`classify.py:553-570`, `classify.py:944-945`); the view shows that note on the row and adds no quarantine rule of its own.
- FR-7 The view compares `scope.runs` and `scope.root` with its own Runs and marks rows outside them "unknown (outside sweep scope)". It shows the observer and sweep row counts side by side and says when the sweep was cut (`bound_reached`, `total_is_lower_bound`, `report.py:911-918`).

### 3.4 Content for items 2 to 4

<!-- Source: FR-8 base FR-4 replaced (Change 3, probe INV-007); FR-9 base FR-5 replaced (Change 8, V1 FR-3, V3 FR-16 and FR-17, probe INV-016); FR-10 base FR-6 replaced (Change 4, probe INV-004) -->
- FR-8 The summary is one string built by a fixed rule from `class`, `rule` and `evidence`; no free text and no advice. `evidence` is machine wording (paths, ids, worker outcome), so item 2's "plain-English summary" is only partly met until a wording step is specified and the owner accepts it (section 2.0). Null renders as "unknown". [item 2]
- FR-9 The per-row object holds `branch` (string or null, read by the sweep, which already reads git) and `links` with `issue` and `pull_request`. An issue number is taken only when the branch matches exactly `<login>/issue-<N>`; it is labelled "from branch name" and never called a verified association. A URL is built only when the sweep's new top-level `repository` key, read from the `origin` remote, is `IronbellyOrg/IronClaude`; it is never taken from Orca's project id. Without `repository` no URL is shown. `pull_request` stays null until a source is verified (V-10); any supplied link must be HTTPS and match `repository`. [item 3]
- FR-10 Item 4 is BLOCKED: no producer exists for named steps (`phase` is never set). The view shows `lifecycle` as one coarse state word, with a text label so NO_COLOR and ASCII still read it. Later target, once a producer is verified: an ordered step list with a step id, an order, six states (`pending`, `running`, `blocked`, `succeeded`, `failed`, `unknown`), and success never implying acceptance, approval or passing tests. [item 4]

### 3.5 File safety, sanitizing and export

<!-- Source: FR-11, FR-13 incorporated from V3 FR-27 to FR-34, FR-40 reduced (Change 6, probe INV-002, INV-005, INV-011); FR-12 base FR-9; FR-14, FR-15 incorporated from V3 FR-36 to FR-39 (Change 7, probe INV-006, INV-015) with base FR-7 merged in -->
- FR-11 The observer opens the file once, checks on the opened handle that it is a regular file, and reads a bounded number of bytes from that handle. Duplicate JSON object keys reject the file. One bad row does not reject the file; that row's facts show "unknown". [item 1]
- FR-12 A failed read, parse error or schema mismatch shows "sweep data unavailable" as the read status and leaves every Orca-derived fact untouched; sweep facts then come only from last good data as FR-13 allows, or show "unknown". [item 1]
- FR-13 Every sweep-derived fact shows its age, computed from `collected.end`; a timestamp in the future shows "clock skew". After a failed read, the last good data stays visible only when an age limit is set: it is labelled stale, only for the Run scope it was read for, and it expires at the expiry derived from that limit. With no age limit set, nothing is kept after a failed read: the sweep facts show "unknown", and no fact is labelled stale. The size and age limits are set from the real sweep cadence (P-2) and from a 100-session fixture, not from numbers in this spec. [item 1]
- FR-14 Every string read from the file, including `report_path` and paths, passes the observer's sanitizer before display, export or log. [constraint]
- FR-15 Exports and logs use an allow-list of fields; the observer ignores unknown keys and the `asks` key. Question text stays on screen only, via the existing question channel. Error messages never quote file content. [constraint]

### 3.6 View for items 5 and 7

<!-- Source: FR-16 base FR-10; FR-17 base FR-11 modified (Change 10); FR-18 base FR-12; FR-19 incorporated from debate X-004 (Change 9); FR-20 base FR-13 -->
- FR-16 The view makes no Orca call beyond the three existing shapes; `FORBIDDEN_PREFIXES` is unchanged. A test asserts the allow-list equals today's. [items 5, 7, read-only]
- FR-17 The view shows "cannot open sessions from here", the copyable worktree path where known, and the dispatch id, and lists "open session" and "watcher state" with the unavailable facts. [items 5, 7]
- FR-18 Row detail shows `class`, `rule`, `evidence`, `policy` and `safe_to_close.reason` verbatim from the file, with no added advice sentence. [item 7]
- FR-19 The view shows `safety_net.last_scan_at` only as "ask relay: last complete scan" and `lapsed` only as an ask-delivery warning; it never calls either sweep freshness or watcher health. [item 7]
- FR-20 The READ ONLY badge stays on every screen. [read-only]

## 4. Constraints

<!-- Source: base original, with C-1 modified (Change 11) and C-5 modified (Change 14, probe INV-019) -->
- C-1 Read-only in this issue; stable ids only; no action code; #727 decides writing. No approve, dispatch, retry, merge or message path.
- C-2 Unknown is shown as unknown; no synthetic value is labelled as an Orca field. Sweep-derived facts are labelled as from the sweep file.
- C-3 Render at 160, 116 and 80 columns, with NO_COLOR and ASCII.
- C-4 Collector budget unchanged: 15 s interval, 15 s cycle, at most 5 calls per cycle (`adapter.py:57`). Reading a file adds no Orca call.
- C-5 Item 6 (scale tests) and the three guide fixes do not depend on any decision here and proceed in parallel. The scale grid (5/8/10 Runs by 50/80/100 sessions) also covers sweep-file cases: absent, stale, oversize and ambiguous join, at 160, 116 and 80 columns, NO_COLOR and ASCII (V-16).
- C-6 Installed primitives must not name `src/superclaude/` paths (project CLAUDE.md); this spec is not an installed primitive.

## 5. What stays blocked, honestly

<!-- Source: base modified (Change 16): rows for P-1, P-2 and the repository key added; item 4 fallback corrected to lifecycle only -->
| Item | Blocked on | Fallback if unanswered |
|---|---|---|
| 2 summary | answers to 2.1 (i) and (ii); P-1; plain wording not specified | machine-wording summary (FR-8), or "unknown" |
| 3 links | answers to 2.1; P-1; the `repository` key; pull request source UNVERIFIED | issue number "from branch name", no URL without `repository`, pull request "unknown" |
| 4 steps | answer to 2.1 (iii); no step producer exists | `lifecycle` word only (FR-10) |
| 5 open session | an Orca verb that is UNVERIFIED, plus #727 | disclose, show path and dispatch id |
| 7 text, watcher | answer to 2.3; watcher source UNVERIFIED | facts only, ask relay line, watcher unavailable |
| P-1 JSON file | a sweep change (`<stem>.json` beside the report) | the observer has nothing to read; items 2 to 4 stay blocked |
| P-2 sweep runner | owner answer to 2.1 (iv) | every sweep fact shows its age and "no age limit set"; none is labelled stale; after a failed read the facts show "unknown" |
| `repository` key | a sweep change reading `origin` | no issue URL, number only |

If the owner answers 2.1 with (a), yes, yes and names a runner, items 2-4 can be specified with no further owner decision except the two source gaps above (pull request link, step producer), which are design-time findings, not owner choices.

## 6. Verification list

<!-- Source: base modified (Change 15: V-1, V-4 extended, V-11 to V-15 added from V1 U-002, V3 V-9, debate A-003 to A-005; Change 14: V-16 from probe INV-019) -->
Each line is a check that can fail.

- V-1 Run the sweep test suite and an old-fixture reader test: every v1 key present with the same type and meaning (FR-1). `uv run pytest tests/sweep -q`.
- V-2 Grep the observer package for `subprocess`, `git`, `transcript`, `sweep run`: the only new hit is the file reader (FR-2).
- V-3 Test: a row with `worktree_path` null renders "unknown"; a row with a path renders it (FR-4, FR-17).
- V-4 Test: a file whose `asks` hold a marker string; assert the marker appears in no export, snapshot or log, only possibly on screen via the existing channel (FR-15).
- V-5 Test: a file aged past the limit shows "stale"; a future `collected.end` shows "clock skew"; malformed JSON or duplicate keys show "sweep data unavailable" and Orca facts still render; a failed read after a good read, with no age limit set, shows the sweep facts as "unknown" at once, keeps no last good fact on screen and labels no fact "stale", while the same failure with a limit set shows the last good facts labelled "stale" until the expiry and then "unknown" (FR-11 to FR-13).
- V-6 Test: the adapter's allowed argv shapes and `FORBIDDEN_PREFIXES` equal a stored copy (FR-16).
- V-7 Render tests at 160, 116, 80 columns with NO_COLOR and ASCII; the lifecycle word reads by text alone (FR-10, C-3).
- V-8 Resolve the row-to-worker join: confirm that the observer's dispatch id at runtime has the form the sweep uses in `orca:<dispatch>` (`classify.py:934`), and that an empty id never joins; record the answer before FR-5 ships.
- V-9 Record in evidence (command transcript, by someone with Orca access) whether any open, focus or deep-link verb exists before option 2.2 (a) is reopened.
- V-10 Confirm with a read of the sweep code where a pull request link could come from; if none, `pull_request` stays null (FR-9).
- V-11 A grep test: `adapter.py` gains no Orca template beyond today's three (FR-16).
- V-12 Test: a string with terminal control sequences in `report_path`, a path and `evidence` is sanitized before display, export and log (FR-14).
- V-13 Inventory every sweep report section against a JSON key; each is mapped, named as an intended omission, or listed as blocked. "Same facts as the sweep" is claimed only for mapped sections.
- V-14 P-1 and P-2 are release gates: the JSON file exists beside a real report, the newest-file rule passes a `-2`/`-10` and `.tmp` fixture, and the runner is named.
- V-15 Run every other reader of the sweep JSON, starting with the ask relay, against a file with the new keys; each still passes.
- V-16 The item 6 scale grid includes the sweep-file cases of C-5 (absent, stale, oversize, ambiguous join).

## 7. Recommended package to the owner

<!-- Source: base modified (Change 16, debate S-003): package extended with questions 2.1 (ii) to (iv) and the shortfall approval -->
Answer in one line: 1a, file yes, dimensions yes, runner = <name and interval>, 5b, 7 a+d, read-only boundary yes, shortfall accepted. Effect: the sweep also saves its JSON as a file, the observer reads the newest one, the sweep adds additive fields in one per-row object plus a `repository` key, the view shows an issue number, a lifecycle word and a deterministic summary, says it cannot open sessions and shows facts only, and nothing writes until #727. Items 6 and the three guide fixes proceed regardless.
