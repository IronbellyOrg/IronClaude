---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-revisionRequest2-20261130-223045
version: "1"
priority: Medium
created_date: "2026-11-30"
---

# Bring the issue 761 gap-coverage draft up to date, up to the second findings stop

Source: ./source.md
Goal: The draft `.dev/issues/761/gap-coverage-761.draft.md` states every verdict, state, owner and slot as the sources stand at the new read time (GitHub at 2026-11-30 and IronClaude `origin/integration` pinned below), its register, summary, conflicts and change log agree with its entries, the branch sits on the pinned `origin/integration`, and the session has printed the new G2 summary with the new draft hash and stopped. Nothing is committed, pushed, commented or filed.

## Constraints

- The one deliverable is the draft, called "the draft" below, at `.dev/issues/761/gap-coverage-761.draft.md`. It starts at sha256 `b3c0bbadc44118a78c2c7be57d0ac9811704a8c5d638ba9f44cf06fc07e1f19c` (2372 lines). Besides the draft a task may write only files under `./artifacts/` of this package. It never touches the story file, `requirements.md`, `.dev/iterations`, `.dev/releases`, `.dev/issues/761/next-steps.md`, or the closed package of the first plan (TASK-WF-designRev1-20261129-030455, now in done/). The first plan's G2 snapshot is valid only for the hash above and is replaced by this plan's.
- Spec and rules: the first plan's design (`./source.md` here quotes it; its text is the file `source.md` of the first plan, sections 3.1 to 3.6, 4 and 9) and its Constraints still govern the draft's form: the eleven bold fields of an entry in the order `premise`, `claims`, `coverage`, `cover items`, `state`, `remaining`, `story mapping`, `simplification`, `conflicts`, `owner decision`, `re-check when`; citations by register ID `S-nn`; claim IDs `GN.cM`; the verdict words `fully`, `partly`, `not at all`, `n/a`; the state words `built`, `built, not wired`, `planned-scheduled`, `planned-unscheduled`, `decided`, `none`; the roles owner, dependant, neighbour, ruling. The roll-up is mechanical: `fully` only if every live sub-claim is fully covered, `not at all` only if none is covered, otherwise `partly`; an equal-rank conflict caps at `partly`; a stale-premise sub-claim leaves the roll-up with the words `premise stale: <evidence>`. `built` needs a merged pull request (number, merge SHA, date) and the behavior present and wired at a commit that was read, with path and line. `fully` needs, for every live sub-claim, an owner issue or ruling whose quoted text would close it if done as written (default O-2: no built cover is needed), no unresolved equal-or-higher-rank conflict and no support resting only on a `volatile` source. Rank of sources: R37 and R38 and code first; other R rules; the story's Decided block (it fixes which issue is cited, never the verdict); covering-issue text and tracked design and contract text; proposals; Iteration 4 plan text; earlier drafts.
- Two baselines. Every line number already in the draft stays a citation at the baseline `44e877319` and is not rewritten. A fact read after the baseline is cited as a post-baseline read with the pinned commit `02076ed80ce47ac078d15bfacec47827b6722953` (called the pin, `origin/integration` as fetched at 2026-11-30T21:15Z, 40 commits after `44e877319`), the path and line, and the read time (UTC, from `date -u`). Reads at the pin use `git show <pin>:<path>`, `git grep -n <pattern> <pin> -- <path>` and `git diff 44e877319 <pin> -- <path>`; they never depend on what is checked out. The codegraph index covers the checkout at `44e877319` and does not cover the pin (`./artifacts/codegraph-grounding.md`), so those reads use git.
- A verdict, state, owner or slot changes only when a source read in this run changes it. A closed issue with a merged pull request is `built` only for what the pull request's code shows at the pin; the closing comment of #891 says that eight of its criteria were not tied to source files and that live behavior was not run, so each criterion of #891 that a gap leans on is checked against the pin before any `built`. What is not read stays `UNVERIFIED` and never raises a verdict.
- Read-only commands such as: `gh issue view`, `gh pr view`, `gh issue list`, `gh search issues`, `gh api` GET, `gh project item-list`, `gh project field-list`, `git show`, `git grep`, `git log`, `git diff`, `git status`, `git fetch origin`, `sha256sum`, `date -u`, Read, Grep, Glob, and the commands the tasks use: `awk`, `head -c -1`, `grep -o`, `grep -c`, `diff`, `git rev-parse`, `git merge-base`, and `git merge --ff-only` only in Task 15 (MC-03). Every `gh` call names its repository (`--repo IronbellyOrg/<repo>`, a `repos/IronbellyOrg/<repo>/...` path, or `--owner IronbellyOrg`); the only IronbellyGroup reads allowed beside that rule are three: `gh repo list IronbellyGroup --limit 1000`, a GET of `orgs/IronbellyGroup` (`gh api orgs/IronbellyGroup --jq '{public_repos, total_private_repos, owned_private_repos}'`) and a GET of `repos/IronbellyGroup/<repo>/issues` (MC-03). Nothing touches `SuperClaude-Org/SuperClaude_Framework`. No GitHub write of any kind, no commit, no push. The only `git add` is `git add .dev/tasks`; the draft, `.dev/issues/` and `.claude/` are never staged. The one non-read git change is the fast-forward of Task 15.
- Section markers and resume safety. Every replaceable part of the draft sits between an opening marker line and a closing marker line, each an invisible HTML comment line whose text is `section:ID` and `/section:ID`; ids are `header`, `register`, `summary`, `gap-1` to `gap-18`, `simplification`, `conflicts`, `story-lines`, `search-scope`, `end`. A task replaces its sections by ID and never appends a second copy. Section hash: the sha256 of the lines strictly between the opening and the closing marker line, joined by newlines with no trailing newline (awk prints the lines between the markers and `head -c -1` drops the last newline before `sha256sum`); this reproduces the `header` value `c69f833d...` of the last line of the first plan's hash file, and Task 1 checks that before it trusts the script. `./artifacts/draft-hashes.txt` holds one line per task that writes the draft, appended as its last action, `T<n> whole=<sha256 of the file> section:<id>=<sha256> ...` for every section. Every task after Task 1 starts by recomputing the hashes and comparing them with the last line: a section outside the task's `Writes` list must be equal; a section inside it may differ (a crashed attempt); any other difference, or a missing or unreadable hash file, stops the run for Clay. The `register` section is exempt only for appended rows (rows hashed earlier unchanged) and for the rows a task lists in `Writes`.
- Register rows: reuse an existing `S-nn` row and add a row only for a source that has none, numbered from `S-240`; a source never has two rows. Entry citations of a new fact use the new row.
- Change-log feed: every task that changes the draft appends one record per change to `./artifacts/change-feed.md` (source, what changed, the entries and sections edited, read time) and one record `no change: <gap or row>, <reason>` per entry it examined and left as it was. Every record starts with a type tag: `change`, `no change`, `queue` (a note queued for a later task) or `fast-forward` (the Task 15 record). Task 17 turns the `change` and `fast-forward` records into the change log, and the one-to-one check of Tasks 17 and 19 is defined over the `change` and `fast-forward` records together (MC-01, N1). The feed holds no findings of its own.
- The STOP string, byte for byte wherever this plan says so: `STOP at G2: no git add, commit, push, comment or filing until Clay types go in this session`. The draft's header status line keeps that wording and is not changed by any task. Beside every copy of the STOP string (the draft status line, the printed summary, `g2-summary.txt`) stays the scope line: `.dev/tasks` is staged by repository rule and is not a breach of this STOP; every other path stays unstaged until Clay's go. The go that unlocks publish steps P1 to P5 is relayed by the supervising session on Clay's delegation; it approves one draft hash; publish steps, the pull request and the comment on #761 are out of this plan.
- Every fact a task needs is named in the task; no task relies on another task's chat output. A task that uses an ID from another task reads it from the draft or from `./artifacts/`.

## Phase 1: Second baseline, hash tooling and register re-compare

## Task 1: Set up the hash tooling, the second-baseline header line and the map of changed cited files

Writes: `header`, `./artifacts/section-hashes.sh`, `./artifacts/draft-hashes.txt`, `./artifacts/changed-cited-files.tsv`, `./artifacts/change-feed.md`.

Write `./artifacts/section-hashes.sh`, a bash script that takes the draft path and prints `whole=<sha256> section:<id>=<sha256> ...` for the 26 section ids of the Constraints (`header`, `register`, `summary`, `gap-1` to `gap-18`, `simplification`, `conflicts`, `story-lines`, `search-scope`, `end`) using the section hash rule given there. Run it on the draft and check that the `whole=` value equals `b3c0bbadc44118a78c2c7be57d0ac9811704a8c5d638ba9f44cf06fc07e1f19c` and that the `header` value equals `c69f833d915eecd37ca4080621e1aedb080dd1d6760c390d79f825e6c24a2ea8`; if either differs, stop for Clay. Write the first line `T0 <that output>` to `./artifacts/draft-hashes.txt`. Run `git fetch origin` and `git rev-parse origin/integration`; the pin is `02076ed80ce47ac078d15bfacec47827b6722953`: if `origin/integration` has moved past it, run `git log --oneline <pin>..origin/integration` and `git diff --name-only <pin> origin/integration`, and if any path the draft cites is in that list, stop for Clay with the list; if no cited path changed, keep the pin and record the newer commit in the feed. Build `./artifacts/changed-cited-files.tsv`: take every repo-relative path the draft cites in backticks (the 225 paths of `grep -o` over the draft), intersect it with `git diff --name-only 44e877319 <pin>`, and for each path in the intersection write one tab-separated row `path<TAB>commit(s) that changed it between the baseline and the pin<TAB>the gap-N sections and the register rows that cite it` (find the sections by `grep -n` of the path against the section line ranges that `grep -n` gives for the opening marker lines). Add to the `header` section one line after the line that starts `baseline IronClaude:`: `post-baseline reads: IronClaude origin/integration at 02076ed80ce47ac078d15bfacec47827b6722953 (fetched 2026-11-30T21:15Z, 40 commits after 44e877319; read with git show and git grep; line numbers elsewhere in this document stay at 44e877319)`. Do not touch the status line or the scope line of the header. Append the `T1` hash line.

Acceptance criteria:
- `./artifacts/draft-hashes.txt` holds a `T0` line whose `whole=` equals the original hash and a `T1` line equal to the script's output on the draft as it now stands.
- `./artifacts/changed-cited-files.tsv` lists every path of the intersection with its commits and citing sections; it names at least `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_pipeline/stage_predicates.py` and `src/superclaude/core/WORKER-CONTRACT.md`, each with its gap sections.
- The `header` section holds the post-baseline line with the pin and its status line is byte-equal to the original.
- Only the `header` section differs from the original draft (the other 25 of the 26 section hashes of `T1` equal those of `T0`).

## Task 2: Re-compare every register row with GitHub and update the six rows that moved

Depends on: Task 1

Writes: `register`, `./artifacts/register-recompare.tsv`, `./artifacts/change-feed.md`, `./artifacts/draft-hashes.txt`.

For every row of the `register` section that names an issue, pull request, board or list read (the kinds `issue`, `pull request`, `issue comment`, `board list`, `issue list`, `issue reads`, `issue searches`; the 239 rows of the draft, about 130 of them), read the current state with `gh api repos/IronbellyOrg/<repo>/issues/<n>` (state, `state_reason`, `updated_at`, `comments`), `gh api repos/IronbellyOrg/<repo>/pulls/<n>` for pull requests (state, merged, `merge_commit_sha`, `merged_at`), and write one row per source to `./artifacts/register-recompare.tsv` with the recorded revision, the current value, `same` or `changed`, and the read time. Re-run the list and board reads of the rows S-197, S-203, S-208, S-225 and S-226 with the commands those rows record, and write the new count and total next to the old ones (the board had 332 items and has 341 at 2026-11-30; the IronClaude open-issue list had 142). Re-run both commands of S-196 (the `gh repo list` and the GET of `orgs/IronbellyGroup`) before the read of S-197, because S-197 reads the repositories that S-196 lists (MC-03). Update the rows S-43 (#891: CLOSED completed 2026-11-30T19:28:33Z), S-63 (#698: CLOSED completed 2026-11-29T14:05:24Z), S-113 (#766: CLOSED completed 2026-11-30T20:15:04Z), S-137 (#442: CLOSED completed 2026-11-30T02:57:31Z), S-147 (#825: OPEN, `updated_at` 2026-11-29T21:26:27Z) and S-235 (#468: OPEN, `updated_at` 2026-11-30T03:05:47Z) in place: the revision and state columns show the new value, and the note keeps the old text and adds `Re-read 2026-11-30T<time>Z: <what changed; closing comment or new comments read, quoted in the first 300 characters>`. For any other row that the table shows as `changed`, do the same. Rows that are `same` get no edit. Do not edit any gap entry in this task; every entry that cites a changed row is listed in the feed for Tasks 7 to 14.

Acceptance criteria:
- `./artifacts/register-recompare.tsv` has one row for each issue, pull request, comment, board and list row of the register, each marked `same` or `changed`, and its `changed` rows include S-43, S-63, S-113, S-137, S-147 and S-235.
- Each of those six register rows shows the new state and `updated_at` and a `Re-read 2026-11-30` note, and no other register row differs from the original except rows the table shows as `changed`.
- The board count and the open-issue count are recorded with limit, count and total.
- Every gap-N section is byte-equal to its `T1` hash.

## Task 3: Screen every issue and pull request created since the draft's read and add rows for the ones that matter

Depends on: Task 2

Writes: `register`, `./artifacts/new-sources-screen.md`, `./artifacts/change-feed.md`, `./artifacts/draft-hashes.txt`.

List every issue and pull request created in IronClaude, Coder, IronOrca and IronFlow after 2026-11-29T03:31Z (`gh api 'repos/IronbellyOrg/<repo>/issues?state=all&since=2026-11-29T03:00:00Z&per_page=100' --paginate`, keep `created_at` after 2026-11-29T03:31Z; the first pass found #939, #942, #943, #949 to #957 and pull requests #935 to #953 in IronClaude and none elsewhere) and every board item added since (`gh project item-list 2 --owner IronbellyOrg --limit 1000 --format json`, compare with the 332 items the draft saw; record limit, count and total). Read the body of each new issue in full (not the title only) and, for each pull request that merged, its title, body and file list. Write `./artifacts/new-sources-screen.md`: one record per source with its number, title, state, `created_at`, the gap numbers and sub-claim IDs it touches or `none`, the sentence of its body that decides this (quoted), and whether it is a cover item, a dependant, a neighbour or unrelated. The sources the revision request names are #957 (plan approval by exception, likely gaps 2 and 9), #949 (a second coordinator left in the new worktree, likely gaps 5 and 16), #950 (a Stop hook for workers, likely gaps 12 and 15), #954 (keep each worker's return contract, likely gaps 12 and 15), #943 (claim-status does not check that the issue is open, gaps 3 and 10), #939, #942, #955 and #956 (screen; likely none) and the open pull requests #951, #952 and #953. Add one register row from `S-240` on for each new source that a gap entry will cite as cover, dependant or neighbour (kind, repo, number, URL, state at read time, `updated_at` as revision, read time, note with what was read). Do not edit any gap entry in this task; list in the feed, per new source, the entries it must change.

Acceptance criteria:
- `./artifacts/new-sources-screen.md` has a record for every issue and pull request created after 2026-11-29T03:31Z in the four repositories, each with a quoted deciding sentence and the gap and sub-claim IDs or `none`, and it states the board item count with limit, count and total.
- Each new source that is cover, dependant or neighbour has its own register row from `S-240` on, no source has two rows, and the rows hold state and `updated_at`.
- The feed lists, for each such source, the gap entries that cite it or must now cite it.
- Every gap-N section is byte-equal to its `T1` hash.

## Phase 2: Evidence rows for the code and pull requests that moved

## Task 4: Read pull requests 944 and 946 at the pin and check each criterion of issue 891 against the code

Depends on: Task 2

Writes: `register`, `./artifacts/evidence-891.md`, `./artifacts/change-feed.md`, `./artifacts/draft-hashes.txt`.

Read pull request #944 (feat: add Implement Status and stepwise Status movement, merge `ab94754f3`, commit `92337992f`), its review follow-up commits `a7697c957` and `8a4d6046f`, and pull request #946 (`aa48fb18e`, commit `d50de8e6e`): title, body, file list, merge SHA and date (`gh api repos/IronbellyOrg/IronClaude/pulls/<n>`), and the diffs `git diff 44e877319 <pin> -- src/superclaude/cli/issue_watch/ src/superclaude/cli/issue_pipeline/ src/superclaude/core/WORKER-CONTRACT.md src/superclaude/skills/sc-issue-protocol/ src/superclaude/commands/issue.md docs/designs/issue-watcher.md docs/designs/issue-watcher-setup.md docs/designs/issue-watcher-status-pipelines.md`. Read the full body of #891 and list every acceptance criterion of it verbatim in `./artifacts/evidence-891.md`; for each one write whether the code at the pin does it (`built`, with `path:line` at the pin and the function name), does part of it (say which part), does not do it, or cannot be told (`UNVERIFIED`), and note that no live run was made. Answer these questions with `path:line` at the pin: who calls `complete.advance` and from where (the coordinator contract, a skill or the watcher), so whether a Research to Spec to Plan to Implement chain runs without a person; what `cycle.py` now does for an entry in state `claimed` (the draft's G3.c2 cites `cycle.py:981-982` at the baseline) and when `record.rearm` is called; whether `rearm` fires only for an approver's move to Implement (PR 946); whether the board's Status field has an Implement option (`gh project field-list 2 --owner IronbellyOrg --format json`, the draft says UNVERIFIED); what #772 now asks (read its body and comments again; its `updated_at` was 2026-11-26T18:26:44Z); whether the four relaunch passages (`worker-brief.txt` line 17, `WORKER-CONTRACT.md` lines 297 and 302 at the baseline, and the two passages of `docs/designs/issue-watcher-status-pipelines.md`) still say that a relaunch needs the owner to move the Status back, and whether that is now true or false; what #943 and the four Medium follow-ups named in the text of #946 say (read #943 in full). Add register rows from the next free `S-nn` for #944, #946 and #943 (kind, URL, state and merge SHA at read time, `updated_at`, note) and one row for the pin read (`git show` of each changed file, with the read time) if the register has no row for post-baseline reads. Do not edit any gap entry in this task; for each gap entry the evidence changes, add a feed record naming the entry, the sub-claim and the evidence line.

Acceptance criteria:
- `./artifacts/evidence-891.md` lists every acceptance criterion of #891 verbatim, each marked `built` with `path:line` at the pin, partial with the missing part, `not built` or `UNVERIFIED`, and answers each question above with a `path:line` or `UNVERIFIED`.
- The register has rows for #944, #946 and #943 with state, merge SHA and date, and no source has two rows.
- The feed names every gap entry that #891, #944, #946 or #943 changes, with the sub-claim IDs.
- Every gap-N section is byte-equal to its `T1` hash.

## Task 5: Read pull request 938 at the pin and check each done-when item of issue 698 against the code

Depends on: Task 2

Writes: `register`, `./artifacts/evidence-698.md`, `./artifacts/change-feed.md`, `./artifacts/draft-hashes.txt`.

Read pull request #938 (merge `ec31480ab`, commit `c739bc035`, issue 698): title, body, file list, merge SHA and date, and `git diff 44e877319 <pin> -- src/superclaude/cli/issue_pipeline/stage_predicates.py src/superclaude/cli/issue_pipeline/cli.py docs/designs/issue-pipeline-fu1.md tests/issue_pipeline/`. Read the full body and all comments of #698 (closed 2026-11-29T14:05:24Z), including the owner decisions comment of 2026-11-29T00:37:48Z and any closing text, and list its done-when items verbatim in `./artifacts/evidence-698.md`; for each one write `built` with `path:line` at the pin, partial, `not built` or `UNVERIFIED`. Answer with `path:line` at the pin: whether `_is_allowed_actor` still has an assignee clause (the draft cites `stage_predicates.py:130-138` at the baseline); whether the approvers set of the plan-approval route subtracts `approval_excluded_ids` (`cli.py` near line 323); whether `assignee_is_host_login` is still only reported; whether `release()` refuses without a live approval row; whether the opt-in exclusion on the watcher route (PR #707, `cycle.py`, `predicates.py`) is unchanged; and what the section "Approver rule (issue 698)" of `docs/designs/issue-pipeline-fu1.md` says the change still does not stop. Add register rows for #938 and for the doc sections read if the register has no row. Do not edit any gap entry; for each entry the evidence changes (the draft cites #698 in gaps 2, 9, 10 and 17, at least) add a feed record naming the entry, the sub-claim and the evidence line.

Acceptance criteria:
- `./artifacts/evidence-698.md` lists the done-when items of #698 verbatim, each with a status and `path:line` at the pin, and answers each question above with a `path:line` or `UNVERIFIED`.
- The register has a row for #938 with the merge SHA and date, and no source has two rows.
- The feed names every gap entry that #698 or #938 changes, with sub-claim IDs.
- Every gap-N section is byte-equal to its `T1` hash.

## Task 6: Read the other moved items, pull requests 933, 937, 945, 948 and 952, and issues 766, 442, 825 and 468

Depends on: Task 2

Writes: `register`, `./artifacts/evidence-other.md`, `./artifacts/change-feed.md`, `./artifacts/draft-hashes.txt`.

Read pull request #933 (commit `c48c786af`, issue 901: bound API-error continuation to verified idle halts; files `src/superclaude/core/WORKER-CONTRACT.md` and `tests/skills/test_worker_contract.py`) with `git diff 44e877319 <pin> -- src/superclaude/core/WORKER-CONTRACT.md`, and the pull requests #937, #945 and #948 (issue 766, `src/superclaude/cli/sweep/classify.py`), and #952 (open, issue 825: a fresh guard that protects integration; read its diff on the pull request, not on the pin). Read issue #766 (its closing comment of 2026-11-30T20:15:03Z and the two closeout comments), #442 (closed 2026-11-30T02:57:31Z; look for a closing comment, linked pull request or note, and say `none found` if there is none), #825 (the comment of IB-Lea, 2026-11-29T21:26:27Z) and #468 (the accuracy check and claim comments of 2026-11-30T03:05:46Z). Write `./artifacts/evidence-other.md`: for each item what it is now, what it changes for the draft, and the draft lines that cite it (from the dependants list in `./artifacts/codegraph-grounding.md`: #901 and #933 lines 95, 200, 206, 326, 649, 1341 to 1422, 2015, 2042, 2064, 2290, 2309, 2321, 2371; #766 lines 139, 710, 724, 743 to 779, 1340, 1362, 1393, 2302; #442 lines 163, 743, 824, 1159 to 1238, 1458, 2302, 2309; #825 lines 173, 1182 to 1219, 1458, 1547, 1817, 1906; #468 lines 261, 2259, 2351, 2370). For each of those draft passages state whether the sentence is still true, and quote the draft's sentence and the new fact. Say specifically whether #933 changes the draft's rule that #901 is never restart cover for gap 12 (the draft's neighbour mark and K-1 row), by quoting the new `WORKER-CONTRACT.md` text at the pin. Add register rows for #933, #937, #945, #948 and #952 from the next free `S-nn`, with state, merge SHA and date at read time. Do not edit any gap entry; add a feed record per entry the evidence changes, and one `no change` record per cited passage that is still true.

Acceptance criteria:
- `./artifacts/evidence-other.md` has a record for each of #933, #937, #945, #948, #952, #766, #442, #825 and #468 and, for each draft passage that cites one of them, whether it is still true with the draft sentence and the new fact quoted.
- The record for #933 states, with the quoted contract text at the pin, whether the neighbour mark of #901 for gap 12 stands.
- The register has rows for #933, #937, #945, #948 and #952 and no source has two rows.
- Every gap-N section is byte-equal to its `T1` hash.

## Phase 3: Correct the gap entries

## Task 7: Correct gap 3 and its slot S3 for the Implement Status, the stepwise moves and the closing of 891

Depends on: Task 3, Task 4

Writes: `gap-3`, `simplification` (the rows for gap 3 only), `register`, `./artifacts/change-feed.md`, `./artifacts/draft-hashes.txt`.

The `simplification` section holds one row per part of each suggestion (rows 3a to 3c for gap 3, the lines 1982 to 1984 of the original draft) with the same outcome and summary word as the entry's `simplification` field; when a change here touches that field, make the same change in rows 3a to 3c in the same task, and leave every other row of the section as it is.

Read the whole `gap-3` section of the draft (lines 519 to 614 of the original draft: the premise, claims G3.c1 to G3.c4, coverage and roll-up, the claim table, the `decided cover` line, the search note, the cover items table, `state`, `remaining`, `story mapping`, `simplification`, `conflicts`, `owner decision` S3 and `re-check when`) with `./artifacts/evidence-891.md`, the feed records for gap 3, and `./artifacts/new-sources-screen.md` (#943 and any other source it names for gap 3). Correct every place the evidence changes, and no other: the premise lines that cite the baseline code for the `claimed` skip (`cycle.py:981-982`, `record.py:448`) get a post-baseline read at the pin with `path:line` where PR 944 changed the behavior (an Implement move re-arms a `claimed` entry; the Spec-to-Plan chain by `advance`); the sentence "no column runs the build" and the claim G3.c3 follow what the pin shows (`PROMPT_PATTERN`, `STAGE_OF_STATUS`, `END_STATUS` now have Implement); the four relaunch passages (G3.c2) are re-judged by the result in `./artifacts/evidence-891.md`; the cover table row for #891 becomes CLOSED completed with the pull requests and the criteria that are `built`, partial or `UNVERIFIED` as that file says (not `built` for a criterion that file marks otherwise); the state words per claim, the coverage word of each claim and the roll-up are recomputed by the mechanical rule; the item "whether the board's Status field has an Implement option" is settled or stays `UNVERIFIED` as the evidence file says; `conflicts` K-3 (`#772` question (a) against the chain of #891) is restated for what is now built; the `owner decision` slot S3 says what the owner now has to decide (#772 questions (a) to (d) after #891 closed) and keeps its recommendation only as far as it still holds; `re-check when` is updated. Premise words such as `premise stale` are added only where the evidence shows the sentence is no longer true. Keep every baseline citation. Append a feed record per change and a `no change` record per part examined and left alone, and the `T7` hash line.

Acceptance criteria:
- Every change in the `gap-3` section cites a post-baseline read with the pin commit, path and line, or a register row `S-nn` of a source read in Tasks 3 to 6, and every `built` cites a merged pull request number, merge SHA and date.
- The roll-up of gap 3 equals the mechanical roll-up of its claim rows and the slot S3 text names the open questions of #772 and says whether #891 still stands as an owner.
- The state words of #891 in the claim table, the cover items table and `state` agree.
- Rows 3a to 3c of the `simplification` section agree with the `simplification` field of the gap 3 entry (outcome and summary word), and the rows of gaps 1, 2 and 7 are byte-equal to before.
- Every section other than `gap-3`, `simplification` and `register` is byte-equal to its previous hash line.

## Task 8: Correct gap 10 and its slot S10 for the Implement trigger, the guard and the Full wording

Depends on: Task 3, Task 4, Task 6

Writes: `gap-10`, `register`, `./artifacts/change-feed.md`, `./artifacts/draft-hashes.txt`.

Read the whole `gap-10` section (lines 1144 to 1240 of the original draft, "No build step through the watcher", claims, coverage, the claim table that cites #891, #442 and #825, cover items, state, remaining, story mapping, conflicts K-3, slot S10, re-check) with `./artifacts/evidence-891.md`, `./artifacts/evidence-other.md` and the feed records for gap 10. Correct every place the evidence changes: the build trigger is now code at the pin (`launch.py` `PROMPT_PATTERN` and `STAGE_OF_STATUS`, the re-arm by a person's move to Implement, the stage-implement launch path in `cycle.py`), but a criterion counts as `built` only as `./artifacts/evidence-891.md` marks it; the claim G10.c2 and the premise that was `premise stale` in part (the ship gate, `launch.py:48`) stay as they were unless the pin shows otherwise (re-read `launch.py` and the guard `launch-level-guard.sh` at the pin); #442 (CLOSED) and #825 (OPEN, comment of 2026-11-29, #952 open) are re-judged against `./artifacts/evidence-other.md`; the three descriptions of Full and the Worktree-against-Plan wording (#772 problems 2 and 3) are re-read at the pin in the docs PR 944 edited (`docs/designs/issue-watcher.md`, `issue-watcher-setup.md`, `issue-watcher-status-pipelines.md`, `commands/issue.md`, `sc-issue-protocol` refs) and judged still open or fixed by quoting the new text; coverage and roll-up are recomputed mechanically; slot S10 says what the owner now has to decide. Keep every baseline citation. Append feed records, `no change` records and the `T8` hash line.

Acceptance criteria:
- Each change in `gap-10` cites the pin commit with path and line or a register row of a source read in Tasks 3 to 6; no criterion of #891 is called `built` unless `./artifacts/evidence-891.md` marks it so.
- The roll-up of gap 10 equals the mechanical roll-up of its claim rows; the states of #891, #442 and #825 agree between the claim table, the cover items and `state`.
- Slot S10 states what is left for the owner to decide.
- Every section other than `gap-10` and `register` is byte-equal to its previous hash line.

## Task 9: Correct gap 17 and its slot S17 for the closing and the build of issue 698

Depends on: Task 3, Task 5

Writes: `gap-17`, `register`, `./artifacts/change-feed.md`, `./artifacts/draft-hashes.txt`.

Read the whole `gap-17` section (lines 1786 to 1873 of the original draft: "The shared login can approve its own work", claims G17.c1 and G17.c2, coverage, the claim table, the three `decided cover` lines, the search note, cover items including #698, the owner answers of 2026-11-29, PR #707, R33, `state`, `remaining`, `story mapping`, `conflicts` K-4, slot S17, `re-check when`) with `./artifacts/evidence-698.md` and the feed records for gap 17. Correct every place the evidence changes: the plan-approval route no longer has the assignee clause and subtracts `approval_excluded_ids` (post-baseline read at the pin, `stage_predicates.py` and `cli.py`), so the sentences that say "nothing is implemented yet", "the plan-approval route has none until #698 is built" and "Not built: the same exclusion on the plan-approval route" are corrected and G17.c1's state becomes `built` for exactly the parts the evidence file marks `built` and stays as it was for the rest (the launch account on the list, the opt-in default, #753's rule widening the list, the host configs); G17.c2 stays as it was unless the evidence changes it (#722 and #928); the cover row for #698 becomes CLOSED completed with PR #938, merge SHA and date; the `decided cover` line for #698 (`761.md:51`) keeps its `differs` text only as far as it is still true; `conflicts` K-4 is re-read for #753 and #818 (their `updated_at` is unchanged, re-confirm) and the discrepancy with `E1-ryan.md:178` is restated; coverage and roll-up are recomputed mechanically; slot S17 says what the owner now has to decide and its recommendation drops "let #698 go ahead" where #698 is built. Keep every baseline citation. Append feed records, `no change` records and the `T9` hash line.

Acceptance criteria:
- Each change in `gap-17` cites the pin commit with path and line, or `S-nn` of #938 or #698, and every `built` cites PR #938's number, merge SHA and date.
- No sentence of `gap-17` still says that #698 is open or unimplemented, and the sentences about what #698 does not stop (the shared login, the launch account on the list) are still there.
- The roll-up of gap 17 equals the mechanical roll-up of its claim rows and the slot S17 text matches the new state.
- Every section other than `gap-17` and `register` is byte-equal to its previous hash line.

## Task 10: Correct gaps 2 and 9 for the closing of 698 and 891 and the new plan-approval issue

Depends on: Task 3, Task 4, Task 5

Writes: `gap-2`, `gap-9`, `simplification` (the rows for gap 2 only), `register`, `./artifacts/change-feed.md`, `./artifacts/draft-hashes.txt`.

The `simplification` section holds rows 2a to 2c for gap 2 (lines 1979 to 1981 of the original draft) with the same outcome and summary word as the `simplification` field of the gap 2 entry; when a change here touches that field, make the same change in those rows in the same task, and leave every other row as it is.

Read the `gap-2` section (lines 425 to 518 of the original draft; the draft cites #698 at lines 454 to 516 and #891 at lines 365 to 397 of the summary and gap 2) and the `gap-9` section (lines 1066 to 1143; it cites #698 at 1093 to 1125 and #891 at 1073 to 1141) with `./artifacts/evidence-891.md`, `./artifacts/evidence-698.md`, `./artifacts/new-sources-screen.md` (#957, "Plan approval by exception: approve the whole plan stage once and bind the final plan hash") and the feed records for gaps 2 and 9. Read #957 in full again, with its comments. For each sentence that cites #698, #891 or the plan-approval route code (`stage_predicates.py`, the `release()` check, `WORKER-CONTRACT.md` plan-approval lines), decide from the evidence whether it is still true; correct it with a post-baseline read where it is not. Decide from #957's text whether it is cover, a dependant or a neighbour for G9 and for gap 2's plan-approval half (its deciding sentence quoted), whether it would close a sub-claim if done as written (`fully` needs a quoted closing text and, by default O-2, no built cover), and what state it has (`planned-unscheduled` unless the board and a story say otherwise; read its board fields). Recompute the coverage word and roll-up of both gaps mechanically; update the slot text of S2 and S9 so they say what the owner now has to decide, including the choice that #957 puts (whether a plan is approved once for the whole stage or per stage). A coverage word changes only when a sub-claim's cover changes by the rule of the Constraints; if gap 9 stays `fully` it is still by default O-2 and its only cover is not `built`. Keep every baseline citation. Append feed records, `no change` records and the `T10` hash line.

Acceptance criteria:
- Every sentence of gaps 2 and 9 that cites #698, #891 or the plan-approval code is either unchanged with a `no change` feed record or corrected with a post-baseline citation.
- #957 appears in the cover items or the neighbours of gap 9 (and gap 2 if it applies) with its quoted deciding sentence, role, state and register row, or the feed records why it does not apply.
- The roll-ups of gaps 2 and 9 equal the mechanical roll-up of their claim rows, and slots S2 and S9 state what is left for the owner.
- Rows 2a to 2c of the `simplification` section agree with the `simplification` field of the gap 2 entry, and the rows of gaps 1, 3 and 7 are byte-equal to before.
- Every section other than `gap-2`, `gap-9`, `simplification` and `register` is byte-equal to its previous hash line.

## Task 11: Correct gaps 8 and 11 for the changed watcher predicates and the closing of the sweep and release items

Depends on: Task 3, Task 4, Task 6

Writes: `gap-8`, `gap-11`, `register`, `./artifacts/change-feed.md`, `./artifacts/draft-hashes.txt`.

Read the `gap-8` section (lines 977 to 1065 of the original draft, "Any comment after approval cancels it, silently"; it cites `predicates.py:275-297`, `unchanged_since`, at the baseline) and the `gap-11` section (lines 1241 to 1331, "Nothing carries work to the finish"; it cites #771, #799, #683, #711 and R38 (D)) with `git diff 44e877319 <pin> -- src/superclaude/cli/issue_watch/predicates.py src/superclaude/cli/issue_watch/cycle.py src/superclaude/cli/issue_watch/github.py`, `./artifacts/evidence-891.md`, `./artifacts/evidence-other.md` and the feed records for these gaps. Check at the pin whether `unchanged_since`, the own-login comment filter, or the new advance marker (`ADVANCE_MARKER_PREFIX`, `advance_marker` in `complete.py`) change what an approval survives, so whether the sentence "Any comment after approval cancels it, silently" or the draft's statement that the last sentence "No open issue changes this." is `premise stale` needs a post-baseline note; read the status of #775 and #816, the gap 8 owners, once more (`updated_at`). For gap 11 check whether the `END_STATUS`/`advance` code, the closeout skill or PR 944 changes what "carries work to the finish" means, and whether #771, #799, #683 and #711 changed (the re-compare in `./artifacts/register-recompare.tsv`). Correct only what the evidence changes, recompute coverage and roll-up mechanically, update the slots S8 and S11 where the owner's decision changed, and append feed records plus a `no change` record per part examined and left alone, and the `T11` hash line.

Acceptance criteria:
- Each change in `gap-8` and `gap-11` cites a post-baseline read at the pin with path and line or a register row, and each unchanged examined part has a `no change` feed record with the one-line reason.
- The `unchanged_since` question for gap 8 is answered with a quoted line at the pin: the approval-survival rule is either unchanged (the draft stands) or the new behavior is cited.
- The roll-ups of both gaps equal the mechanical roll-up of their claim rows.
- Every section other than `gap-8`, `gap-11` and `register` is byte-equal to its previous hash line.

## Task 12: Correct gaps 12, 13, 15 and 16 for the contract change, the Stop hook issue and the return-contract issue

Depends on: Task 3, Task 6

Writes: `gap-12`, `gap-13`, `gap-15`, `gap-16`, `register`, `./artifacts/change-feed.md`, `./artifacts/draft-hashes.txt`.

Read the `gap-12` section (lines 1332 to 1424, "Workers that die wait for a person"; the draft cites #901 and PR #933 at 1341 to 1422 and holds K-1), the `gap-13` section (1425 to 1518, throughput), the `gap-15` section (1606 to 1698, silent skips and a hidden stop; `audit.py` and `cycle.py` changed at the pin) and the `gap-16` section (1699 to 1785, a dead coordinator may not be restarted), with `./artifacts/evidence-other.md`, `./artifacts/new-sources-screen.md` (#949, #950, #954 read in full) and the feed records for these gaps. Decide from the new `WORKER-CONTRACT.md` text at the pin whether #901 or PR #933 now covers any sub-claim of gap 12 (the draft's rule is that #901 is never restart cover; keep it unless the quoted contract text at the pin shows the coordinator restarting a dead worker), whether #950 (a Stop hook that blocks a worker from ending a turn without `worker_done` or `ask`) and #954 (keep each worker's return contract before its worktree is removed) are cover, dependants or neighbours of G12, G15 or gap 16, and whether #949 (a second coordinator left in the new worktree) touches gap 16 or gap 5; quote the deciding sentence of each. For gap 15 read `git diff 44e877319 <pin> -- src/superclaude/cli/issue_watch/audit.py src/superclaude/cli/issue_watch/cycle.py` and say whether a silent skip or the hidden stop changed (new skip reasons, new audit lines). For gap 13 and gap 14-style searches, re-run the recorded `gh search` of the entry once and add the result to the search note only if a count changed. Correct only what the evidence changes, recompute coverage and roll-ups mechanically, and update slots S12, S13, S15 and S16 where the owner decision changed. Append feed records, `no change` records and the `T12` hash line.

Acceptance criteria:
- Each of #901, #933, #949, #950 and #954 has a stated role (or `unrelated`) for the gap sub-claims it touches, with the deciding sentence quoted, in the entries or in `./artifacts/change-feed.md`.
- The rule that #901 is not restart cover for gap 12 either stands with the quoted contract text at the pin or is changed with that quote, and K-1's text in the draft is queued for Task 16 by a feed record.
- The roll-ups of gaps 12, 13, 15 and 16 equal the mechanical roll-up of their claim rows.
- Every section other than `gap-12`, `gap-13`, `gap-15`, `gap-16` and `register` is byte-equal to its previous hash line.

## Task 13: Screen gaps 1, 4, 5, 6, 7 and 14 against the changed files and the new sources

Depends on: Task 3, Task 4, Task 6

Writes: `gap-1`, `gap-4`, `gap-5`, `gap-6`, `gap-7`, `gap-14`, `simplification` (the rows for gaps 1 and 7 only), `register`, `./artifacts/change-feed.md`, `./artifacts/draft-hashes.txt`.

The `simplification` section holds rows 1a to 1d for gap 1 and the ten rows 7a to 7j and the summary line for gap 7 (lines 1975 to 1978 and 1986 to 2003 of the original draft); gap 7's rows 7h (ship gate, `launch.py:48`) and 7i (Status rules, #772 question (a)) and its rows 7e and 7f depend on facts that PR 944 or the closing of #891 may change. When a change here touches the `simplification` field of gap 1 or gap 7, make the same change in those rows (and the gap 7 summary line, with its count of conflicting and conditional rows) in the same task, and leave the rows of gaps 2 and 3 as they are.

For each of gaps 1 (lines 337 to 424 of the original draft), 4 (616 to 701), 5 (702 to 797), 6 (798 to 878), 7 (879 to 976) and 14 (1519 to 1605) take the rows of `./artifacts/changed-cited-files.tsv` that list the gap, and the feed and `./artifacts/new-sources-screen.md` records for it, and read each sentence of the entry that cites a changed file (for example `claim.md`, `launch.py`, `WORKER-CONTRACT.md`, `defaults.py`, `commands/issue.md`, `sc-issue-protocol` refs, `chains.md`) at the pin with `git diff 44e877319 <pin> -- <path>` and the cited lines. For each sentence write in the feed whether it is still true, or correct it with a post-baseline read at the pin. Check in particular: gap 1 and gap 7 against the claim-flow text that PR 944 edited (`refs/claim.md`, `templates/launch-prompt.md`, `commands/issue.md`) and against #773 and #777 (`updated_at` unchanged in the re-compare); gap 5 against #949 and #770; gap 6 against #781, #727, #808 and #794; gap 14 against `defaults.py` (unchanged at the pin; confirm with `git diff`) and a re-run of the recorded `gh search` and `gh repo list` reads of its entry (record limit, count and total, the total taken from the `orgs/IronbellyGroup` read as well as the `gh repo list` count (MC-03); a `not at all` never rests on a truncated or denied read). Correct only what the evidence changes; recompute coverage and roll-ups mechanically for any entry changed; update the slot text for any entry whose owner decision changed. Append feed records, one `no change` record per entry examined and left alone, and the `T13` hash line.

Acceptance criteria:
- Each of gaps 1, 4, 5, 6, 7 and 14 has either a correction with a post-baseline citation or a `no change` feed record naming the changed files it was checked against.
- Gap 14's `not at all` is re-supported by a search record with command, limit, count and total, none truncated or denied.
- Any entry that changed has a roll-up equal to the mechanical roll-up of its claim rows.
- The rows of gaps 1 and 7 in the `simplification` section agree with the `simplification` fields of those entries and the gap 7 summary line states its row counts correctly; the rows of gaps 2 and 3 are byte-equal to before.
- Every section other than the six gap sections, `simplification` and `register` is byte-equal to its previous hash line.

## Task 14: Correct gap 18, the documentation gap, against the docs and contract text PR 944 changed

Depends on: Task 3, Task 4, Task 6

Writes: `gap-18`, `register`, `./artifacts/change-feed.md`, `./artifacts/draft-hashes.txt`.

Read the `gap-18` section (lines 1875 to 1967 of the original draft, "Docs out of date", sub-claims G18.c1 to G18.c7, owners #774, #772 and #823) with `git diff 44e877319 <pin> -- docs/designs/issue-watcher.md docs/designs/issue-watcher-setup.md docs/designs/issue-watcher-status-pipelines.md docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md src/superclaude/core/WORKER-CONTRACT.md src/superclaude/commands/issue.md src/superclaude/skills/sc-issue-protocol/refs/claim.md src/superclaude/skills/sc-issue-protocol/refs/chains.md` and the feed records for gap 18. For each of the seven sub-claims quote the sentence of the draft's claim, then the text at the pin at the same place (post-baseline `path:line`), and say whether the sentence the gap calls out of date is still there, changed or removed; in particular `worker-brief.txt` line 17 and `WORKER-CONTRACT.md` line 297 ("a relaunch needs the owner to move the Status back"), the cron-cadence sentences (`issue-watcher-setup.md` line 192 and `issue-watcher-zero-setup-coder-handoff.md` line 23), the "approval label" and "person-opened coordinator" sentences and `WORKER-CONTRACT.md` line 324. Do not mark a sub-claim fixed unless the changed text answers the whole sentence of the gap. Read #774, #772 and #823 for `updated_at` (re-compare table) and for any new comment. Correct only what the evidence changes, recompute coverage and roll-up mechanically, update slot S18 where the decision changed, and append feed records, `no change` records and the `T14` hash line.

Acceptance criteria:
- Each of the seven sub-claims G18.c1 to G18.c7 has a feed record with the draft's sentence, the text at the pin with `path:line`, and `still true`, `changed` or `fixed`.
- Every correction cites a post-baseline `path:line` at the pin and no sub-claim is called fixed without the full replacement sentence quoted.
- The roll-up of gap 18 equals the mechanical roll-up of its claim rows.
- Every section other than `gap-18` and `register` is byte-equal to its previous hash line.

## Phase 4: Shared sections, rebase and change log

## Task 15: Fast-forward the branch to the pin and confirm no cited path moved again

Depends on: Task 14

Writes: `header`, `./artifacts/change-feed.md`, `./artifacts/draft-hashes.txt`.

Run `git fetch origin` and compare `git rev-parse origin/integration` with the pin. If it moved, run `git diff --name-only <pin> origin/integration` against `./artifacts/changed-cited-files.tsv` and the list of all paths the draft cites: if any cited path changed, stop for Clay with the list; if none did, record the newer commit in the feed and in the header line and keep the pin for citations. Then check `git merge-base --is-ancestor HEAD origin/integration` and `git status --short` for paths outside `.dev/` that a fast-forward would overwrite (staged `.dev/tasks` entries and untracked `.dev/` files are expected), and run `git merge --ff-only origin/integration` to move `clayphi/issue-761` onto it (no rebase is needed because the branch holds no commit of its own; there is no push). If the fast-forward is refused, stop for Clay with git's message. After it, run `git rev-parse HEAD`, check that `git diff --cached --name-only` lists only paths under `.dev/tasks/` (stage `.dev/tasks` with `git add .dev/tasks` only if the repository rule needs it for this package), that the draft is unchanged on disk, and `git log origin/integration..HEAD` prints nothing. Add to the `header` section, after the post-baseline line, the line `branch clayphi/issue-761 moved to origin/integration <commit> by fast-forward on 2026-11-30T<time>Z; citations in this document stay at 44e877319 or at the pin as marked`. Append the feed record, a `fast-forward` record that lists the cited paths the move changed, from `./artifacts/changed-cited-files.tsv` plus any path changed after the pin (N1), and the `T15` hash line.

Acceptance criteria:
- `git rev-parse HEAD` equals `git rev-parse origin/integration` (or the pin when `origin/integration` did not move) and `git log origin/integration..HEAD` prints nothing.
- `git diff --cached --name-only` lists only paths under `.dev/tasks/` and the draft is not staged or committed.
- The `header` section holds the fast-forward line and the status line is byte-equal to the original.
- Every section other than `header` is byte-equal to its previous hash line.

## Task 16: Update the conflict register, the story-lines section and the search-scope section for the changes

Depends on: Task 15

Writes: `conflicts`, `story-lines`, `search-scope`, `./artifacts/change-feed.md`, `./artifacts/draft-hashes.txt`.

Read the `conflicts` section (lines 2006 to 2149 of the original draft, K-1 to K-7: restart, hand-over, stage flow, approvers, never closes, docs, coordinator restart), the `story-lines` section (2150 to 2166) and the `search-scope` section (2167 to 2353) with the feed records of Tasks 4 to 14. For each K row whose gap entries changed (K-1 for #901 and #933, K-3 for #891 and #772, K-4 for #698, K-6 for the docs sentences, K-7 for #949 where it applies), restate the sides, the rank rule, the answer owner and the line "what the owner must decide" so they agree with the corrected entries and update the index table at the top of the `conflicts` section (ID, gaps, answer owner, dependants and neighbours; the `summary` section holds no K index) so each of its rows matches the restated row; a K row whose conflict a built change removed gets the evidence line and is kept only as far as an equal-rank conflict still stands. In `story-lines` update the notes on the story lines that name #891 (`761.md:33`, `761.md:56-57`) and #698 (`761.md:51`) with their new state (read the story file at the pin and the baseline; do not edit it). In `search-scope` add, for each claim that moved to or stays `not at all` or uncovered, the record of this run (command, limit, count, total, date) and the sources found by Tasks 3 to 6 that have no register row, if any, and update the UNVERIFIED list (the Implement Status option on the board, the live behavior of #891, the owner hosts). Append feed records and the `T16` hash line.

Acceptance criteria:
- Each K row that cites a gap entry changed in Tasks 7 to 14 agrees with that entry in answer owner, sides and the line "what the owner must decide", checked row by row with `grep -n` of the K ID in the draft.
- `story-lines` states the current state of #891 and #698 and still quotes the story lines word for word.
- Every `not at all` or uncovered claim in the draft has a search-scope record with command, limit, count, total and date, none relying on a truncated or denied result.
- Every section other than `conflicts`, `story-lines`, `search-scope` is byte-equal to its previous hash line.

## Task 17: Write the change log and the not-fully-re-read list in the end section

Depends on: Task 16

Writes: `end`, `./artifacts/draft-hashes.txt`.

Read `./artifacts/change-feed.md` and the `end` section (lines 2354 to 2372 of the original draft: the heading, the change log of the first plan with its lines about the re-check of 29 Nov and its "Not fully re-read" list). Keep the first plan's change-log lines unchanged and add under them a new block headed `Re-check of 2026-11-30 (before publication)`: the read window in UTC (the earliest and latest read times in the feed), the pin and the baseline, then one line per change from the feed, each naming the source, what changed and the entries and sections it edited (gap numbers, claim IDs, register rows, K rows, slots), then one line for each `fast-forward` record, stating that the branch was fast-forwarded and listing the cited paths the move changed, taken from that record (N1), then one line `no change since read` listing the register rows and gap entries the feed records as examined and left alone. Add a short paragraph that says what was compared and how (112 issue rows by `updated_at`, the pull request rows by state and merge SHA, the board count 332 to the new count, the lists of S-197, S-203, S-208, S-225 and S-226), and update the list that begins "Not fully re-read" so that it names every row or source the 2026-11-30 re-check also did not read in full, and drops nothing that was not re-read. State in one sentence that no coverage verdict was changed by a line unless the line names the entry and the claim ID it changed. Do not write publish steps P1 to P5, a go, a decision log or an approval block: those come after the go. Append the `T17` hash line.

Acceptance criteria:
- The `end` section holds the first plan's change-log lines unchanged and a new block whose lines are in one-to-one correspondence with the `change` and `fast-forward` records of `./artifacts/change-feed.md` (count both kinds of record and the lines) (MC-01, N1).
- Each change line names the source, the change and the edited entries, and a verdict change names the claim ID.
- The "Not fully re-read" list is present and no source the feed marks as not re-read is missing from it.
- Every section other than `end` is byte-equal to its previous hash line.

## Task 18: Recount every roll-up and rebuild the summary section and its totals

Depends on: Task 17

Writes: `summary`, every `gap-N` section a recount corrects, `./artifacts/change-feed.md`, `./artifacts/draft-hashes.txt`.

Recompute, from each of the 18 entries' claim rows, the coverage word by the mechanical rule of the Constraints and correct any entry whose stated coverage differs (record each correction in the feed with the claim IDs). Rewrite the `summary` section: one row per gap with number, title, premise, coverage, state, owner issue, simplification and slot ID, taken from the entries as they now stand; the totals line (`fully`, `partly`, `not at all`, `n/a`, which read 1, 15, 2 and 0 in the first draft) recomputed from the rows; the line that says the recount found no entry that differs or lists the entries that differ; the slot check (S1 to S18, one per entry, unique and contiguous, and a statement for each entry that needs a slot, as in the first draft); the list of every `decided cover` against its `evidence verdict` (`differs`) rebuilt from the entries, with the lines of the first draft that are still true unchanged. The `summary` section holds no K index (it sits at the top of the `conflicts` section, which Task 16 owns); check only that every K ID the changed entries cite exists in that index. Append the `T18` hash line.

Acceptance criteria:
- The `summary` section has 18 rows that agree, row by row, with the coverage, state, owner and slot of the entries, and its totals equal the count of each coverage word over the 18 rows.
- No entry contains a coverage word outside `fully`, `partly`, `not at all` or `n/a`; each `fully` has all its live sub-claims covered; no gap without a live sub-claim reads `fully`.
- The slot IDs S1 to S18 are unique and contiguous and `grep -c 'slot: S'` of the draft equals the number of entries that need a slot.
- Every section other than `summary` and a gap section a recount corrected is byte-equal to its previous hash line.

## Phase 5: The second findings stop

## Task 19: Run the final checks, set the new draft hash and print the second G2 summary

Depends on: Task 18

Writes: `./artifacts/g2-summary.txt`, `./artifacts/change-feed.md` (MC-01), `./artifacts/draft-hashes.txt`, and any draft section a final check corrects.

Run the final checks of the draft: the quoted gap texts equal the issue body (`gh issue view 761 --repo IronbellyOrg/IronClaude --json body`, diff against the quoted text of each entry); every `none` in a cover or search field has a reason; every `built` cites a pull request number, merge SHA and date; no source has two register rows (a count of `S-nn` row IDs against unique IDs); the draft holds 18 anchors and, for each of the 26 section ids, both markers; the gaps other than 1, 2, 3 and 7 read `not applicable` in `simplification`; the header status line is byte-equal to the STOP string line of the original and the scope line is present; `grep -c '#891'` and `grep -c '#698'` show no remaining sentence that calls either of them open (read each remaining line that says `OPEN` near them). Correct any failure in the section it belongs to and append a hash line for each correction and a `change` record to `./artifacts/change-feed.md` (MC-01). Rewrite the change-log block that Task 17 wrote in the `end` section by replacing the block headed `Re-check of 2026-11-30 (before publication)` by section content, never appending a second copy, so that its read window ends at the latest read time in the feed and its lines match the `change` and `fast-forward` records now in the feed, and re-run the one-to-one check of Task 17 over the `change` and `fast-forward` records together (MC-01, N1). After any correction, re-run Task 18's row-by-row summary agreement, totals and slot check and Task 16's K-row agreement, then repeat the log check above (MC-02). Only then take the final hash with `./artifacts/section-hashes.sh` and `sha256sum` and append the last line. Write `./artifacts/g2-summary.txt` with this first line: `snapshot for draft hash <sha256>; valid until the final file exists and its P2 block names a different hash`; then the draft path and its sha256; a section `What changed since the first G2 print (hash b3c0bbad...)` with one line per change of `./artifacts/change-feed.md`, grouped by gap; the new summary table and totals; the conflict register index and the line "what the owner must decide" per K row (verbatim from the draft); the open slots S1 to S18 with their question and options as written in the entries, each marked `changed since the first print` or `unchanged`; the `differs` list; each of O-1 to O-8 with `answered (Clay, <date>)` or `default`, taken from the Decided block of `.dev/issues/761/issue-summary.md` read again; a pointer to the first plan's `source.md` sections 3.5 and 3.6 for publish steps P1 to P5 (out of this plan; story step 9 requires a P2 block quoting a go typed or relayed after this print, which the supervising session relays on Clay's delegation); the branch state (`git rev-parse HEAD`, equal to the pin or the newer integration commit); the draft's status line verbatim (the STOP string) and the scope line. Print the same text. Do not write the final path `.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md`, copy the draft, comment, file, commit or push anything, and stop after the print.

Acceptance criteria:
- `./artifacts/g2-summary.txt` exists, starts with the snapshot line, contains the draft's sha256 equal to `sha256sum .dev/issues/761/gap-coverage-761.draft.md`, the changes since the first print, the summary table, the conflict register, every open slot, the `differs` list, O-1 to O-8 each as `answered` or `default`, the pointer to the first plan's source sections 3.5 and 3.6, the STOP string and the scope line; the draft's status line text appears in it verbatim.
- The `end` section holds one copy of the block headed `Re-check of 2026-11-30 (before publication)`, its lines are in one-to-one correspondence with the `change` and `fast-forward` records now in `./artifacts/change-feed.md` (count both kinds of record and the lines), and its read window ends at the latest read time in the feed (MC-01, N1).
- Every section whose hash differs between the `T16` line and the last line of `./artifacts/draft-hashes.txt`, other than `end` (the log itself) and `summary` (rebuilt by Task 18 from the entries), is named by a feed record (MC-01).
- After any correction made in this task, Task 18's row-by-row summary agreement, totals and slot check and Task 16's K-row agreement hold again, as does the log check of the `end` block, and the final hash line was taken only after those re-runs (MC-02).
- The last line of `./artifacts/draft-hashes.txt` equals the script's output on the draft as it now stands, and its `whole=` differs from `b3c0bbadc44118a78c2c7be57d0ac9811704a8c5d638ba9f44cf06fc07e1f19c`.
- `git diff --cached --name-only` lists only paths under `.dev/tasks/`, `git log origin/integration..HEAD` prints nothing, and the file `.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md` does not exist.
- The printed summary names the new hash and says that the session now waits for the supervising session to relay the go on that hash.
