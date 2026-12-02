# New sources screen (Task 3)

Scope: every issue and pull request created after 2026-11-29T03:31Z in IronbellyOrg IronClaude, Coder, IronOrca and IronFlow, and every Project 2 item added since the draft's board read (332 items at 2026-11-29T03:31Z).

Reads (all GET, every call names its repository):
- `gh api 'repos/IronbellyOrg/<repo>/issues?state=all&since=2026-11-29T03:00:00Z&per_page=100' --paginate` for the four repositories, kept `created_at` after 2026-11-29T03:31Z. IronClaude, read 2026-11-30T23:23:05Z: 55 items updated since 03:00Z, 28 created after 03:31Z (11 issues: #939, #942, #943, #949, #950, #954 to #958, #961; 17 pull requests: #935 to #938, #940, #941, #944 to #948, #951 to #953, #959, #960, #962). Coder, IronOrca, IronFlow, read 2026-11-30T23:23:07Z: Coder 2 items updated since (#544 created 2026-11-26T15:52:38Z, #348 created 2026-10-19T15:18:14Z), none created after 03:31Z; IronOrca 0; IronFlow 0. The plan's first pass did not list #958, #959, #960, #961 and #962; they were created later on 2026-11-30.
- Bodies: every issue body read in full from that list; for #942, #949 and #950 also all comments (2026-11-30T23:28:15Z). Pull requests: `gh api repos/IronbellyOrg/IronClaude/pulls/<n>` and `/files` (2026-11-30T23:24:33Z to 23:24:54Z), title, body and file list read for each. Pull request diffs are not read in this task (Task 4 reads #944 and #946 at the pin).
- Board items added since: `gh api repos/IronbellyOrg/<repo>/issues/<n>` and `/timeline` for IronOps #3, IronOps #5, InfraDocs #26 and Coder #544 (2026-11-30T23:27:57Z to 23:28:01Z).
- `git diff 44e877319 02076ed80ce47ac078d15bfacec47827b6722953 -- src/superclaude/cli/sweep/classify.py` (hunk headers only, 2026-11-30T23:29Z).

Pin note: the pin `02076ed80ce47ac078d15bfacec47827b6722953` is the merge of #948 (2026-11-30T19:12:40Z). #959 (merged 2026-11-30T23:07:02Z) and #962 (merged 2026-11-30T23:23:05Z) merged after the pin, so their files are not at the pin.

## Board items

`gh project item-list 2 --owner IronbellyOrg --limit 1000 --format json`, read 2026-11-30T23:23:08Z to 23:23:15Z: limit 1000, count 347, total 347 (`totalCount`), complete. Task 2 recorded the same 347 at 2026-11-30T23:06Z. Against the 332 items the draft saw, 15 more. The 15 items found as added since: the 11 new IronClaude issues above (all Status Backlog, no Iteration, no size), Coder #544 (added 2026-11-30T23:03:22Z by clayphi, timeline `added_to_project_v2`), IronOps #3 (added 2026-11-30T23:03:02Z), IronOps #5 (added 2026-11-30T23:02:51Z) and InfraDocs #26 (added 2026-11-30T23:03:12Z), all four Status Backlog, Iteration 3. 332 plus 15 is 347, so no other item is new if none was removed; the draft's item list was not saved, so whether one item was removed and another added is UNVERIFIED. All 347 items are issues; no pull request is on the board.

## Records

### IronClaude #935 (pull request, no row)
- title: feat(models): allow maintained ccsession IDs through agent definitions
- state: MERGED into `integration` 2026-11-29T17:06:15Z, merge commit `ad578b948203`
- created_at: 2026-11-29T04:34:10Z
- gaps and claims: none
- deciding sentence: "Allow maintained ccsession picker IDs through authored agent definitions while keeping skill and command frontmatter alias-only."
- role: unrelated

### IronClaude #936 (pull request, no row)
- title: fix(ccsession): report a failed profile lookup as a failure, and build every test launch environment from an allowed list (#879)
- state: MERGED into `integration` 2026-11-29T18:47:06Z, merge commit `042fb564503c`
- created_at: 2026-11-29T04:45:39Z
- gaps and claims: none
- deciding sentence: "Refs #879 (the issue was closed by pull request 934; this is the follow-up work that pull request listed, so it says Refs, not Fixes)."
- role: unrelated

### IronClaude #937 (pull request, S-240)
- title: fix(sweep): classify finished workers and read large Runs in full (issue 766)
- state: MERGED into `integration` 2026-11-29T12:44:57Z, merge commit `6bb9f12755ef`
- created_at: 2026-11-29T05:25:44Z
- gaps and claims: gap 5 (G5.c2, the row of #766 and #590, "neighbours (the sweep's reading of contracts)"). Not gap 12: it changes `src/superclaude/cli/sweep/classify.py`, but the hunks between the baseline and the pin touch only the baseline lines after 34, after 578, 582 and 960 (pin lines 35, 580 to 583, 587 to 589 and 967 to 973) and not the baseline lines 191 to 208 that G12.c2 cites (S-170); those lines move down by one.
- deciding sentence: "Implements the plan merged in PR 929 for issue 766 (the sweep reported almost every worker of a large Run as "could not determine")."
- role: neighbour

### IronClaude #938 (pull request, S-241)
- title: fix(issue-pipeline): release-worker needs a live approval row; approvers file only (#698)
- state: MERGED into `integration` 2026-11-29T14:05:22Z, merge commit `ec31480aba1b`
- created_at: 2026-11-29T13:40:35Z
- gaps and claims: gap 17 (G17.c1, the assignee clause on the plan-approval route and `approval_excluded_ids`); gap 2 (G2.c2, G2.c3, the row of #698 "who counts as an approver"); gap 8 (G8.c3, #698 is a dependant of option (d)); gap 9 (G9.c2, it changes `stage_predicates.py` and `cli.py`, which G9.c2 cites); gap 1 (G1.c2, #698 is an answer owner for #773)
- deciding sentence: "The approver rule drops the assignee clause and subtracts approval_excluded_ids, as the watcher does."
- role: cover item (G17.c1; the code at the pin is not read in this task); dependant (G2.c2, G2.c3, G8.c3, G1.c2, through #698); neighbour (G9.c2)

### IronClaude #939 (issue, no row)
- title: [FEATURE] Make superclaude sweep run print a short result and stop the sweep report repeating the same text
- state: OPEN
- created_at: 2026-11-29T14:17:07Z
- gaps and claims: none (its subject is the size of the sweep's printed output and report, not which file the sweep reads; G5.c2 is about the sweep reading `result.md`)
- deciding sentence: "Make `superclaude sweep run` print a short result and stop the sweep report repeating the same text."
- role: unrelated

### IronClaude #940 (pull request, no row)
- title: docs(spec-panel): findings on the five installed-only variants (refs #877)
- state: MERGED into `integration` 2026-11-30T02:51:18Z, merge commit `84897220d726`
- created_at: 2026-11-29T18:49:11Z
- gaps and claims: none
- deciding sentence: "Findings only: the decision records for the five installed-only spec-panel variants."
- role: unrelated

### IronClaude #941 (pull request, no row)
- title: docs(models): refresh current alias and failover reference
- state: MERGED into `integration` 2026-11-30T02:52:06Z, merge commit `d42e1b24198e`
- created_at: 2026-11-29T18:50:28Z
- gaps and claims: none
- deciding sentence: "Refresh the model environment reference against the current launcher, proxy and shipped policy, preserving PR #935 rather than presenting its policy as pending."
- role: unrelated

### IronClaude #942 (issue, no row)
- title: [BUG] Coordinators treat Claude Code's autocomplete suggestion as unsent user text and do not prompt workers
- state: OPEN
- created_at: 2026-11-29T21:33:11Z
- gaps and claims: none (the coordinator's input veto when it sends a prompt to a live worker; not a restart of a dead worker (gap 12), not a claim handoff (gap 5); its owner decision comment of 2026-11-30T20:38:15Z turns prompt suggestions off for worker sessions)
- deciding sentence: "Coordinators mistake Claude Code's grey, Tab-accepted autocomplete suggestion in a worker terminal for a half-written user prompt and consequently hold back worker prompts."
- role: unrelated

### IronClaude #943 (issue, S-242)
- title: claim-status does not check that the issue is open (gap left from issue 891)
- state: OPEN
- created_at: 2026-11-29T21:57:17Z
- gaps and claims: gap 3 (G3.c1, the advance of an issue to the next Status that #944 builds); gap 10 (G10.c1, the Implement launch that follows an advance)
- deciding sentence: "Why it matters: the coordinator's continuation and stage-move duties rely on `claim-status` as the claim-time read, so a closed issue could be advanced or sent an instruction."
- role: neighbour (an open follow-up defect of the #891 build; its text would not close G3.c1 or G10.c1)

### IronClaude #944 (pull request, S-243)
- title: feat: add Implement Status and stepwise Status movement to the issue pipeline (issue 891)
- state: MERGED into `integration` 2026-11-30T02:49:42Z, merge commit `ab94754f38be`
- created_at: 2026-11-29T22:03:29Z
- gaps and claims: gap 3 (G3.c1, G3.c2, G3.c3, G3.c4); gap 10 (G10.c1; G10.c3, because it changes `templates/launch-prompt.md`, whose lines 25 and 45 G10.c3 cites; content not read here); gap 18 (G18.c3, `full` implements: an Implement Status now launches `/sc:implement` for a watcher claim). Its files also include paths cited by gaps 1, 4, 5, 6, 7, 8, 9, 11, 12, 13 and 15 (`changed-cited-files.tsv`, commit `92337992f`); Task 4 reads them at the pin.
- deciding sentence: "A person's move to Implement from Backlog, Ready or In review re-arms a claimed issue and launches /sc:implement on its tasklist." and "New coordinator verbs: advance (closed Status moves, advance marker) and claim-status (read-only claim-time safeguard read)."
- role: cover item (the build of #891; whether each claim is `built` at the pin is Task 4's check)

### IronClaude #945 (pull request, S-244)
- title: fix(sweep): resolve a relative return-contract.yaml path against the worker's worktree (issue 766)
- state: MERGED into `integration` 2026-11-30T02:50:35Z, merge commit `fdea3f9325cc`
- created_at: 2026-11-29T22:05:13Z
- gaps and claims: gap 5 (G5.c2, the row of #766 and #590). Not gap 12, as for #937.
- deciding sentence: "A brief that names the contract by a relative path was skipped, so no Orca row got a parsed contract."
- role: neighbour

### IronClaude #946 (pull request, S-245)
- title: fix: require an approver's Status move to re-arm an Implement claim, and count a same-second claim marker (PR 944 follow-up)
- state: MERGED into `integration` 2026-11-30T12:11:50Z, merge commit `aa48fb18e9a3`
- created_at: 2026-11-30T03:28:01Z
- gaps and claims: gap 3 (G3.c2, the re-arm of a `claimed` entry); gap 10 (G10.c1); gap 17 (G17.c1, the approver allow-list now also gates a re-arm; whether it subtracts `approval_excluded_ids` is not read here); gap 15 (G15.c1, the new skip reasons `implement_mover_unauthorized` and `events_unreadable` go to the audit log); gap 18 (no existing sub-claim: the pull request names two operator doc lines left stale)
- deciding sentence: "The watcher now reads the issue's Project Status change events and re-arms only when the newest event of the configured Project is a non-automated move to Implement by a User on the approver allow-list." For gap 18: "the operator docs `docs/designs/issue-watcher.md` (line 15) and `docs/designs/issue-watcher-setup.md` (line 181) still say a person's move re-arms"
- role: cover item (G3.c2, G10.c1, with #944); neighbour (G17.c1, G15.c1, gap 18)

### IronClaude #947 (pull request, no row)
- title: feat(models): replace active GLM and Qwen tier models
- state: MERGED into `integration` 2026-11-30T17:31:18Z, merge commit `8920e4c9b2af`
- created_at: 2026-11-30T06:50:37Z
- gaps and claims: none
- deciding sentence: "Replace the two active packaged models in place: `glm-5.3` -> `glm-5.4`, and `Qwen3.8-max` -> exact lowercase `qwen4-max`."
- role: unrelated

### IronClaude #948 (pull request, S-246)
- title: fix(sweep): Markdown-bracket contract paths and a clear reason for removed worktrees (issue 766)
- state: MERGED into `integration` 2026-11-30T19:12:40Z, merge commit `02076ed80ce4` (the pin)
- created_at: 2026-11-30T12:57:25Z
- gaps and claims: gap 5 (G5.c2, the row of #766 and #590)
- deciding sentence: "Keeping contracts before a worktree is removed is a coordinator process change, not covered here."
- role: neighbour

### IronClaude #949 (issue, S-247)
- title: [BUG] Issue claims at worktree and full levels leave a second coordinator in the new worktree instead of one primary coordinator owning all active work
- state: OPEN
- created_at: 2026-11-30T19:01:07Z
- gaps and claims: gap 5 (G5.c1, for the levels worktree and full only); gap 16 (G16.c1, G16.c2, the claim worker in the Coordinator worktree)
- deciding sentence: for gap 5 "Once the claim worker in the Coordinator worktree finishes the claim, it must communicate with the primary coordinator, which then creates its own agent in the new worktree." limited by "Assumption: preserve existing behavior for pipeline none and full submit unless analysis of the implementation establishes a necessary change; the requested acceptance criteria explicitly name worktree and full."; for gap 16 "The primary coordinator owns the only active work in the worktree; both the claim worker in the Coordinator worktree and its initial agent have completed, closed, and been cleaned up."
- role: cover item (G5.c1, levels worktree and full only); neighbour (G16.c1, G16.c2: it keeps the claim worker in the Coordinator worktree and ends it after the claim; it does not change the Coder restart check)

### IronClaude #950 (issue, S-248)
- title: [FEATURE] A Stop hook for workers that blocks ending a turn without worker_done or ask, so every worker works through its coordinator
- state: OPEN
- created_at: 2026-11-30T19:38:01Z
- gaps and claims: gap 12 (G12.c1, G12.c2). Not gap 15: its subject is a worker that ends a turn without reporting, not a watcher skip, the trigger label or the stop at 100.
- deciding sentence: "Do not depend on the hook for recovery. Preserve S6 handoff and the coordinator's bounded liveness ladder and stall-proof rules."
- role: neighbour (it restarts nothing and leaves the restart rule as it is)

### IronClaude #951 (pull request, no row)
- title: fix(adversarial): validate complete thirty-criterion scoring
- state: OPEN, draft
- created_at: 2026-11-30T20:03:14Z
- gaps and claims: none
- deciding sentence: "Use one canonical set of 30 scoring criteria across both evaluation passes and explicit reconciliation."
- role: unrelated

### IronClaude #952 (pull request, S-249)
- title: fix(hooks): require fresh integration-protecting guard (issue 825)
- state: OPEN, draft
- created_at: 2026-11-30T20:03:15Z
- gaps and claims: gap 10 (G10.c2, the guard at Full that the premise-stale part rests on; the row of #825, #678, Coder#544, #818 and #832 names #825 a neighbour)
- deciding sentence: "Require first-layer guard freshness marker 3 in the guard, plugin mirror and claim preflight."
- role: neighbour (it adds no check that holds a Full claim to its stage command)

### IronClaude #953 (pull request, no row)
- title: test: isolate working-record dependencies (refs #313)
- state: OPEN, draft
- created_at: 2026-11-30T20:04:35Z
- gaps and claims: none
- deciding sentence: "This bounded test-only change replaces historical working-record inputs with test-owned fixtures, removes retention-only assertions, and adds a fail-closed Python test-read detector with exact pytest collector metadata exceptions."
- role: unrelated

### IronClaude #954 (issue, S-250)
- title: [FEATURE] Keep each worker's return contract before its worktree is removed (superclaude contract keep)
- state: OPEN
- created_at: 2026-11-30T20:14:46Z
- gaps and claims: gap 5 (G5.c2, how the sweep reads a worker's result at the end); gap 11 (G11.c2, a gate before `orca worktree rm`). Not gaps 12 and 15: its text is about finished workers whose contracts are lost, not dead workers, watcher skips, the trigger label or the stop at 100.
- deciding sentence: "Keep each worker's return contract in the Coordinator checkout when the coordinator admits its result, before its worktree is removed."
- role: neighbour

### IronClaude #955 (issue, no row)
- title: [FEATURE] Keep agent actions within the user's requested outcome
- state: OPEN
- created_at: 2026-11-30T20:44:53Z
- gaps and claims: none (it names #761 only as a possible duplicate from a lookup, "not verified as duplicates")
- deciding sentence: "Add lightweight checks that keep agent delegation, public actions and completion within the user's requested outcome."
- role: unrelated

### IronClaude #956 (issue, no row)
- title: [BUG] Automated PR descriptions bypass the repository template and omit its checklist
- state: OPEN
- created_at: 2026-11-30T21:05:29Z
- gaps and claims: none
- deciding sentence: "Automated draft PR descriptions can omit the repository's existing PR checklist when a custom body is supplied."
- role: unrelated

### IronClaude #957 (issue, S-251)
- title: [FEATURE] Plan approval by exception: approve the whole plan stage once and bind the final plan hash at the implement boundary
- state: OPEN
- created_at: 2026-11-30T21:09:09Z
- gaps and claims: gap 2 (G2.c1, G2.c3, the plan approval by hand each time; #776 stays the cover); gap 9 (G9.c1, G9.c2, it changes WC-17 and `worker-brief.txt` line 12, the evidence of G9.c1, for the Plan stage only)
- deciding sentence: "This issue does not implement the broader two-approval skill, watcher stage redesign, separate approver identity or dashboard approval channel."
- role: neighbour

### IronClaude #958 (issue, no row)
- title: [FEATURE] Investigate mandatory PR-workflow enforcement versus direct CLI fallback
- state: OPEN
- created_at: 2026-11-30T21:20:57Z
- gaps and claims: none
- deciding sentence: "Investigate whether an agent already permitted to publish can open a PR directly without the mandatory `/sc:pr-submit` workflow, and which essential checks differ."
- role: unrelated

### IronClaude #959 (pull request, S-252)
- title: test(coordinator): simulated API-error detection and recovery run (issue 901 follow-up)
- state: MERGED into `integration` 2026-11-30T23:07:02Z, merge commit `a1b03269e51e` (after the pin)
- created_at: 2026-11-30T22:04:22Z
- gaps and claims: gap 12 (G12.c1, G12.c2; the row of #901 and PR #933, "neighbour, `named, not restart cover`")
- deciding sentence: "Tests and fixtures only (`tests/skills/`). `WORKER-CONTRACT.md`, the read-only observer and the ccsession proxy are unchanged."
- role: neighbour

### IronClaude #960 (pull request, no row)
- title: docs(models): verified agent-file route and a valid four-model pilot (#915 part 2)
- state: OPEN
- created_at: 2026-11-30T23:04:16Z
- gaps and claims: none
- deciding sentence: "It settles by live test whether an Agent call can carry a ccsession id, records the supported route, re-checks what pull request #935 documented about that route, and runs a small role-eval pilot of four models with the proxy log's served-model line as proof."
- role: unrelated

### IronClaude #961 (issue, no row)
- title: Research and validate a reviewer-first PR template
- state: OPEN
- created_at: 2026-11-30T23:05:10Z
- gaps and claims: none
- deciding sentence: "Make it easy for a reviewer to find what changed, what to review, and how the change was verified without reading a long implementation narrative first."
- role: unrelated

### IronClaude #962 (pull request, no row)
- title: docs(iterations): add Iteration 3 addendum E4B for swill-ib
- state: MERGED into `integration` 2026-11-30T23:23:05Z, merge commit `29fee6151bad` (after the pin)
- created_at: 2026-11-30T23:11:30Z
- gaps and claims: none (it adds a story file for Coder #544, a gap 10 neighbour (S-149), and names no gap claim)
- deciding sentence: "Adds the Iteration 3 work files for swill-ib's six issues moved in from Iteration 4 on 30 Nov 2026: epics/E4B-swill-ib.md, six story files (867, 878, coder-544, ironops-3, ironops-5, infradocs-26) and a README row."
- role: unrelated

### Coder #544 (issue, board item added since, S-149)
- title: [FEATURE] Ship version 2 of IronClaude's launch-level hooks (protect integration) to every workspace
- state: OPEN (added to Project 2 at 2026-11-30T23:03:22Z; Status Backlog, Iteration 3)
- created_at: 2026-11-26T15:52:38Z (before the draft's read; not a new source; its row S-149 exists and Task 2 re-read it)
- gaps and claims: gap 10 (G10.c2, the row of #825, #678, Coder#544, #818 and #832, as before)
- deciding sentence: "So a governed claim in a workspace like this one would not be refused when it pushes to `integration`."
- role: neighbour (unchanged; row S-149 reused, no new row)

### IronOps #3 (issue, board item added since, no row)
- title: Split cross-repository test dependencies after InfraDocs→IronOps migration
- state: OPEN (added to Project 2 at 2026-11-30T23:03:02Z; Status Backlog, Iteration 3)
- created_at: 2026-07-31T17:54:04Z
- gaps and claims: none
- deciding sentence: "Two migrated tests fail because they assert against **retained InfraDocs evidence** while now living in IronOps."
- role: unrelated

### IronOps #5 (issue, board item added since, no row)
- title: pve5 collector suite: 10 failures from profiles missing a firmware field (STOR-016 gate)
- state: OPEN (added to Project 2 at 2026-11-30T23:02:51Z; Status Backlog, Iteration 3)
- created_at: 2026-07-31T19:49:24Z
- gaps and claims: none
- deciding sentence: "The checked-in pve5 profiles carry no firmware field:"
- role: unrelated

### InfraDocs #26 (issue, board item added since, no row)
- title: pve3: guest mm corruption on VM102 (coder) — host CPU on pre-mitigation microcode 0x123; boot disk failing (ISS-P05/ISS-P06)
- state: OPEN (added to Project 2 at 2026-11-30T23:03:12Z; Status Backlog, Iteration 3)
- created_at: 2026-07-26T13:44:14Z
- gaps and claims: none
- deciding sentence: "VM 102 (`coder`) on `pve3` hung with a guest kernel memory-management BUG."
- role: unrelated

## Counts

32 records: 28 new IronClaude sources (11 issues, 17 pull requests) and 4 board items added since that are not new IronClaude sources (Coder #544, IronOps #3, IronOps #5, InfraDocs #26). Related: 14 (cover item or dependant in part: #938, #944, #946, #949; neighbour only: #937, #943, #945, #948, #950, #952, #954, #957, #959, Coder #544). Unrelated: 18. New register rows: S-240 to S-252 (13), one per related new source; Coder #544 keeps S-149.
