# Design: the issue 761 gap-coverage document, its build and its publication

Type: architecture. Format: spec. Input: `merged-requirements.md` (this folder; requirement IDs below are its IDs). Baseline: IronClaude `integration` `44e877319` (2026-11-28); Coder `main` `0aaf1143c`.

Grounding: `graph:unlisted` (the codegraph tools were not listed in this session; every step ran on Glob, Grep and Read). Code facts below were re-read this run: `src/superclaude/cli/issue_watch/launch.py:48` (`GOVERNED_LEVELS_ALLOWED = True`), `predicates.py:275-297` (`unchanged_since`: comments not by the own login, body and renames at or after `approved_at`, lines 291-293), `src/superclaude/core/WORKER-CONTRACT.md:155,158,160,303` (restart rules and the Never list) and `:296,297,302`, `~/.claude/skills/sc-implement-protocol/SKILL.md:189,205` (a managed package ends `archived`) and `refs/managed-workspace.md:25` (an archived package runs no tasks).

## 1. What is designed, and what is not

Designed: one coverage document (18 entries) and the process that builds, reviews and publishes it with two stops, so that Clay can decide per gap, nothing is filed twice and nothing in the repository changes before his go (FR-1.1, FR-2.3).

Not designed (non-goals, NG-1 to NG-5): any change to the watcher, coordinator, contract or approval code; any script or checker for the document; narrowing #339; adopting or rejecting #655.

## 2. Architecture at a glance

```text
 G1: Clay approves the plan (typed go)
        |
        v
 BUILD  /sc:implement runs plan steps 1-7 (the plan package archives when they pass)
        writes ONLY  .dev/issues/761/gap-coverage-761.draft.md   (never staged)
        step 7 prints: draft path + sha256, summary table, conflict register,
                       open slots, `differs` list, STOP line
        |
        v
 G2: Clay reviews findings, answers slots, types a go bound to the printed hash
        |            \__ changes asked: <= 3 more edits in total, else a new /sc:workflow plan ending at G2
        v
 PUBLISH  P1 byte copy -> final path   P2 header   P3 chosen follow-ups   P4 decision log   P5 change log
        |
        v
 story step 9 commit (stage by name) -> step 10 /sc:pr-submit --monitor 3 -> one #761 comment
```

Two kinds of state exist and must not be confused: the draft (a working file, one hash) and the final file (a tracked file, one commit). Everything between them is the P1 to P5 sequence (FR-8.4).

## 3. Components

### 3.1 The coverage document (draft and final share one schema)

One Markdown file, layout in this order (FR-3.1): header, source register, summary table, 18 entries, simplification table (gaps 1, 2, 3, 7), conflict register, story lines naming no gap, search-scope appendix, end section `## Approval, decisions and later changes` (placeholder `pending G2` in the draft).

| Element | Identity | Key fields | Source rule |
|---|---|---|---|
| header | `schema: 1` | baseline SHAs, gh read time (UTC), author, status line | FR-2.4: the status line carries the STOP text |
| source register row | `S-nn` | kind, repo, number or path, URL, state, revision (SHA, UTC read time or file mtime), read time | FR-3.2, FR-4.4 (`volatile` for the untracked Iteration 4 plan) |
| entry | `### Gap N: <title>`, anchor `gap-N` | premise, claims, coverage, cover items (source ID, role, state), state, remaining, story mapping, simplification, conflicts, owner decision (`slot: S<n>`), re-check when | FR-3.3 |
| claim | `GN.cK` | own premise and cover items; starting splits for gaps 5, 6, 12, 15, 17, 18 | FR-3.7 |
| conflict row | `K-n` | gaps, sources and revisions, consequence, answer owner, dependants | FR-5.4, FR-5.6 (K-1 to K-7) |
| slot | `S<n>` | question, options from the owner issue, recommendation with reason (no answer) | FR-3.9 |
| decision log row | `S<n>` | answer (Clay's words), actor, UTC time, source, reviewed revision, story line confirmed or amended, allowed writes, follow-up URL, superseded decision | FR-7.2, end section of the final file only |

Verdict logic is a pure function of data in the entry, so a reviewer can recompute it (FR-3.5, AC-5): sub-claim verdict = cover-item roles and states plus conflict caps; gap verdict = mechanical roll-up; `fully` needs an owner issue or ruling whose quoted text would close the claim, no equal-rank conflict and no reliance on a `volatile`-only source; `built` needs a merged pull request and wired behavior at the baseline (FR-4.2); a story line fixes the cited owner, never the verdict word (FR-5.1, FR-3.8).

### 3.2 Evidence collection (read-only)

Allowed reads only: `gh issue view`, `gh pr view`, `gh issue list`, `gh search issues`, `gh api` GET, `gh project item-list`, `git show`, `git grep`, file reads. Every `gh` call names `--repo IronbellyOrg/<repo>` (FR-2.8). Every list or search is recorded with command, limit, count returned, total; a count equal to the limit is `truncated`; an `org:` search proves nothing about repositories the login cannot see, so each repository is searched with `repo:` or checked with `gh repo view`; `denied`, `empty` and `truncated` are distinct (FR-4.11). Defaults seen on 28 Nov: `gh` returns 30 by default, 144 open IronClaude issues, 331 board items.

Per-gap research procedure (the plan's steps 3, 4 and 6 follow it):

1. Start from the story's cited issues for the gap (`761.md:30-57`) and the enrichment row; re-read each cited issue in full (body and comments) and record state, board fields, owner and iteration (FR-4.9).
2. Search the open issues of IronClaude and the coordinator, Orca and workspace repositories for the gap's keywords; record the inventory (FR-4.11) and add any cover the story missed (for example #820 for gap 13, Coder#552 and #925 for gap 16).
3. Read the planning documents named by the owner: `docs/designs/issue-watcher*.md`, `WORKER-CONTRACT.md`, the `.dev/` plan files, `.dev/iterations/iteration-3/` (above all the E1 stories) and the IronFlow Iteration 4 plan (`volatile`).
4. Decide state per cover item from merged pull requests and code at the baseline (FR-4.2, FR-4.10), then claims, coverage and the roll-up.
5. For a `not at all` claim, write the search-scope record (FR-4.6); for a stale premise, record `premise stale` with evidence and leave it out of the roll-up (FR-3.5).

### 3.3 Build: plan steps and their contract with `/sc:implement`

`/sc:implement` never waits for a person and archives the managed package once every step passes, after which it runs no tasks (SKILL.md:205; managed-workspace.md:25). So the plan must end at the printed summary and must contain no publish action (FR-2.4, FR-8.2). Plan steps, in this order (FR-8.2):

| Step | Work | Writes (stable section IDs) | Acceptance criterion (checked by the step's review) |
|---|---|---|---|
| 1 | Baseline SHAs, source register skeleton, inventory records | header, source register | register rows have URL, state, revision and read time (AC-3) |
| 2 | Conflict register K-1 to K-7, story lines naming no gap | conflict register, story-lines table | each K row has one answer owner; #901 is not owner for gap 12 (AC-8, AC-9) |
| 3 | Gaps 1 to 7, simplification cells left `pending step 5` | entries 1 to 7 | each entry has all eleven fields (AC-2); each story-cited issue marked (AC-9) |
| 4 | Gaps 8 to 17 | entries 8 to 17 | same; gap 8 keeps its quote and adds the correction line (AC-1) |
| 5 | Simplification table for gaps 1, 2, 3, 7 (depends on K-3 and K-4) | simplification table | gap 3 reads `owner decision required: #772 question (a)`; gap 7 has ten rows (AC-10) |
| 6 | Gap 18 as seven sub-claims | entry 18 | seven sub-claims, one owner per sentence (K-6) |
| 7 | Recount every roll-up, re-check every cited register row, build summary table, print the G2 summary and STOP line | summary table, status line | AC-4, AC-5, AC-12; printed STOP line equals the draft status line (AC-13) |

Each step names the draft in its `files=` (otherwise the state digest skips it, managed-workspace.md:54), replaces its sections by stable ID and never appends, so a resumed step cannot duplicate text (FR-8.2, FR-8.6). Steps 3, 4 and 6 are independent of each other once step 2 is done but run in sequence (the protocol's default; parallel only if the plan marks a set `independent`, at most 3).

### 3.4 Gates and stop enforcement

| Mechanism | Where | What it blocks |
|---|---|---|
| G1 | story step 6: the plan path and check result are printed and the session stops | the build |
| Draft status line | first lines of the draft: `status: draft, not approved. STOP at G2: no git add, commit, push, comment or filing until Clay types go in this session` | commit or publish by a reader of the file alone (evidence a reviewer can check, unlike a printed line) |
| Plan step 7 print | after `/sc:implement`, and again after story step 8 | story step 9 |
| `next-steps.md` correction | line 16 names the second stop after `/sc:implement` and story step 8 | a later reader who assumes both stops precede the build |
| Step 9 precondition | P2 exists and quotes a go Clay typed after the G2 print | commit without a go |
| Memory rule | the saved "E2 stories: no-stop" does not govern story 761 (FR-8.10) | a session filling slot answers itself |

A go is Clay's own words typed in this session and approves one printed draft hash (FR-8.1, FR-8.3).

### 3.5 Publish sequence P1 to P5 and its idempotence

After a typed go, before story step 9 (FR-8.4):

| Step | Action | Safe to repeat? | Check on resume (FR-8.6) |
|---|---|---|---|
| P1 | byte copy of the approved draft to the final path | yes if the target is absent or byte-equal to the draft | `sha256` of the draft equals the approved hash; an existing final file equals the draft apart from P2, P4, P5 blocks, else stop |
| P2 | replace the end-section header block and the status line: Clay's go quoted, UTC time, draft hash, ledger `FINAL` state, G2 changes | yes (replace by section ID) | section present with the approved hash |
| P3 | follow-up writes Clay chose | no (remote): marker `<!-- sc:761:followup:g<N> -->`, read all comment pages before and after an uncertain response, never overwrite a changed marker, `Approved` read before each write (FR-2.7, FR-7.6) | reconcile remote results first; a local copy does not prove P3 done |
| P4 | decision log, one row per slot | yes (replace) | rows = slot IDs = still-open gaps |
| P5 | one change-log line | yes (keyed by line ID) | present once |

Resume order: read durable state (typed go, approved hash, ledger, final file, remote results), then continue at the first step whose check fails; unknown content or missing approval evidence stops the run (FR-8.6). Change budget after G2: three discretionary edits in total plus two for publication; more needs a new `/sc:workflow` plan ending at G2 (FR-8.5), because the repository hard limit counts every block of consecutive changed lines.

### 3.6 Pull request and comment (story steps 9 and 10)

Commit on `clayphi/issue-761`, staging named paths only: the final file and `.dev/tasks`, never `.claude/` or `.dev/issues/` (FR-2.8). `/sc:pr-submit --monitor 3 --head clayphi/issue-761 --base integration` carries the Decided block, the G1 answers, a verbatim copy of the decision log, every `differs` mark, the draft-to-final diff and every `held` record; `Fixes #761` only if all four issue acceptance criteria hold, else `Refs #761` (FR-8.8). That command applies verified fixes itself and has no hold lane, so the design adds one named exception (FR-8.9): frozen lines (verdict, state, owner, slot, decision) are compared with the commit that added the final file; if a fix cycle touches one, it stops before the fix commit, leaves the edit uncommitted, replies `held for owner decision`, tells Clay and records the deviation in the pull request body.

One comment on #761 after the pull request is open (marker `<!-- sc:761:coverage -->`): an 18-row summary, the open decisions and a link to the file at the PR head SHA; edited in place only when frozen lines match; marker searched across all comment pages before posting (FR-2.6). `Approved` is read before every create or edit of any issue or comment, because a comment or edit by another login voids an approval (`predicates.py:291-293`, FR-2.7).

## 4. Failure handling

| Failure | Detection | Handling |
|---|---|---|
| Session dies mid-build | resumed `/sc:implement` reads the ledger; draft hash and snapshot of untracked files at task start | resume at the first unfinished step; sections replaced by stable ID; validate the saved whole-draft hash before trusting finished steps (FR-8.6) |
| Source cannot be read (ClickUp, IronOrca bodies, IronbellyGroup repos, truncated list) | inventory record shows `denied` or `truncated` | mark `UNVERIFIED`; never `not at all` on a truncated or denied search; any bounded-review decision is Clay's at G2 (FR-4.5, FR-4.11) |
| Source moves between G2 and publication | re-read of every register row before story step 9 | no verdict, owner or slot moved: one P5 line; otherwise stop for Clay (FR-8.7) |
| Crash between P1 and P5 | resume checks above | repair the end section by section replacement; never overwrite a final file blindly |
| Lost comment response | marker search over all pages | reconcile; several matches stop the run (FR-2.6) |
| Target issue is `Approved` | `Approved` read before the write | write nothing; `held: #N approved` in the pull request body and `result.md` (FR-2.7) |
| Automated fix cycle edits a frozen line | diff against the commit that added the final file | stop before the fix commit; hold for Clay (FR-8.9) |
| Clay never answers a slot | slot status `pending` in the log | `Refs #761`, `outcome: partial` (FR-8.8, FR-8.11) |

## 5. Interfaces and constraints taken from the repository

- `/sc:implement` (managed package): never waits; archives on success; refuses to run tasks on an archived package; stages `.dev/tasks` only via story step 9.
- Story file: step 6 is the only written stop; step 9 stages `.dev/tasks`, never `.dev/issues/` or `.claude/`; step 10 requires `/sc:pr-submit --monitor 3`; `result.md` has exactly three lines.
- Repository rules: branch from `integration`; upstream repository never touched; a change over five edits or more than one source file needs a written plan (hence FR-8.5).
- R37 and R38 are the rulings the simplification verdicts are judged against (`requirements.md:63-64`); R33's ship-gate constant is now `True` (`launch.py:48`, PR #851), which is why #772 and #891's premises are stale (RC-1).

## 6. Traceability

| Requirement group | Design element |
|---|---|
| FR-1, NG | section 1 |
| FR-2 (form, draft, comment, `Approved`) | 3.1, 3.4, 3.6 |
| FR-3 (schema, verdicts, states, slots) | 3.1 |
| FR-4 (evidence, inventories, volatile, corrections) | 3.2 |
| FR-5 (rank, conflicts, story mapping) | 3.1, 3.2, step 2 of 3.3 |
| FR-6 (simplification) | step 5 of 3.3 |
| FR-7 (decisions, follow-ups) | 3.1, 3.5 |
| FR-8 (process, gates, publish, resume, frozen lines) | 3.3 to 3.6, 4 |
| AC-1 to AC-16 | acceptance column of 3.3, checks in 3.5 and 4 |
| RK-1 to RK-14 | section 4 |
| O-1 to O-8 | section 7 |

## 7. Decisions for Clay at G1 (defaults apply until he answers)

O-1 final path (default `.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md`; alternative `docs/designs/`); O-2 whether `fully` needs a built cover (default: no); O-3 when the #761 comment is posted (default: after the G2 go, once the pull request is open); O-4 whether the 24 Nov PASS1 calls stand (default: re-confirm each); O-5 whether a comment counts as a repository change (default: yes, held to G2); O-6 #771's reading of R38 (D); O-7 Clay's #717 comment as cover for gaps 13 and 14 (default: not cover); O-8 gap 16 owners (default: per sub-claim, confirmed by the re-read). Each answer is recorded in the Decided block and in the pull request body (FR-7.1); a session never answers for Clay.

## 8. Risks carried into the plan

State drift before G2 and before step 9 (RK-1, RK-12); the untracked Iteration 4 plan (RK-2); the story list overstating cover (RK-3); partial access read as absence (RK-9); crash mid-publish (RK-10); a fix cycle changing approved findings (RK-13). Probability and impact ratings are in section 10.1 of `merged-requirements.md`.

## 9. Revision 1: findings of the review of the first plan

The first plan built from sections 1 to 8 (package `TASK-WF-design-20261128-224722`) was reviewed before any build: `.dev/reflect/pre-design-20261128225158/REPORT.md` (the full card is `adversarial/merged-review-card.md` in the same folder). Verdict FAIL, 8 Blocking, 13 Medium, 5 Note. This section changes the plan that is generated from this source. Where it conflicts with sections 1 to 8 (in particular lines 78, 87 and 130 of this file), this section wins. The plan that results from this source is the plan for the same work: the draft, the same 18 gaps, the same stop at G2.

### 9.1 Blocking findings the new plan must fix

- B-1 (M-01). The plan header (the Goal line or the first Constraints bullet) says: the saved memory "E2 stories: no-stop" does not govern story 761; `761.md:15` orders both stops; no session answers a slot or any of the questions O-1 to O-8.
- B-2 (M-02). Staging. The plan must not say that nothing is staged. The repository rule and the managed executor stage `.dev/tasks` (the package, its `progress.md` ledger and its `artifacts/`). The Goal says: nothing is committed, commented or filed, and the draft is never staged; `.dev/tasks` is staged as the repository rule requires. The read-only rule allows exactly one `git add` form, `git add .dev/tasks`, and never stages the draft, `next-steps.md`, `.claude/` or `.dev/issues/`. The final check of the last task is `git diff --cached --name-only` and lists only paths under `.dev/tasks/`; the draft and `next-steps.md` are not staged. The STOP string stays byte for byte as in section 3.4. Beside every copy of it (the draft status line, the Constraints, `g2-summary.txt` and the printed summary) the plan adds one scope line: "`.dev/tasks` is staged by repository rule and is not a breach of this STOP; every other path stays unstaged until Clay's go."
- B-3 (M-03). Clay's answers. Before the first task the plan reads the Decided block of `.dev/issues/761/issue-summary.md`. An answer to O-1 to O-8 replaces its default only when the entry is attributed to Clay in his own words (quoted, with its date); a bullet a session wrote itself, or one without attribution, is not an answer and the default stands. Every rule or check that depends on a default is worded "default O-n unless the Decided block holds Clay's answer": O-1 (final path, used by the absence check of the last task), O-2 (whether `fully` needs a built cover), O-4, O-7 (whether the #717 comment counts as cover) and O-8. The last task prints each of O-1 to O-8 as `answered (Clay, <date>)` or `default`. The plan names the step that writes the answers: Clay's answers are appended to the Decided block after the G1 go and before `/sc:implement`; no build task writes them.
- B-4 (M-04). Resume safety during the build. After each task that writes the draft, the task appends one line to `./artifacts/draft-hashes.txt`: `T<n> whole=<sha256> section:<id>=<sha256> ...` with one sha256 per section body. At the start of every task after Task 1 the executor recomputes the hashes and compares them section by section. A section outside the task's write set must equal the last line; a section inside the write set may differ (a crashed attempt). Any other difference, or a missing, empty or unreadable hash file, stops the run for Clay. The `register` section is exempt only for appended rows (rows hashed earlier must be unchanged). Each task lists the sections it replaces, `register` included. The final hash of the last task continues the same file. The file holds hashes only, never findings.
- B-5 (M-05). Order of the last two tasks, written literally. The first of the two re-checks every register row and cited line and writes its edits and one change-log line per change; if the re-check moves any claim to `not at all` or uncovered, it adds the search-scope record (command, limit, count, total, date) before the recount. The second recounts every roll-up, builds the summary table, the slot checks, the `differs` list and the search-scope checks, then takes the hash, then prints. This differs on purpose from the sentence order of section 3.3 step 7, because entries edited by the re-check must not keep a roll-up computed before the edit. The hash check, the staged-path check, the final-path absence check and the single line `no change since read` sit on the last task.
- B-6 (M-06). The second stop. The task that corrects `.dev/issues/761/next-steps.md` says: the second stop is after step 4 and after story step 8, before story step 9; at that stop print again the saved G2 summary after recomputing the sha256 of the draft and comparing it with the printed hash, stop on any difference, then wait; story step 9 starts only when the end section holds a P2 block quoting a go Clay typed after that print. It names the path of `g2-summary.txt` as a repo-relative path: `.dev/tasks/done/<package id>/artifacts/g2-summary.txt`, or the same path under `.dev/tasks/to-do/` if `/sc:implement` printed archive-blocked (`<package id>` is the `slug` of the plan; `./artifacts/` does not resolve from `next-steps.md` after the package moves). The acceptance of that task contains the phrases `print again`, `P2`, `typed after` and the path.
- B-7 (M-07). Iteration 3 work. The register task adds `.dev/iterations/iteration-3/epics/E1-ryan.md` and the Iteration 3 story file of each cover issue (771, 772, 774, 777, 790, 816, 818, 753, 698, 901) as register rows, and records the `.dev/iterations/iteration-3/stories/` listing as one inventory record. Per issue: read the story if one exists, else record `no Iteration 3 story` (the listing is expected to show none for 773, 776, 775, 770, 722, 891, 781, 727 and 820; check it). The tasks for conflict rows K-1, K-2, K-3 and K-5 and for gaps 5, 11, 12 and 15 each name the E1 decision line they cite: `E1-ryan.md` lines 122 (#816), 193 (#790), 223 (#771, K-5), 372 (#772, K-3) and 388 (#774 decision, K-1); re-read each line before citing it.
- B-8 (M-08). Every entry carries the anchor `gap-N`. The first line inside each `section:gap-N` is an HTML anchor with the id `gap-N`, so section replacement and the section hashes of B-4 cover it. The skeleton task or the recount task checks that the draft holds 18 such anchors.

### 9.2 Defects found and not graded Blocking: do not repeat them

- M-09. The STOP line the last task prints is the draft's status line verbatim, or the check compares only the STOP sentence (it is made in the same edit as B-5).
- M-10 and M-20. A Constraints bullet names the post-approval parts (publish steps P1 to P5, the re-read before story step 9, the frozen lines) as defined in sections 3.5 and 3.6 and out of the plan's scope. `g2-summary.txt` gets a pointer to them and a first line: "snapshot for draft hash X; valid until the final file exists and its P2 block names a different hash". The file stays whole (the repeat print of B-6 needs it).
- M-11. In the entry tasks, check the register inventory and run a keyword search per repository for cover the story missed; the search-scope task updates the entry if a search finds cover.
- M-12. The read-only rule reads "read-only commands such as ..." and "every `gh` call names its repository explicitly (`--repo`, a `repos/IronbellyOrg/...` path or `--owner IronbellyOrg`)"; commands the tasks need (`crontab -l`, `gh repo list IronbellyGroup`, `sha256sum`, `date -u`, git reads) are allowed by name.
- M-13. The Project board read names its command form (`gh project item-list <number> --owner IronbellyOrg --limit 1000`, the number found with `gh project list --owner IronbellyOrg`) and the register task's checks cover it; the default limit returns 30 of 331 items.
- M-14. Step checks read "marked X if the re-read confirms Y, otherwise record the change" and never fix a predicted verdict (the notes are a lead, section 3.2).
- M-15. The final checks diff every quoted gap text against the issue, check that every "none" has a reason, that every `built` cites a pull request number, merge SHA and date, and that the gaps without a simplification suggestion read `not applicable` in `simplification` (FR-6.6).
- M-16. A resumed task reuses an existing `S-nn` register id; a check confirms no source has two rows; each task lists `register` among its sections.
- M-17. Every read of the Coder repository passes a ref pinned to the Coder SHA recorded in the header.
- M-18. The entry task for gap 14 re-reads #816 and marks it; the tasks for gaps 13 and 14 check that #816 carries a mark with a quote.
- M-19. The conflict task names one answer owner per sub-claim of K-7 (Coder#552 and IronClaude #925) and adds K-7 to the exceptions of its check.
- M-21. A read of a sibling worktree uses `git --no-optional-locks -C <path> status --short`.
- Notes. Write "prints nothing" instead of "unchanged since the plan started"; check each section id for both markers instead of one count; save a copy of `next-steps.md` to `./artifacts/` before editing it and compare against that copy; add #339 as a neighbour of K-1.

## Revision 1

- Replaces package: TASK-WF-designRev1-20261128-235657 (archived under .dev/tasks/archive/TASK-WF-designRev1-20261128-235657/)
- Review report: .dev/reflect/pre-designRev1-20261129001057/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-designRev1-20261129-012348 (archived under .dev/tasks/archive/TASK-WF-designRev1-20261129-012348/)
- Review report: .dev/reflect/pre-designRev1-20261129001057/re-review-1/card.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-designRev1-20261129-013237 (archived under .dev/tasks/archive/TASK-WF-designRev1-20261129-013237/)
- Review report: .dev/reflect/pre-designRev1-20261129001057/re-review-2/card.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
