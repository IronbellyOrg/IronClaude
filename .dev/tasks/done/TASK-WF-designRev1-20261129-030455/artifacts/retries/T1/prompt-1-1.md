b7977934026e821e99299801a6d2ba1ce2cf8b1b
Review one task for spec compliance.

Task brief: ## Task 1: Create the draft skeleton with the header and the stop line

Writes: `header`, `register`, `summary`, `gap-1` to `gap-18`, `simplification`, `conflicts`, `story-lines`, `search-scope`, `end` (skeleton only).

Read the Decided block of `.dev/issues/761/issue-summary.md` first and record, in `./artifacts/decided-answers.txt`, for each of O-1 to O-8 either `answered (Clay, <date>): <quote>` or `default`. Then create `.dev/issues/761/gap-coverage-761.draft.md` with the layout of source section 3.1 and FR-3.1: header section, source register, summary table, 18 empty entry sections, simplification table, conflict register, story lines naming no gap, search-scope appendix, and the end section `## Approval, decisions and later changes` containing the text `pending G2`. Header fields: `schema: 1`, the baseline (IronClaude `integration` `44e877319`, Coder `main` read from `gh api repos/IronbellyOrg/Coder/commits/main`, the IronFlow clone HEAD from the enrichment section 0), the gh read time in UTC from `date -u`, author `clayphi`, and the status line exactly: `status: draft, not approved. STOP at G2: no git add, commit, push, comment or filing until Clay types go in this session`, followed on the next line by the scope line of the Constraints. Each of the 18 entry sections holds the anchor line `<a id="gap-N"></a>`, its heading `### Gap N: <title verbatim from the issue>` and the line `pending`. Write section markers as the Constraints define. Create `./artifacts/draft-hashes.txt` with the first line for this task.

Acceptance criteria:
- The file exists; `grep -c '^### Gap ' .dev/issues/761/gap-coverage-761.draft.md` prints 18, the headings run from Gap 1 to Gap 18 in order, and `grep -c '<a id="gap-' .dev/issues/761/gap-coverage-761.draft.md` prints 18.
- For each id listed in the Constraints, `grep` finds both its opening and its closing marker (check each id, not one total count).
- The status line is present verbatim in the first 12 lines with the scope line right after it, the header carries a UTC time and the baseline SHAs, and the draft path is absent from `git diff --cached --name-only` and `git status --short` shows it untracked.
- The titles equal the titles in the issue body (diff against `gh issue view 761 --repo IronbellyOrg/IronClaude --json body`).
- `./artifacts/decided-answers.txt` has eight lines, one per question, each `answered (Clay, <date>)` with a quote or `default`; `./artifacts/draft-hashes.txt` exists and its first line starts `T1 whole=`.

AC ids (source order):
T1.AC1: The file exists; `grep -c '^### Gap ' .dev/issues/761/gap-coverage-761.draft.md` prints 18, the headings run from Gap 1 to Gap 18 in order, and `grep -c '<a id="gap-' .dev/issues/761/gap-coverage-761.draft.md` prints 18.
T1.AC2: For each id listed in the Constraints, `grep` finds both its opening and its closing marker (check each id, not one total count).
T1.AC3: The status line is present verbatim in the first 12 lines with the scope line right after it, the header carries a UTC time and the baseline SHAs, and the draft path is absent from `git diff --cached --name-only` and `git status --short` shows it untracked.
T1.AC4: The titles equal the titles in the issue body (diff against `gh issue view 761 --repo IronbellyOrg/IronClaude --json body`).
T1.AC5: `./artifacts/decided-answers.txt` has eight lines, one per question, each `answered (Clay, <date>)` with a quote or `default`; `./artifacts/draft-hashes.txt` exists and its first line starts `T1 whole=`.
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
Start sha: b7977934026e821e99299801a6d2ba1ce2cf8b1b
Diff against the start snapshot: 
Touched files (name-status against the start snapshot):
A	.dev/issues/761/gap-coverage-761.draft.md
A	.dev/tasks/to-do/TASK-WF-designRev1-20261129-030455/artifacts/decided-answers.txt
A	.dev/tasks/to-do/TASK-WF-designRev1-20261129-030455/artifacts/draft-hashes.txt

Unified diff (start snapshot to the work tree; ledger, retries folder and codegraph note excluded):
diff --git a/.dev/issues/761/gap-coverage-761.draft.md b/.dev/issues/761/gap-coverage-761.draft.md
new file mode 100644
index 000000000..8cf31fbf3
--- /dev/null
+++ b/.dev/issues/761/gap-coverage-761.draft.md
@@ -0,0 +1,164 @@
+# Gap coverage for issue 761 (draft)
+
+<!-- section:header -->
+schema: 1
+status: draft, not approved. STOP at G2: no git add, commit, push, comment or filing until Clay types go in this session
+`.dev/tasks` is staged by repository rule and is not a breach of this STOP; every other path stays unstaged until Clay's go.
+author: clayphi
+gh read time (UTC): 2026-11-29T03:25:57Z
+baseline IronClaude: `integration` at `44e877319`
+baseline Coder: `main` at `0aaf1143c87726fd5fef7dfa224ee8fc088dedbc` (read with `gh api repos/IronbellyOrg/Coder/commits/main`; commit date 2026-11-27T21:56:45Z)
+baseline IronFlow: clone HEAD `a04c2754`, branch `docs/agent-work-coordinator-spec` (value taken from the enrichment section 0, not re-read in this task; the Iteration 4 plan folder is untracked and `volatile`)
+<!-- /section:header -->
+
+<!-- section:register -->
+## Source register
+
+pending
+<!-- /section:register -->
+
+<!-- section:summary -->
+## Summary table
+
+pending
+<!-- /section:summary -->
+
+## Gap entries
+
+<!-- section:gap-1 -->
+<a id="gap-1"></a>
+### Gap 1: Humans work by clicking in GitHub.
+pending
+<!-- /section:gap-1 -->
+
+<!-- section:gap-2 -->
+<a id="gap-2"></a>
+### Gap 2: The two approvals will be done by agents anyway, by hand, every time.
+pending
+<!-- /section:gap-2 -->
+
+<!-- section:gap-3 -->
+<a id="gap-3"></a>
+### Gap 3: Issues don't move between stages.
+pending
+<!-- /section:gap-3 -->
+
+<!-- section:gap-4 -->
+<a id="gap-4"></a>
+### Gap 4: The coordinator has no skill, agent or command.
+pending
+<!-- /section:gap-4 -->
+
+<!-- section:gap-5 -->
+<a id="gap-5"></a>
+### Gap 5: Nothing hands a claim to the coordinator.
+pending
+<!-- /section:gap-5 -->
+
+<!-- section:gap-6 -->
+<a id="gap-6"></a>
+### Gap 6: No single point of contact, and no way to reach us.
+pending
+<!-- /section:gap-6 -->
+
+<!-- section:gap-7 -->
+<a id="gap-7"></a>
+### Gap 7: Maybe a lot of moving pieces.
+pending
+<!-- /section:gap-7 -->
+
+<!-- section:gap-8 -->
+<a id="gap-8"></a>
+### Gap 8: Any comment after approval cancels it, silently.
+pending
+<!-- /section:gap-8 -->
+
+<!-- section:gap-9 -->
+<a id="gap-9"></a>
+### Gap 9: Plan approval on every stage.
+pending
+<!-- /section:gap-9 -->
+
+<!-- section:gap-10 -->
+<a id="gap-10"></a>
+### Gap 10: No build step through the watcher.
+pending
+<!-- /section:gap-10 -->
+
+<!-- section:gap-11 -->
+<a id="gap-11"></a>
+### Gap 11: Nothing carries work to the finish.
+pending
+<!-- /section:gap-11 -->
+
+<!-- section:gap-12 -->
+<a id="gap-12"></a>
+### Gap 12: Workers that die wait for a person.
+pending
+<!-- /section:gap-12 -->
+
+<!-- section:gap-13 -->
+<a id="gap-13"></a>
+### Gap 13: Throughput is low.
+pending
+<!-- /section:gap-13 -->
+
+<!-- section:gap-14 -->
+<a id="gap-14"></a>
+### Gap 14: Only IronbellyOrg repos are watched by default.
+pending
+<!-- /section:gap-14 -->
+
+<!-- section:gap-15 -->
+<a id="gap-15"></a>
+### Gap 15: Silent skips and a hidden stop.
+pending
+<!-- /section:gap-15 -->
+
+<!-- section:gap-16 -->
+<a id="gap-16"></a>
+### Gap 16: A dead coordinator may not be restarted.
+pending
+<!-- /section:gap-16 -->
+
+<!-- section:gap-17 -->
+<a id="gap-17"></a>
+### Gap 17: The shared login can approve its own work.
+pending
+<!-- /section:gap-17 -->
+
+<!-- section:gap-18 -->
+<a id="gap-18"></a>
+### Gap 18: Docs out of date
+pending
+<!-- /section:gap-18 -->
+
+<!-- section:simplification -->
+## Simplification table (gaps 1, 2, 3 and 7)
+
+pending
+<!-- /section:simplification -->
+
+<!-- section:conflicts -->
+## Conflict register
+
+pending
+<!-- /section:conflicts -->
+
+<!-- section:story-lines -->
+## Story lines that name no gap
+
+pending
+<!-- /section:story-lines -->
+
+<!-- section:search-scope -->
+## Search-scope appendix
+
+pending
+<!-- /section:search-scope -->
+
+<!-- section:end -->
+## Approval, decisions and later changes
+
+pending G2
+<!-- /section:end -->
diff --git a/.dev/tasks/to-do/TASK-WF-designRev1-20261129-030455/artifacts/decided-answers.txt b/.dev/tasks/to-do/TASK-WF-designRev1-20261129-030455/artifacts/decided-answers.txt
new file mode 100644
index 000000000..c65597877
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designRev1-20261129-030455/artifacts/decided-answers.txt
@@ -0,0 +1,8 @@
+O-1: default (final path .dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md; no entry in the Decided block of .dev/issues/761/issue-summary.md answers it)
+O-2: default (`fully` needs no built cover; no entry answers it)
+O-3: default (the #761 comment is posted after the G2 go, once the pull request is open; no entry answers it)
+O-4: default (the 24 Nov PASS1 calls are re-confirmed each; no entry answers it)
+O-5: default (a comment counts as a repository change, held to G2; no entry answers it)
+O-6: default (#771's reading of R38 is not settled; the Decided block holds no answer from Clay)
+O-7: default (Clay's #717 comment is not cover for gaps 13 and 14; no entry answers it)
+O-8: default (gap 16 owners per sub-claim, confirmed by the re-read; no entry answers it)
diff --git a/.dev/tasks/to-do/TASK-WF-designRev1-20261129-030455/artifacts/draft-hashes.txt b/.dev/tasks/to-do/TASK-WF-designRev1-20261129-030455/artifacts/draft-hashes.txt
new file mode 100644
index 000000000..147fc193e
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designRev1-20261129-030455/artifacts/draft-hashes.txt
@@ -0,0 +1 @@
+T1 whole=5c9908989ad9c8c6d4a1271d30ebde85ca0a29b1635ff4fdceb82c63bded32c6 section:header=e630f0fbb97daf7dd10f4384125c490a9d81a02f58dd7ab3cfa18015b7e6998c section:register=650e69f0e75a1736dd8bdce80f2847ba37d060a6cd8cfd44a0fe1ad94b30ce77 section:summary=99a284376e8181c4ce0dae301fcd5a1fe3206fc7a08b54882823169d1eedc8a1 section:gap-1=63d48e45c60f0786027120022f3ec8a0de2b48367bcbc7ff64fafdee58506774 section:gap-2=cfe66812cd9cf5fbda1728a828339288082ed966b5a64ff67e4d98e43741fbb9 section:gap-3=74c5d85c0e79ab6323cfc59fee3a8f73baafa0dd793998f9fcd96fce1a2a3fa4 section:gap-4=a34779911a3a64e22c87c9c659485329441567cffd526fc719d54391be204487 section:gap-5=3eab489832a586b8b7fde774372c6b24743825ab9885c8692c862e0877583c0f section:gap-6=7d71aeddee6c7f2640186c71fb745bd0cfe32cffe46ac3b6f769179f3c1c2b7e section:gap-7=84cddce07dbf025ab1b9a87f9f9e6ac9ee36f215369db6a5ffd886fd76fba844 section:gap-8=c0f7418aa323f3332fa5043001c2df82510b03b3a658221ab54e6d260d3cb257 section:gap-9=18d97795128dac740c1e3b86fe296e489dc41dbfff4ef0043f6bcb59eef8e2ca section:gap-10=7a45679f0585619fac477c0c22f63a0bdba994f0781e7e5cf30e41be7ddf8226 section:gap-11=8bf4ecc640a424b2c1f1dd3c4fd4df3ebf23b57a60219555f58b849412377d58 section:gap-12=c3bd136895532c02c1eddd952481dae1756493a0d4cac320acbf0320102abd96 section:gap-13=99a7727c69d0bb3d602430e9c44552aa51d9cc1594c03bbd4d4f82b40a702c4c section:gap-14=5588f3f179d3e7f59ceac54129f4f3a59eede50f75a3d7295d7c38cbcdee0a86 section:gap-15=b460c39a1a92e52decf029e4d9539e790eef572c3ec301be4fc0e851ca86cfe3 section:gap-16=b08e483b863b34d69e7e47f0996e102d170da3850740cc6c4f5628f8e031cfd7 section:gap-17=300b4b19d48d1ae883034383040ac4f2af258f32ed9b39736173d05a286bc5f1 section:gap-18=4cf5355fa994fc26730aec74d68d937e3de2dacaa56d5edc6403197ed58104a1 section:simplification=b5e06d51db140dfae1df457e1355135f4cc3f6804c4a857bd9258d29c51f1e5a section:conflicts=b71efcada9643eb324b302a89881067f95ce891928fd4354106e7603f8cc37a8 section:story-lines=7dee0773ece202afefe1b172bc192e86f79e08622410a74d4dfd3db8c587d048 section:search-scope=fd90d4984e1fca65c9ede7d33301e948bf67749aba79c55e0a3014f2afea4ebb section:end=1f04c11f8f0242dfcf738ebe4031d8f0bf5968591b4814bc2fc29103b6adbf45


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
