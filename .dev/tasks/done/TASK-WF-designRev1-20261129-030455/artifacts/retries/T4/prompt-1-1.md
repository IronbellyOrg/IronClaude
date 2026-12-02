98689df0473d2c3aa1d65ff70bed14855d0e6ef3
Review one task for spec compliance.

Task brief: ## Task 4: Correct the second-stop line in next-steps.md

Depends on: Task 3

Writes: none (the draft is not written; the file changed is `.dev/issues/761/next-steps.md`).

First save a copy of `.dev/issues/761/next-steps.md` as `./artifacts/next-steps.before.md`. Then edit `.dev/issues/761/next-steps.md` only: its last bullet line says the agent stops after step 3 and again after its findings and waits before step 4. Change that bullet to name the second stop precisely: the second stop is after step 4 (`/sc:implement`) and after story step 8 (Confirm), before story step 9 (Commit and push); the findings go to Clay for the G2 go before any commit (spec FR-8.3(b), source section 3.4). The bullet also says: at that stop print again the saved G2 summary after recomputing the sha256 of the draft and comparing it with the printed hash, stop on any difference, then wait; story step 9 starts only when the end section of the final file (the answered O-1 path in the Decided block of `.dev/issues/761/issue-summary.md`, default `.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md`; never the draft, which stays byte-identical to the approved hash) holds a P2 block quoting a go Clay typed after that print and naming the approved draft hash. It names the summary as a repo-relative path: the package's `artifacts/g2-summary.txt` under `.dev/tasks/done/<package id>/`, or under the same package id in `.dev/tasks/to-do/` if `/sc:implement` printed archive-blocked (`<package id>` is the `slug` in this plan's frontmatter; `./artifacts/` does not resolve from `next-steps.md` after the package moves). Change nothing else in the file and do not stage it.

Acceptance criteria:
- `.dev/issues/761/next-steps.md` contains the phrases `after step 4`, `story step 8`, `before story step 9`, `print again`, `P2`, `final file`, `typed after` and the path `artifacts/g2-summary.txt`, and `diff ./artifacts/next-steps.before.md .dev/issues/761/next-steps.md` shows only that bullet changed.
- The file is not in `git diff --cached --name-only`.

AC ids (source order):
T4.AC1: `.dev/issues/761/next-steps.md` contains the phrases `after step 4`, `story step 8`, `before story step 9`, `print again`, `P2`, `final file`, `typed after` and the path `artifacts/g2-summary.txt`, and `diff ./artifacts/next-steps.before.md .dev/issues/761/next-steps.md` shows only that bullet changed.
T4.AC2: The file is not in `git diff --cached --name-only`.
Global constraints: - The saved memory "E2 stories: no-stop" does not govern story 761 (`761.md:15` orders both stops). No session answers a slot or any of the questions O-1 to O-8 of source section 7.
- The draft is the one deliverable: `.dev/issues/761/gap-coverage-761.draft.md`, called "the draft" below. It is never staged and never committed. The only other file a task may change is `.dev/issues/761/next-steps.md` (Task 4) and files under `./artifacts/` of this package.
- The spec is `.dev/brainstorms/20261128-211948-761-gap-coverage/merged-requirements.md`; requirement IDs (FR-n.m, AC-n, K-n, RK-n, O-n, RC-n) are its IDs. The design is this package's `./source.md` (section 3.1 schema, 3.2 research procedure, 3.3 steps; section 9 "Revision 1" fixes the defects of the first plan and wins where it conflicts with sections 1 to 8). Evidence digests: `.dev/brainstorms/20261128-211948-761-gap-coverage/enrichment/codebase-context.md` (sections 0 to 5, called "the enrichment") and `enrichment/research-deep.md`. The story is `.dev/iterations/iteration-3/stories/761.md` (cited `761.md:<line>`). The gap text is the body of issue 761: `gh issue view 761 --repo IronbellyOrg/IronClaude --json body`.
- Baseline: IronClaude `origin/integration` at `44e877319` (code and tracked docs are read in this worktree, which is at that commit). The enrichment is a lead, never proof: every verdict rests on a source read in this run (FR-4.1). Remarks in the tasks such as "stale", "built, not wired" or "premise stale" are leads from the enrichment: a check reads "marked X if the re-read confirms Y, otherwise record the change".
- Answers to the open questions: before Task 1, read the Decided block of `.dev/issues/761/issue-summary.md`. An answer to O-1 to O-8 replaces its default only when its entry is attributed to Clay in his own words (quoted, with its date); a bullet a session wrote itself, or one without attribution, is not an answer and the default stands. Every rule below that depends on a default (O-1 final path, O-2 whether `fully` needs a built cover, O-4 the 24 Nov PASS1 calls, O-7 the #717 comment as cover, O-8 gap 16 owners) holds "default O-n unless the Decided block holds Clay's answer". Clay's answers are appended to the Decided block after the G1 go and before `/sc:implement`; no task of this plan writes them.
- Read-only commands such as `gh issue view`, `gh pr view`, `gh issue list`, `gh search issues`, `gh api` GET, `gh project list`, `gh project item-list`, `gh repo list`, `git show`, `git grep`, `git log`, `git status`, `git diff`, `crontab -l`, `sha256sum`, `date -u`, Read, Grep and Glob. Every `gh` call names its repository explicitly (`--repo IronbellyOrg/<repo>` with IronClaude, Coder, IronOrca or IronFlow, a `repos/IronbellyOrg/<repo>/...` path, or `--owner IronbellyOrg`; the IronbellyGroup list is `gh repo list IronbellyGroup`). Every read of the Coder repository passes the ref pinned to the Coder SHA recorded in the draft header. Nothing touches `SuperClaude-Org/SuperClaude_Framework`. No GitHub write of any kind (no comment, issue, label, field), no commit, no push. The only `git add` is `git add .dev/tasks`, which the repository rule and the managed executor require for this package; the draft, `next-steps.md`, `.claude/` and `.dev/issues/` are never staged. A read of a sibling worktree (`gaps-761-new-j`, `gaps-761-research`, folders next to this worktree's folder) uses `git --no-optional-locks -C <path> status --short` and never changes it.
- The IronFlow Iteration 4 plan is an untracked local folder; its path, clone HEAD and file dates are in the enrichment section 0. Cite it with path, line and file modification time and tag it `volatile` (FR-4.4). Sources that cannot be read (ClickUp, IronOrca bodies beyond titles, IronbellyGroup repositories, host logs `audit.jsonl` and `dispatch.json`) are `UNVERIFIED` and never raise a verdict (FR-4.5).
- Inventory record for every list, search or board read: command, limit, count returned, total. A count equal to the limit is `truncated`; `denied`, `empty` and `truncated` are distinct; a `not at all` never rests on a truncated or denied search; an `org:` search is not proof, use `repo:` qualifiers or `gh repo view` (FR-4.11).
- Section markers: every replaceable part of the draft sits between two invisible HTML comment lines, an opening one whose text is `section:<id>` and a closing one whose text is `/section:<id>`. A task replaces its sections by ID and never appends a second copy (FR-8.2, FR-8.6). Ids: `header`, `register`, `summary`, `gap-1` to `gap-18`, `simplification`, `conflicts`, `story-lines`, `search-scope`, `end`. The first line inside each `section:gap-N` is an HTML anchor with the id `gap-N`, so section replacement and the section hashes cover it.
- Resume safety (hash file): every task that writes the draft appends one line to `./artifacts/draft-hashes.txt` as its last action, after its final edit of the draft, and appends one further line with the same `T<n>` after any review fix pass, repair or retry attempt that changes or restores a section of the draft, so that the last line always equals the hashes of the draft as it now stands (a task is not complete while it does not): `T<n> whole=<sha256> section:<id>=<sha256> ...` with one sha256 per section body between its two markers. Every task after Task 1 starts by recomputing these hashes and comparing them section by section: a section outside the task's `Writes` list must equal the last line; a section inside it may differ (a crashed attempt). Any other difference, or a missing, empty or unreadable hash file, stops the run for Clay. The `register` section is exempt only for appended rows (rows hashed earlier must be unchanged). The file holds hashes only, never findings. The review of every task that writes the draft compares the `whole=` value of the last line of the hash file with `sha256sum` of the draft. Each task names its `Writes` sections, `register` included when it adds rows.
- Register rows: a task that needs a source reuses its existing `S-nn` row and adds a row only for a source with none; a source never has two rows.
- Entry shape (FR-3.3): the anchor line, then `### Gap N: <title verbatim>`, then the gap text quoted word for word from the issue, then these eleven fields in this order, each as a bold label: `**premise**`, `**claims**`, `**coverage**`, `**cover items**`, `**state**`, `**remaining**`, `**story mapping**`, `**simplification**`, `**conflicts**`, `**owner decision**`, `**re-check when**`. Citations use source IDs `S-nn` from the register, not raw URLs (FR-3.2). Claims are `GN.c1`, `GN.c2` and so on. Before the verdict of every entry (Tasks 5 to 21 and 25) the task checks the Task 2 inventory and runs a keyword search per repository (`gh search issues <keywords> --repo IronbellyOrg/<repo>`, one per repository) for cover the story missed, records command, limit, count and total, and adds any cover found.
- Verdict vocabulary (FR-3.4 to FR-3.6): coverage is `fully`, `partly`, `not at all` or `n/a`. `fully` needs, for every live sub-claim, an owner issue or ruling whose quoted text would close it if done as written (default O-2: no built cover is needed), and no unresolved equal-or-higher-rank conflict, and no support resting only on a `volatile` source. Neighbours, umbrellas and unanswered comments never qualify. The roll-up is mechanical: `fully` only if every live sub-claim is fully covered, `not at all` only if none is covered, otherwise `partly`; an equal-rank conflict caps at `partly`. A stale-premise sub-claim leaves the roll-up (`premise stale: <evidence>`); a gap with no live sub-claim shows `still applies: no (premise stale: <evidence>)`, coverage `n/a`, plus a slot. State per cover item: `built` (merged pull request with number, merge SHA and date, and the behavior present and wired at the baseline, path:line), `built, not wired` (counts as none), `planned-scheduled`, `planned-unscheduled`, `decided` (a ruling with nothing to build), `none`. Roles: owner, dependant, neighbour, ruling. Coverage never implies built (FR-4.2, FR-3.6).
- Rank of sources (FR-5.1): R37 and R38 (`.dev/releases/backlog/issue-watcher-zero-setup/requirements.md` lines 63 and 64) and code at the baseline first; other R rules next; the story's Decided block and its decided-on-other-issues lines (`761.md:18-57`) fix which issue is cited as owner and that nothing new is filed, never the verdict word or state; covering-issue text and tracked contract and design text; proposals; Iteration 4 plan text; earlier drafts. Where a story line implies more than the roll-up gives, show `decided cover: #N (761.md:L)`, the evidence verdict and `differs: <limiting quote>` (FR-3.8). Every issue the story names for the gap appears in `story mapping` marked `confirmed`, `partly` or `does not cover` with a quote of the sentence that limits its scope (FR-5.5). #901 is never restart cover for gap 12.
- Owner-decision slot (FR-3.9): `slot: S<n>` with the question, the options from the owner issue's own list, and a labelled recommendation with reason. Slots hold no answer; answers are written only after G2. A slot is required when coverage is not `fully`, the only cover is `planned-unscheduled`, a conflict is named, a `differs` is shown, or no live sub-claim remains. Otherwise the field reads `no decision needed`. The next free slot number is the highest `S<n>` already in the draft plus one.
- Out of this plan's scope, defined in `./source.md` sections 3.5 and 3.6: the publish steps P1 to P5, the re-read of every register row before story step 9, the frozen lines, the pull request and the #761 comment. No task of this plan performs them.
- STOP string: `STOP at G2: no git add, commit, push, comment or filing until Clay types go in this session` is written byte for byte wherever this plan says "the STOP string". Beside every copy of it (the draft status line, the printed summary and `g2-summary.txt`) the task writes one scope line: `.dev/tasks` is staged by repository rule and is not a breach of this STOP; every other path stays unstaged until Clay's go.
- Every fact the task needs is named in the task; no task relies on another task's chat output. A task that uses an ID from another task reads it from the draft.
Start sha: 98689df0473d2c3aa1d65ff70bed14855d0e6ef3
Diff against the start snapshot: 
Touched files (name-status against the start snapshot):
M	.dev/issues/761/next-steps.md
A	.dev/tasks/to-do/TASK-WF-designRev1-20261129-030455/artifacts/next-steps.before.md

Unified diff (start snapshot to the work tree; ledger, retries folder and codegraph note excluded):
diff --git a/.dev/issues/761/next-steps.md b/.dev/issues/761/next-steps.md
index 578b67276..e7721946d 100644
--- a/.dev/issues/761/next-steps.md
+++ b/.dev/issues/761/next-steps.md
@@ -13,4 +13,4 @@ Run these in order, after the `/model` line. `/sc:issue` itself does not run the
 4. `/sc:implement <plan path printed by step 3>`
 
 - Effort estimate: 24 hours
-- The story file `.dev/iterations/iteration-3/stories/761.md` sets Plan approval: yes, so the agent stops after step 3 and again after its findings, and waits for the owner's go before step 4 or any change.
+- The story file `.dev/iterations/iteration-3/stories/761.md` sets Plan approval: yes, so the agent stops after step 3 and waits for the owner's approval before step 4. The second stop is after step 4 (`/sc:implement`) and after story step 8 (Confirm), before story step 9 (Commit and push): the findings go to Clay for the G2 go before any commit (spec FR-8.3(b), source section 3.4). At that stop print again the saved G2 summary, `.dev/tasks/done/<package id>/artifacts/g2-summary.txt` (or `.dev/tasks/to-do/<package id>/artifacts/g2-summary.txt` if `/sc:implement` printed archive-blocked; `<package id>` is the `slug` in the plan's frontmatter), after recomputing the sha256 of the draft and comparing it with the printed hash; stop on any difference, then wait. Story step 9 starts only when the end section of the final file (the answered O-1 path in the Decided block of `.dev/issues/761/issue-summary.md`, default `.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md`; never the draft, which stays byte-identical to the approved hash) holds a P2 block quoting a go Clay typed after that print and naming the approved draft hash.
diff --git a/.dev/tasks/to-do/TASK-WF-designRev1-20261129-030455/artifacts/next-steps.before.md b/.dev/tasks/to-do/TASK-WF-designRev1-20261129-030455/artifacts/next-steps.before.md
new file mode 100644
index 000000000..578b67276
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designRev1-20261129-030455/artifacts/next-steps.before.md
@@ -0,0 +1,16 @@
+/model claude-gw-tier1b (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)
+
+# Next steps for #761
+
+Plan boundary: after step 3
+
+Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.
+
+1. `/sc:brainstorm "Coverage document for the 18 potential gaps in the issue watcher and coordinator (issue 761)" --depth deep --research deep --codebase --blind`
+   - Input: `@.dev/issues/761/issue-summary.md`
+2. `/sc:design <brainstorm dir>/merged-requirements.md --type architecture --format spec`
+3. `/sc:workflow <design doc from step 2> --depth deep --handoff none`
+4. `/sc:implement <plan path printed by step 3>`
+
+- Effort estimate: 24 hours
+- The story file `.dev/iterations/iteration-3/stories/761.md` sets Plan approval: yes, so the agent stops after step 3 and again after its findings, and waits for the owner's go before step 4 or any change.


Codegraph context
index_state: stale
checked_at: 2026-11-29T03:24:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-761
projectPath: not used
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: this task changes no source symbol (it writes plan-owned markdown and text files), so there are no dependents outside the diff.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
