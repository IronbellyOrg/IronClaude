# SPEC: Observer follow-up for #706, owner decisions on items 1, 5 and 7

Variant: 2 (analyzer, root-cause and evidence). Date: 2026-12-03. Status: draft for owner decision.
Sources read: seed-brief.md, enrichment/codebase-context.md, and these code files: `src/superclaude/cli/observe/adapter.py` (lines 1-80), `src/superclaude/cli/sweep/models.py` (226-252), `src/superclaude/cli/sweep/report.py` (809-927), `src/superclaude/cli/observe/view.py` (grep: lines 124, 134, 532).
Orca rule: no `orca` command was run. Every Orca-capability claim is tagged VERIFIED (file:line) or UNVERIFIED.

## 1. Root cause of the blockage

The observer and the sweep were built on different premises. The observer reads Orca only through three fixed command shapes and refuses a growing list of verbs (`adapter.py:29-50`). The sweep reads Orca plus transcripts, contract files and git, and writes a file (`report.py:809-927`). Items 2 to 4 (per-session summary, issue and pull request links, named steps) need facts that only the sweep side has, or that nobody has yet. So the real question behind item 1 is not "which format" but "may the observer read one file the sweep wrote". Items 5 and 7 are separate: they ask whether the view may do or say more than it can prove.

Evidence table (all VERIFIED unless noted):

| Fact | Evidence |
|---|---|
| Observer runs only worker-list, the discovery probe and the question check | `adapter.py:29-32`, docstring lines 3-7 |
| A forbidden verb set exists and "only ever grows" | `adapter.py:34-50`, docstring line 7 |
| No allow-listed verb opens or focuses a session | `adapter.py:29-50` (absence) |
| Sweep JSON is `schema_version` 1 with fixed keys, rows have `row_id` but no worktree path | `report.py:815-857` |
| Worktrees carry `path` but no row id | `report.py:858-877` |
| The nine #409 dimensions exist on `SessionRow` but are "never JSON keys" | `models.py:237-248` |
| `asks` is an additive key, schema left at 1 (issue 980) | `models.py:249-251`, `report.py:882-910` |
| `asks[].question` is full text, never cut | `report.py:887-889` |
| View already has a READ ONLY badge and a list of facts shown as unavailable | `view.py:124`, `view.py:134`, `view.py:532` |
| Issue and pull request links, per-session summary, named steps are in no JSON key | `report.py:815-927` (absence) |
| How the sweep `row_id` maps to an observer worker identity | UNVERIFIED (`models.py:236` declares the field only; derivation not read) |
| Orca has a deep link, focus or activate verb | UNVERIFIED (#409 register line 71, per the context note; not re-read here) |
| Where a pull request link would come from (git remote, `gh`, contract) | UNVERIFIED |

## 2. Decisions

### 2.1 Item 1, data source

Options: (a) sweep JSON v1 plus new additive keys; (b) sweep JSON v2; (c) parse the human report; (d) observer collects its own data.

Recommended: (a), read as a file the sweep already wrote, never by running the sweep.

Why (root cause view):
- (d) rebuilds transcript, contract and git readers inside the observer. That duplicates the sweep, breaks the Orca-only rule far more than reading one file, and gives two sources that can disagree.
- (c) ties the dashboard to report wording; any wording fix breaks it. Worst failure mode: silent misparse.
- (b) is a breaking change with no breaking cause. Nothing in items 2-4 renames or removes a key. The `asks` precedent shows additive keys at version 1 are the house practice (`models.py:249-251`).
- (a) is the smallest change that reaches the data. Its one real cost is that the observer gains a file source.

Cost: sweep side adds up to four keys per row (section 3, FR-3 to FR-6) plus tests; observer side adds one read-only file reader and a source line in the view. Estimate: small, two modules each side.
Risk: (1) the observer's "reads Orca only" statement becomes "Orca plus one sweep file", which is a rule change the owner must accept; (2) the file is a snapshot, so it can be older than the 15 s Orca poll; (3) the row-to-worker join is UNVERIFIED and could fail to match.
Mitigations: show the file's `observed_at` age next to every sweep-derived fact; show "unknown" on a failed join; never let the sweep file overwrite an Orca-derived fact.
Unlocks: item 2 (summary key), item 3 (issue and pull request link keys), item 4 (step list key). Residual that stays UNVERIFIED: the pull request link source. If no source exists the view shows "unknown" (compatible with the "unknown is shown as unknown" constraint).

Owner question (plain English): "The observer today reads only Orca. To show summaries, links and steps it must read one file that the sweep writes. May the observer read that file, and may the sweep add new fields to it without a new version?"
- Yes: the observer reads the latest sweep file; the sweep adds fields; old readers keep working. (Option a)
- Yes, but as a new version 2: same, but the file is renamed to version 2 and every reader is updated. (Option b)
- No, the observer collects its own data: the observer gets its own transcript and git readers. (Option d)
- No, the observer reads the text report: the dashboard parses the report text; breaks when wording changes. (Option c)

### 2.2 Item 5, open a session from the view

Options: (a) a supported Orca mechanism, once verified; (b) disclose that the view cannot open sessions.

Recommended: (b) now, with (a) kept as a gated later change.

Why: the only evidence is absence. The allow-list has no open or focus verb (`adapter.py:29-50`) and #409 lists deep links as unverified. An invented mechanism would break the rule "never present synthetic fields as Orca API fields". Even if a verb exists, running it is a new argv shape on a list that is gated by #727, and it changes Orca's window state, which the owner may or may not count as read-only.
Cost: very small. One line in the view, one entry in the unavailable-facts list (`view.py:134` pattern), plus showing the session's worktree path as plain text a person can copy (needs the FR-3 join).
Risk: low. The person does one manual step. Risk of choosing (a) now: high, a guess at an Orca verb.
Re-open condition: someone with Orca access records the exact verb and its output in `.dev/` evidence (VERIFIED with a command transcript), and #727 rules that opening a session is allowed.
Unlocks: item 2 gains a "where to go" line (the path); nothing else is blocked either way.

Owner question: "Orca has no confirmed way to open a session from outside. Should the view say so plainly and show the folder path to copy, or should we wait for a confirmed Orca command first?"
- Say so and show the path: ships now, no Orca change. (Option b)
- Wait for a confirmed command: the open-session feature waits until someone proves the command exists and you allow it. (Option a)

### 2.3 Item 7, recommendation text and watcher state

Options: (a) navigation only, (b) read-only recommendation text; watcher state (c) show, (d) leave out.

Recommended: (a) and (d).

Why for text: the sweep "recommends nothing" (sweep skill description). What exists is facts: `class`, `rule`, `evidence`, `policy`, `safe_to_close.reason` (`report.py:840-854`). Option (a) shows those facts verbatim and points to the row, no new sentence. Option (b) needs someone to write recommendation sentences, which is new product logic with a wrong-advice risk, and in the two-way future those sentences become action labels that #727 has not designed.
Why for watcher state: no verified source in the three allowed commands or the sweep JSON keys (`report.py:815-927` has none). Showing it means inventing one. Instead list "watcher state" with the other unavailable facts, so a missing fact reads as unknown, not as healthy.
Cost: (a) none beyond item 2-4 work; (d) one tuple entry.
Risk: low. Residual: the owner may expect advice on screen; the facts-only view is less guiding.
Unlocks: item 4 colours come from `class`/`phase` facts, not from advice text; nothing in items 2-4 waits on this.

Owner question: "Should the dashboard only show what each session is and why it needs a person, or also a sentence telling you what to do? And should it show watcher state, which has no known data source yet?"
- Facts only, no watcher: shows class, rule, evidence and policy as they are; watcher listed as "unavailable". (Options a + d)
- Add advice sentences: someone must write and maintain them; a wrong sentence misleads. (Option b)
- Add watcher state: needs a new data source first; blocks until one exists. (Option c)

### 2.4 Read-only rule

Options: (a) keep read-only; (b) prepare for two-way.

Recommended: (a). #726 (2026-11-22) rules two-way later, and #727 gates all writing. Building action seams before #727 settles confirmation, identity and audit would guess at that design. The identifiers needed later (`row_id`, worktree path) are already needed for items 2-4, so nothing extra is built.
Cost: none. Risk: a later retrofit of the action layer; accepted. Unlocks: removes any need to ask the owner about writes inside #706.

Owner question: "Keep the dashboard strictly look-only until #727 is finished?"
- Yes: no send, approve, dispatch, retry, merge or message path. (Option a)
- No, prepare the action layer now: builds buttons and confirmation without the #727 design. (Option b)

## 3. Requirements

Numbered so each is testable. Items marked [ITEM n] belong to the issue's item numbering.

- FR-1 The sweep JSON keeps `schema_version` 1 and every existing key with unchanged meaning; any added key is additive. A test loads a pre-change fixture and passes. [item 1]
- FR-2 The observer reads the sweep JSON from a file path only; it never starts `superclaude sweep run`, never runs git, and never opens transcripts. The path is shown in the view's source line. [item 1]
- FR-3 Each sweep row gains `worktree_path` (string or null) so a row joins to a `worktrees[]` entry. A row with no match carries null and the view prints "unknown". [items 1-3]
- FR-4 Each sweep row gains `summary` (one string or null, sanitized, length-bound declared in the spec at design time). Null renders as "unknown", never as an empty string. [item 2]
- FR-5 Each sweep row gains `links` with `issue` and `pull_request`, each a URL or null. The issue number may be derived from the branch name only where the branch matches `<login>/issue-<N>`; otherwise null. A pull request URL is shown only if a source is verified; else null. [item 3]
- FR-6 Each sweep row gains `steps`, an ordered list of `{name, state}` where `state` is one of a closed set the spec lists (it must include "unknown"). The view maps state to colour and to a text label so NO_COLOR and ASCII still distinguish them. [item 4]
- FR-7 The observer ignores unknown keys and the `asks` key. Question text is never copied into the record or snapshot; it stays on screen only, via the existing question channel. [constraint]
- FR-8 Every sweep-derived fact is labelled with its age from `observed_at`. A file older than a declared limit (set at design time) shows "stale" instead of values. [item 1 risk]
- FR-9 A failed read, parse error or schema mismatch shows "sweep data unavailable" and leaves every Orca-derived fact untouched. [item 1 risk]
- FR-10 The view makes no Orca call beyond the three existing shapes; `FORBIDDEN_PREFIXES` is unchanged. A test asserts the allow-list equals today's. [items 5, 7, read-only]
- FR-11 The view states that it cannot open sessions, shows the copyable worktree path where known, and lists "open session" and "watcher state" with the unavailable facts. [items 5, 7]
- FR-12 Row detail shows `class`, `rule`, `evidence`, `policy` and `safe_to_close.reason` verbatim from the file, with no added advice sentence. [item 7]
- FR-13 The READ ONLY badge stays on every screen. [read-only]

## 4. Constraints

- C-1 Read-only until #727 is done; no approve, dispatch, retry, merge or message path.
- C-2 Unknown is shown as unknown; no synthetic value is labelled as an Orca field. Sweep-derived facts are labelled as from the sweep file.
- C-3 Render at 160, 116 and 80 columns, with NO_COLOR and ASCII.
- C-4 Collector budget unchanged: 15 s interval, 15 s cycle, at most 5 calls per cycle (`adapter.py:57`, context note). Reading a file adds no Orca call.
- C-5 Items 6 (scale tests) and the three guide fixes do not depend on any decision here and proceed in parallel.
- C-6 Installed primitives must not name `src/superclaude/` paths (project CLAUDE.md); this spec is not an installed primitive.

## 5. What stays blocked, honestly

| Item | Blocked on | Fallback if unanswered |
|---|---|---|
| 2 summary | owner answer to 2.1 and the summary text source | show "unknown" |
| 3 links | answer to 2.1; pull request source UNVERIFIED | issue link from branch name, pull request "unknown" |
| 4 steps | answer to 2.1; the step list and its source are not defined | show `phase`/`lifecycle` text only |
| 5 open session | an Orca verb that is UNVERIFIED, plus #727 | disclose, show path |
| 7 text, watcher | answer to 2.3; watcher source UNVERIFIED | facts only, watcher unavailable |

If the owner answers 2.1 with (a), items 2-4 can be specified with no further owner decision except the two source gaps above (pull request link, step list), which are design-time findings, not owner choices.

## 6. Verification list

Each line is a check that can fail.

- V-1 Run the sweep test suite and an old-fixture reader test: every v1 key present and unchanged (FR-1). `uv run pytest tests/sweep -q` (path to confirm at design time).
- V-2 Grep the observer package for `subprocess`, `git`, `transcript`, `sweep run`: the only new hit is the file reader (FR-2).
- V-3 Test: a row with `worktree_path` null renders "unknown"; a row with a path renders it (FR-3, FR-11).
- V-4 Test: file with `asks` containing a marker string; assert the marker appears in no record, snapshot or log, only possibly on screen via the existing channel (FR-7).
- V-5 Test: sweep file aged past the limit shows "stale"; malformed JSON shows "sweep data unavailable" and Orca facts still render (FR-8, FR-9).
- V-6 Test: the adapter's allowed argv shapes and `FORBIDDEN_PREFIXES` equal a stored copy (FR-10).
- V-7 Render tests at 160, 116, 80 columns with NO_COLOR and ASCII; every step state is distinguishable by text alone (FR-6, C-3).
- V-8 Resolve the row-to-worker join (UNVERIFIED in section 1): read how `row_id` is built in the sweep and what identity the observer's worker-list rows carry; record the answer before FR-3 is built.
- V-9 Record in evidence (command transcript, by someone with Orca access) whether any open, focus or deep-link verb exists before option 2.2(a) is reopened.
- V-10 Confirm with a read of the sweep code where a pull request link could come from; if none, FR-5 stays null for pull requests.

## 7. Recommended package to the owner

Answer with four letters: 1a, 5b, 7 a+d, read-only a. Effect: the observer reads one sweep file, the sweep gains additive fields, the view says it cannot open sessions and shows facts only, nothing writes until #727.
