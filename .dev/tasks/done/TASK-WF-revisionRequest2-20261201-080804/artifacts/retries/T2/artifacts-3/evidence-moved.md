# Part 1: hunks, blame and new text at pin 2

read time: 2026-12-01T08:34:22Z (`date -u` at the start of the generating run)
pin 1: 02076ed80ce47ac078d15bfacec47827b6722953
pin 2: 6cc2e8291258e25d6fce531a72137ee8a7b0002e (the pin 2 written at the top of `moved-cited-paths.md`; the plan text names a84c7af6f6fe8a329fb7b73c002e93ccd903abe4 "at the time of writing", an ancestor of it)
method: hunks from `git diff -U0 <pin 1> <pin 2> -- <path>`; blame from `git blame --line-porcelain <pin 2> -- <path>` (whole file, then the changed ranges picked out); pull request of a commit from the first-parent merges of `git log --first-parent <pin 1>..<pin 2>` (`git rev-list <merge>^1..<merge>`), the same computation `moved-cited-paths.md` used; every quoted line is `<path>:<line> at pin 2` read from the blame run of `git blame <pin 2>`, which carries the pin 2 text.
first-parent merges of pin 1..pin 2 that are not `Merge pull request`: 0

## Pull requests of the rows

pull request | title | merge SHA (40) | merged at (UTC) | state
---|---|---|---|---
#965 | feat(contract): S13 hook cap reached row and sweep sentence (issue 950, W9) | 358341a7af219a9b892eaa2d6e4e9b29c85ef892 | 2026-12-01T04:01:14Z | closed
#966 | feat(issue-protocol): turn prompt suggestions off in worker worktrees (issue 942) | 2eba2d81fabbfcc8e437470500e4b21cbb446237 | 2026-12-01T04:01:56Z | closed
#967 | feat(issue): check existing issues before /sc:issue --create posts (#963) | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | closed
#968 | feat(issue-pipeline): one handoff record per worktree and full claim, coordinator-owned worker start (issue 949) | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | closed
#977 | docs(troubleshoot): diagnose missing Orca Run rule and add remediation plan (issue 755) | ded6fe01fd5de5428050bfabcfb63471c6a0cf88 | 2026-12-01T06:47:31Z | closed
#981 | feat(hooks): log-only worker-stop guard skeleton (issue 950, W1) | 1df36c3c1418f19bb0dc55432ce406b7b54aacc6 | 2026-12-01T07:18:32Z | closed
#988 | fix(contract): require the exact closeout Task title in the Run rule (issue 755) | a84c7af6f6fe8a329fb7b73c002e93ccd903abe4 | 2026-12-01T07:18:47Z | closed
#990 | feat(issue): carry an issue's acceptance criteria into the plan so reflect can review against them (issue 899) | 6cc2e8291258e25d6fce531a72137ee8a7b0002e | 2026-12-01T08:17:03Z | closed

source: one `gh api repos/IronbellyOrg/IronClaude/pulls/<n>` GET per pull request, read 2026-12-01T08:34:22Z; pull requests named in the blame maps but not in any row: none

### docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md

pull requests of the commits that changed this path (from `moved-cited-paths.md`): #968 (merge 54c4440c3): c19649a42
hunks: 10

(a) hunks

- h1: `@@ -263 +263,3 @@` new text (first non-blank line): "                     ─▶ superclaude issue-pipeline handoff-create ─▶ handoff record, then the claim ends (levels worktree and full; NO agent start by the claim)" (+2 more new lines, 263-265); replaces old lines 263-263 (first: "                     ─▶ orca_worktree.py launch   ─▶ pending launch record ─▶ `orca agent launch --agent claude ... --pr [cut at 120 of 168 chars]")
- h2: `@@ -1083 +1085 @@` new text (first non-blank line): "uv run --no-project python <skill>/scripts/orca_worktree.py launch --number <N> --source <D> --level worktree|full [--submit]            # retired manual path: the claim no longer runs it, the coordin [cut at 200 of 287 chars]"; replaces old lines 1083-1083 (first: "uv run --no-project python <skill>/scripts/orca_worktree.py launch --number <N> --source <D> --level worktree|full [--su [cut at 120 of 185 chars]")
- h3: `@@ -1111 +1113 @@` new text (first non-blank line): "| Launch-level guard | Binds the coordinator-started agent when the pending record is consumed. |"; replaces old lines 1111-1111 (first: "| Launch-level guard | Binds the launched agent when the pending record is consumed. |")
- h4: `@@ -1134 +1136 @@` new text (first non-blank line): "| Stale second screen marker | CHECKOUT [CODE-CONTRADICTED] | `SHIM_MARKERS[1]` (`:774`) is the old question wording; the current text is `Session name (Enter = auto-named, Ctrl+C = cancel; ...)` (`cc [cut at 200 of 334 chars]"; replaces old lines 1134-1134 (first: "| Stale second screen marker | CHECKOUT [CODE-CONTRADICTED] | `SHIM_MARKERS[1]` (`:774`) is the old question wording; th [cut at 120 of 317 chars]")
- h5: `@@ -1441 +1443 @@` new text (first non-blank line): "| Governed session to Orca CLI | Constraint on outbound calls | Guard classifier: a word whose basename is exactly `orca` is allowed only for `status`, `help`, `--version`, `worktree current\|list\|sh [cut at 200 of 746 chars]"; replaces old lines 1441-1441 (first: "| Governed session to Orca CLI | Constraint on outbound calls | Guard classifier: a word whose basename is exactly `orca [cut at 120 of 726 chars]")
- h6: `@@ -1477 +1479 @@` new text (first non-blank line): "| Orca "Claude command" setting (`ccsession-orca`) | Puts coordinator-started agents behind ccsession and its tab title | Not set: warning `W-LAUNCH-NOT-CCSESSION`; the agent keeps running. The settin [cut at 200 of 373 chars]"; replaces old lines 1477-1477 (first: "| Orca "Claude command" setting (`ccsession-orca`) | Puts launched agents behind ccsession and its tab title | Not set:  [cut at 120 of 362 chars]")
- h7: `@@ -1806 +1808 @@` new text (first non-blank line): "| Marker, pending record and single-use nonce binding | `orca_worktree.py launch` -> `launch-level-guard.sh` | The coordinator's `pending` step writes `pending/<nonce>` and the agent it starts with `w [cut at 200 of 572 chars]"; replaces old lines 1806-1806 (first: "| Marker, pending record and single-use nonce binding | `orca_worktree.py launch` -> `launch-level-guard.sh` | The claim [cut at 120 of 423 chars]")
- h8: `@@ -1808 +1810 @@` new text (first non-blank line): "| Advisory check after launch | shim check in `orca_worktree.py` | `W-LAUNCH-NOT-CCSESSION` (a code of the retired manual `launch` path) never stops, closes or blocks the started agent; status stays ` [cut at 200 of 262 chars]"; replaces old lines 1808-1808 (first: "| Advisory check after launch | shim check in `orca_worktree.py` | `W-LAUNCH-NOT-CCSESSION` never stops, closes or block [cut at 120 of 218 chars]")
- h9: `@@ -1948 +1950 @@` new text (first non-blank line): "| **L26** The ship gate is a usage rule, not a mechanism [NORMATIVE; CODE-VERIFIED] | The coordinator starts governed agents for a claim without checking that OB-H1 item 1, OB-H2 and OB-H3 passed. Sen [cut at 200 of 355 chars]"; replaces old lines 1948-1948 (first: "| **L26** The ship gate is a usage rule, not a mechanism [NORMATIVE; CODE-VERIFIED] | The claim launches governed agents [cut at 120 of 339 chars]")
- h10: `@@ -2225 +2227 @@` new text (first non-blank line): "| Shim check | The advisory check of the retired manual `launch` path (screen text or tab title, five tries) that the launched agent is behind ccsession; failure is `W-LAUNCH-NOT-CCSESSION`, never blo [cut at 200 of 208 chars]"; replaces old lines 2225-2225 (first: "| Shim check | The claim script's advisory check (screen text or tab title, five tries) that the launched agent is behin [cut at 120 of 187 chars]")

(b) blame map at pin 2 of the changed ranges

hunk | new line range at pin 2 | commit | pull request | merge SHA | merge date (UTC) | note
---|---|---|---|---|---|---
h1 | 263-265 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h2 | 1085-1085 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h3 | 1113-1113 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h4 | 1136-1136 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h5 | 1443-1443 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h6 | 1479-1479 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h7 | 1808-1808 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h8 | 1810-1810 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h9 | 1950-1950 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h10 | 2227-2227 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 

(c) new text at pin 2

h1 `@@ -263 +263,3 @@`:
~~~~~
docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:263 at pin 2:                      ─▶ superclaude issue-pipeline handoff-create ─▶ handoff record, then the claim ends (levels worktree and full; NO agent start by the claim)
docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:264 at pin 2:    coordinator       ─▶ handoff-show, adopt-create, orca_worktree.py pending + enforce ─▶ `orca orchestration worker-start --worktree path:<worktree>` (the one work agent, with a Task and a Dispatch id)
docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:265 at pin 2:    retired manual path (no longer run by the claim): orca_worktree.py launch ─▶ pending launch record ─▶ `orca agent launch --agent claude ... --prompt "[sc-launch:v1:<nonce>] ..."`  [:1351-1355]
~~~~~

h2 `@@ -1083 +1085 @@`:
~~~~~
docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1085 at pin 2: uv run --no-project python <skill>/scripts/orca_worktree.py launch --number <N> --source <D> --level worktree|full [--submit]            # retired manual path: the claim no longer runs it, the coordinator starts the agent with worker-start; --submit needs --level full (main, :1467-1468)
~~~~~

h3 `@@ -1111 +1113 @@`:
~~~~~
docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1113 at pin 2: | Launch-level guard | Binds the coordinator-started agent when the pending record is consumed. |
~~~~~

h4 `@@ -1134 +1136 @@`:
~~~~~
docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1136 at pin 2: | Stale second screen marker | CHECKOUT [CODE-CONTRADICTED] | `SHIM_MARKERS[1]` (`:774`) is the old question wording; the current text is `Session name (Enter = auto-named, Ctrl+C = cancel; ...)` (`ccsession-orca:200`). No effect on coordinator-started claim agents today (a prompt-carrying start is never asked). Open question C17. |
~~~~~

h5 `@@ -1441 +1443 @@`:
~~~~~
docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1443 at pin 2: | Governed session to Orca CLI | Constraint on outbound calls | Guard classifier: a word whose basename is exactly `orca` is allowed only for `status`, `help`, `--version`, `worktree current\|list\|show`, `terminal list\|show\|read`, `orchestration check\|inbox\|run-current\|task-list\|worker-show`; every other `orca` form is ESCAPE and denied at every level, unless the segment ends in `--help` or [cut at 400 of 746 chars]
~~~~~

h6 `@@ -1477 +1479 @@`:
~~~~~
docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1479 at pin 2: | Orca "Claude command" setting (`ccsession-orca`) | Puts coordinator-started agents behind ccsession and its tab title | Not set: warning `W-LAUNCH-NOT-CCSESSION`; the agent keeps running. The setting is not visible to IronClaude code (`REMEDY` text `orca_worktree.py:786-789`, re-read) | The remedy is a person action ("close it"); no code acts. Host value [UNVERIFIED] |
~~~~~

h7 `@@ -1806 +1808 @@`:
~~~~~
docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1808 at pin 2: | Marker, pending record and single-use nonce binding | `orca_worktree.py launch` -> `launch-level-guard.sh` | The coordinator's `pending` step writes `pending/<nonce>` and the agent it starts with `worker-start` carries `[sc-launch:v1:<nonce>]` in its brief (the retired manual `launch` path wrote the same record and launched with the marker); the guard consumes the nonce once (`mv`) and publishes [cut at 400 of 572 chars]
~~~~~

h8 `@@ -1808 +1810 @@`:
~~~~~
docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1810 at pin 2: | Advisory check after launch | shim check in `orca_worktree.py` | `W-LAUNCH-NOT-CCSESSION` (a code of the retired manual `launch` path) never stops, closes or blocks the started agent; status stays `launched`. [CODE-VERIFIED] (research/04 F1; gap-P3-G05 F4.3) |
~~~~~

h9 `@@ -1948 +1950 @@`:
~~~~~
docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1950 at pin 2: | **L26** The ship gate is a usage rule, not a mechanism [NORMATIVE; CODE-VERIFIED] | The coordinator starts governed agents for a claim without checking that OB-H1 item 1, OB-H2 and OB-H3 passed. Sentence: "The ship gate is documented as a usage rule; the claim script does not check it." (`sc-issue-protocol/refs/claim.md:131`) | none | owner decision |
~~~~~

h10 `@@ -2225 +2227 @@`:
~~~~~
docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:2227 at pin 2: | Shim check | The advisory check of the retired manual `launch` path (screen text or tab title, five tries) that the launched agent is behind ccsession; failure is `W-LAUNCH-NOT-CCSESSION`, never blocking. |
~~~~~

### docs/designs/issue-watcher-setup.md

pull requests of the commits that changed this path (from `moved-cited-paths.md`): #968 (merge 54c4440c3): c19649a42
hunks: 1

(a) hunks

- h1: `@@ -714,0 +715,2 @@` new text (first non-blank line): "> **Amended 2026-12-01 (issue 949):** where this record says the claim launches or starts the agent for `worktree` or `full`, the claim now writes a handoff record and the project's primary coordinato [cut at 200 of 355 chars]" (+1 more new lines, 715-716); pure addition

(b) blame map at pin 2 of the changed ranges

hunk | new line range at pin 2 | commit | pull request | merge SHA | merge date (UTC) | note
---|---|---|---|---|---|---
h1 | 715-716 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 

(c) new text at pin 2

h1 `@@ -714,0 +715,2 @@`:
~~~~~
docs/designs/issue-watcher-setup.md:715 at pin 2: 
docs/designs/issue-watcher-setup.md:716 at pin 2: > **Amended 2026-12-01 (issue 949):** where this record says the claim launches or starts the agent for `worktree` or `full`, the claim now writes a handoff record and the project's primary coordinator starts the one work agent with `worker-start`; see the amendment in `docs/designs/sc-issue-claim-pipeline-flag.md` section 19. Level `none` is unchanged.
~~~~~

### docs/designs/issue-watcher-status-pipelines.md

pull requests of the commits that changed this path (from `moved-cited-paths.md`): #968 (merge 54c4440c3): c19649a42
hunks: 1

(a) hunks

- h1: `@@ -215,0 +216,2 @@` new text (first non-blank line): "> **Amended 2026-12-01 (issue 949):** where this record says the claim launches or starts the agent for `worktree` or `full`, the claim now writes a handoff record and the project's primary coordinato [cut at 200 of 355 chars]" (+1 more new lines, 216-217); pure addition

(b) blame map at pin 2 of the changed ranges

hunk | new line range at pin 2 | commit | pull request | merge SHA | merge date (UTC) | note
---|---|---|---|---|---|---
h1 | 216-217 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 

(c) new text at pin 2

h1 `@@ -215,0 +216,2 @@`:
~~~~~
docs/designs/issue-watcher-status-pipelines.md:216 at pin 2: 
docs/designs/issue-watcher-status-pipelines.md:217 at pin 2: > **Amended 2026-12-01 (issue 949):** where this record says the claim launches or starts the agent for `worktree` or `full`, the claim now writes a handoff record and the project's primary coordinator starts the one work agent with `worker-start`; see the amendment in `docs/designs/sc-issue-claim-pipeline-flag.md` section 19. Level `none` is unchanged.
~~~~~

### docs/designs/issue-watcher-zero-setup-coder-handoff.md

pull requests of the commits that changed this path (from `moved-cited-paths.md`): #968 (merge 54c4440c3): c19649a42
hunks: 1

(a) hunks

- h1: `@@ -65,0 +66,2 @@` new text (first non-blank line): "> **Amended 2026-12-01 (issue 949):** where this record says the claim launches or starts the agent for `worktree` or `full`, the claim now writes a handoff record and the project's primary coordinato [cut at 200 of 355 chars]" (+1 more new lines, 66-67); pure addition

(b) blame map at pin 2 of the changed ranges

hunk | new line range at pin 2 | commit | pull request | merge SHA | merge date (UTC) | note
---|---|---|---|---|---|---
h1 | 66-67 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 

(c) new text at pin 2

h1 `@@ -65,0 +66,2 @@`:
~~~~~
docs/designs/issue-watcher-zero-setup-coder-handoff.md:66 at pin 2: 
docs/designs/issue-watcher-zero-setup-coder-handoff.md:67 at pin 2: > **Amended 2026-12-01 (issue 949):** where this record says the claim launches or starts the agent for `worktree` or `full`, the claim now writes a handoff record and the project's primary coordinator starts the one work agent with `worker-start`; see the amendment in `docs/designs/sc-issue-claim-pipeline-flag.md` section 19. Level `none` is unchanged.
~~~~~

### docs/designs/sc-issue-claim-pipeline-flag.md

pull requests of the commits that changed this path (from `moved-cited-paths.md`): #968 (merge 54c4440c3): c19649a42
hunks: 1

(a) hunks

- h1: `@@ -470,0 +471,16 @@` new text (first non-blank line): "## 19. Amendment: coordinator-owned handoff (issue 949, 2026-12-01)" (+15 more new lines, 471-486); pure addition

(b) blame map at pin 2 of the changed ranges

hunk | new line range at pin 2 | commit | pull request | merge SHA | merge date (UTC) | note
---|---|---|---|---|---|---
h1 | 471-486 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 

(c) new text at pin 2

h1 `@@ -470,0 +471,16 @@`:
~~~~~
docs/designs/sc-issue-claim-pipeline-flag.md:471 at pin 2: 
docs/designs/sc-issue-claim-pipeline-flag.md:472 at pin 2: ## 19. Amendment: coordinator-owned handoff (issue 949, 2026-12-01)
docs/designs/sc-issue-claim-pipeline-flag.md:473 at pin 2: 
... [10 more lines, 474-483, not quoted; hunk has 16 new lines]
docs/designs/sc-issue-claim-pipeline-flag.md:484 at pin 2: 2. Where a claim session obtains its own terminal handle (until known, the claim closure is recorded as `blocked` with reason `claim-handle-unknown`).
docs/designs/sc-issue-claim-pipeline-flag.md:485 at pin 2: 3. Whether a claim can read the watcher's `dispatch.json`.
docs/designs/sc-issue-claim-pipeline-flag.md:486 at pin 2: 4. Which worktree holds the claim session that step H4 counts (the design puts the claim in the Coordinator worktree, while step H4 counts agents in the issue worktree).
~~~~~

### docs/designs/sc-issue-command.md

pull requests of the commits that changed this path (from `moved-cited-paths.md`): #967 (merge 758198437): 6131cce2d, 086ec30f6, ee38ebaf6, 188ec2231, 1cd9b27ea; #968 (merge 54c4440c3): c19649a42, 152858c72
hunks: 5

(a) hunks

- h1: `@@ -201 +201 @@` new text (first non-blank line): "**Wave 1: lookup (issue-worker-t3, B13).** The worker lists the repo's labels (`gh label list --repo <R> --limit 200 --json name`), reads the repo's issue types (`gh api repos/<R>/issue-types`) and th [cut at 200 of 2027 chars]"; replaces old lines 201-201 (first: "**Wave 1: lookup (issue-worker-t3, B13).** The worker lists the repo's labels (`gh label list --repo <R> --limit 200 --j [cut at 120 of 673 chars]")
- h2: `@@ -393,0 +394,3 @@` new text (first non-blank line): "| `src/superclaude/agents/issue-judge-t3.md`, `issue-judge-t2.md`, `issue-judge-t1.md` | Added for issue 963 (D29): `tools: Read, Grep, Glob` (no `Bash`, no `Write`); the create Wave 1b related-issue  [cut at 200 of 419 chars]" (+2 more new lines, 394-396); pure addition
- h3: `@@ -457 +460 @@` new text (first non-blank line): "| D11 | Superseded by D28 (issue 963). It said possible duplicates found on create were only listed in the body's related-issues section, without stopping the run | Not specified; B1 favoured posting  [cut at 200 of 210 chars]"; replaces old lines 457-457 (first: "| D11 | Possible duplicates found on create are listed in the body's related-issues section; they do not stop the run |  [cut at 120 of 164 chars]")
- h4: `@@ -473,0 +477,2 @@` new text (first non-blank line): "| D28 | Create checks the repo's existing issues before it posts (replaces D11). A script (`fetch_candidates.py`) runs several searches (quick 3, standard 5, deep 8) and reads the bodies of the hits u [cut at 200 of 1049 chars]" (+1 more new lines, 477-478); pure addition
- h5: `@@ -509,0 +515,2 @@` new text (first non-blank line): "> **Amended 2026-12-01 (issue 949):** where this record says the claim launches or starts the agent for `worktree` or `full`, the claim now writes a handoff record and the project's primary coordinato [cut at 200 of 355 chars]" (+1 more new lines, 515-516); pure addition

(b) blame map at pin 2 of the changed ranges

hunk | new line range at pin 2 | commit | pull request | merge SHA | merge date (UTC) | note
---|---|---|---|---|---|---
h1 | 201-201 | ee38ebaf | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h2 | 394-394 | 188ec223 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h2 | 395-395 | 1cd9b27e | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h2 | 396-396 | ee38ebaf | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h3 | 460-460 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h4 | 477-477 | ee38ebaf | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h4 | 478-478 | 188ec223 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h5 | 515-516 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 

(c) new text at pin 2

h1 `@@ -201 +201 @@`:
~~~~~
docs/designs/sc-issue-command.md:201 at pin 2: **Wave 1: lookup (issue-worker-t3, B13).** The worker lists the repo's labels (`gh label list --repo <R> --limit 200 --json name`), reads the repo's issue types (`gh api repos/<R>/issue-types`) and the Complexity field of the organization (`gh api orgs/<owner of R>/issue-fields`, the one allowed `orgs/` read; a failed lookup is recorded and never stops the run), then finds related issues with two  [cut at 400 of 2027 chars]
~~~~~

h2 `@@ -393,0 +394,3 @@`:
~~~~~
docs/designs/sc-issue-command.md:394 at pin 2: | `src/superclaude/agents/issue-judge-t3.md`, `issue-judge-t2.md`, `issue-judge-t1.md` | Added for issue 963 (D29): `tools: Read, Grep, Glob` (no `Bash`, no `Write`); the create Wave 1b related-issue judgement at quick, standard and deep depth; `model: claude-gw-tier2b` (with `effort: low`), `claude-gw-tier2` and `claude-gw-tier1b`; return the text of `related-issues.md`, which the orchestrator sa [cut at 400 of 419 chars]
docs/designs/sc-issue-command.md:395 at pin 2: | `src/superclaude/skills/sc-issue-protocol/scripts/validate_related_issues.py`, `comment_scan.py`, `find_related_comment.py` | Added for issue 963 (D29): the shape and secret check of a judge's reply, the secret scan of the related comment before it is posted, and the lookup of our earlier related comment on the chosen issue (prints only its id, so no comment text reaches the orchestrator); none  [cut at 400 of 437 chars]
docs/designs/sc-issue-command.md:396 at pin 2: | `src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py` | Added for issue 963 (D29): the read-only searches and body GETs of the create related-issue check; writes `candidates.json`, prints counts only |
~~~~~

h3 `@@ -457 +460 @@`:
~~~~~
docs/designs/sc-issue-command.md:460 at pin 2: | D11 | Superseded by D28 (issue 963). It said possible duplicates found on create were only listed in the body's related-issues section, without stopping the run | Not specified; B1 favoured posting directly |
~~~~~

h4 `@@ -473,0 +477,2 @@`:
~~~~~
docs/designs/sc-issue-command.md:477 at pin 2: | D28 | Create checks the repo's existing issues before it posts (replaces D11). A script (`fetch_candidates.py`) runs several searches (quick 3, standard 5, deep 8) and reads the bodies of the hits up to a cap (15, 30, 45), and a second script screens them by shared distinctive terms; the judging agent of the depth (D29) rules each shortlisted candidate (up to 5, 10, 15) as Duplicate, Overlap, Re [cut at 400 of 1049 chars]
docs/designs/sc-issue-command.md:478 at pin 2: | D29 | In create mode no model that holds the `Bash` tool reads raw issue titles or bodies. A stdlib script (`fetch_candidates.py`) does the searches and body GETs and prints counts only; the lookup worker only runs it and `candidate_overlap.py`; the Wave 1b judging runs on three Bash-free agents (`issue-judge-t3`, `-t2`, `-t1`, tools `Read, Grep, Glob`) with the same models as the workers of tho [cut at 400 of 1178 chars]
~~~~~

h5 `@@ -509,0 +515,2 @@`:
~~~~~
docs/designs/sc-issue-command.md:515 at pin 2: 
docs/designs/sc-issue-command.md:516 at pin 2: > **Amended 2026-12-01 (issue 949):** where this record says the claim launches or starts the agent for `worktree` or `full`, the claim now writes a handoff record and the project's primary coordinator starts the one work agent with `worker-start`; see the amendment in `docs/designs/sc-issue-claim-pipeline-flag.md` section 19. Level `none` is unchanged.
~~~~~

### docs/designs/sc-issue-launch-level-hook.md

pull requests of the commits that changed this path (from `moved-cited-paths.md`): #968 (merge 54c4440c3): c19649a42
hunks: 1

(a) hunks

- h1: `@@ -653,0 +654,2 @@` new text (first non-blank line): "> **Amended 2026-12-01 (issue 949):** where this record says the claim launches or starts the agent for `worktree` or `full`, the claim now writes a handoff record and the project's primary coordinato [cut at 200 of 355 chars]" (+1 more new lines, 654-655); pure addition

(b) blame map at pin 2 of the changed ranges

hunk | new line range at pin 2 | commit | pull request | merge SHA | merge date (UTC) | note
---|---|---|---|---|---|---
h1 | 654-655 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 

(c) new text at pin 2

h1 `@@ -653,0 +654,2 @@`:
~~~~~
docs/designs/sc-issue-launch-level-hook.md:654 at pin 2: 
docs/designs/sc-issue-launch-level-hook.md:655 at pin 2: > **Amended 2026-12-01 (issue 949):** where this record says the claim launches or starts the agent for `worktree` or `full`, the claim now writes a handoff record and the project's primary coordinator starts the one work agent with `worker-start`; see the amendment in `docs/designs/sc-issue-claim-pipeline-flag.md` section 19. Level `none` is unchanged.
~~~~~

### src/superclaude/cli/issue_pipeline/brief.py

pull requests of the commits that changed this path (from `moved-cited-paths.md`): #968 (merge 54c4440c3): c19649a42
hunks: 7

(a) hunks

- h1: `@@ -4,2 +4,4 @@` new text (first non-blank line): "layout of ``src/superclaude/core/WORKER-CONTRACT.md`` section 5. At launch level ``none`` it" (+3 more new lines, 4-7); replaces old lines 4-5 (first: "layout of ``src/superclaude/core/WORKER-CONTRACT.md`` section 5. It is used only at launch")
- h2: `@@ -20,0 +23,2 @@` new text (first non-blank line): "LEVELS = ("none", "worktree", "full", "full-submit")" (+1 more new lines, 23-24); pure addition
- h3: `@@ -51,0 +56,16 @@` new text (first non-blank line): "def _governed(issue: object, stage: object, route: object, nonce: object) -> str:" (+15 more new lines, 56-71); pure addition
- h4: `@@ -53 +73,5 @@` new text (first non-blank line): "    issue: object," (+4 more new lines, 73-77); replaces old lines 53-53 (first: "    issue: object, stage: object, route: object = None, nonce: object = None")
- h5: `@@ -56,0 +81,3 @@` new text (first non-blank line): "    ``level`` is the launch level (``none`` by default). A governed level (worktree, full," (+2 more new lines, 81-83); pure addition
- h6: `@@ -61,0 +89,2 @@` new text (first non-blank line): "    if level not in LEVELS:" (+1 more new lines, 89-90); pure addition
- h7: `@@ -63,0 +93,2 @@` new text (first non-blank line): "    if level != "none":" (+1 more new lines, 93-94); pure addition

(b) blame map at pin 2 of the changed ranges

hunk | new line range at pin 2 | commit | pull request | merge SHA | merge date (UTC) | note
---|---|---|---|---|---|---
h1 | 4-7 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h2 | 23-24 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h3 | 56-71 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h4 | 73-77 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h5 | 81-83 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h6 | 89-90 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h7 | 93-94 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 

(c) new text at pin 2

h1 `@@ -4,2 +4,4 @@`:
~~~~~
src/superclaude/cli/issue_pipeline/brief.py:4 at pin 2: layout of ``src/superclaude/core/WORKER-CONTRACT.md`` section 5. At launch level ``none`` it
src/superclaude/cli/issue_pipeline/brief.py:5 at pin 2: holds the Command: rows below. At a governed level (worktree, full, full-submit) it holds the
src/superclaude/cli/issue_pipeline/brief.py:6 at pin 2: head, the launch marker and the ``launch`` row, which points the worker at the rendered
src/superclaude/cli/issue_pipeline/brief.py:7 at pin 2: ``launch-prompt.md`` and has no Command: line. The inputs are the issue number (a validated integer), the stage word of the
~~~~~

h2 `@@ -20,0 +23,2 @@`:
~~~~~
src/superclaude/cli/issue_pipeline/brief.py:23 at pin 2: LEVELS = ("none", "worktree", "full", "full-submit")
src/superclaude/cli/issue_pipeline/brief.py:24 at pin 2: GOVERNED_STAGES = (*STAGES, "implement")
~~~~~

h3 `@@ -51,0 +56,16 @@`:
~~~~~
src/superclaude/cli/issue_pipeline/brief.py:56 at pin 2: def _governed(issue: object, stage: object, route: object, nonce: object) -> str:
src/superclaude/cli/issue_pipeline/brief.py:57 at pin 2:     """The brief of a governed level: head, marker and the two launch lines (no Command: line)."""
src/superclaude/cli/issue_pipeline/brief.py:58 at pin 2:     if stage not in GOVERNED_STAGES:
... [10 more lines, 59-68, not quoted; hunk has 16 new lines]
src/superclaude/cli/issue_pipeline/brief.py:69 at pin 2:     return text.replace("{NONCE}", nonce) + "\n"
src/superclaude/cli/issue_pipeline/brief.py:70 at pin 2: 
src/superclaude/cli/issue_pipeline/brief.py:71 at pin 2: 
~~~~~

h4 `@@ -53 +73,5 @@`:
~~~~~
src/superclaude/cli/issue_pipeline/brief.py:73 at pin 2:     issue: object,
src/superclaude/cli/issue_pipeline/brief.py:74 at pin 2:     stage: object,
src/superclaude/cli/issue_pipeline/brief.py:75 at pin 2:     route: object = None,
src/superclaude/cli/issue_pipeline/brief.py:76 at pin 2:     nonce: object = None,
src/superclaude/cli/issue_pipeline/brief.py:77 at pin 2:     level: object = "none",
~~~~~

h5 `@@ -56,0 +81,3 @@`:
~~~~~
src/superclaude/cli/issue_pipeline/brief.py:81 at pin 2:     ``level`` is the launch level (``none`` by default). A governed level (worktree, full,
src/superclaude/cli/issue_pipeline/brief.py:82 at pin 2:     full-submit) needs a stage of ``GOVERNED_STAGES``, no route and a nonce.
src/superclaude/cli/issue_pipeline/brief.py:83 at pin 2: 
~~~~~

h6 `@@ -61,0 +89,2 @@`:
~~~~~
src/superclaude/cli/issue_pipeline/brief.py:89 at pin 2:     if level not in LEVELS:
src/superclaude/cli/issue_pipeline/brief.py:90 at pin 2:         raise BriefRefused("bad-level")
~~~~~

h7 `@@ -63,0 +93,2 @@`:
~~~~~
src/superclaude/cli/issue_pipeline/brief.py:93 at pin 2:     if level != "none":
src/superclaude/cli/issue_pipeline/brief.py:94 at pin 2:         return _governed(issue, stage, route, nonce)
~~~~~

### src/superclaude/cli/issue_pipeline/cli.py

pull requests of the commits that changed this path (from `moved-cited-paths.md`): #968 (merge 54c4440c3): c19649a42
hunks: 4

(a) hunks

- h1: `@@ -8,0 +9 @@` new text (first non-blank line): "import hashlib"; pure addition
- h2: `@@ -9,0 +11 @@` new text (first non-blank line): "import os"; pure addition
- h3: `@@ -24,0 +27 @@` new text (first non-blank line): "    handoff,"; pure addition
- h4: `@@ -135,0 +139,174 @@` new text (first non-blank line): "# --- handoff: the claim's durable record for the coordinator ----------------------" (+173 more new lines, 139-312); pure addition

(b) blame map at pin 2 of the changed ranges

hunk | new line range at pin 2 | commit | pull request | merge SHA | merge date (UTC) | note
---|---|---|---|---|---|---
h1 | 9-9 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h2 | 11-11 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h3 | 27-27 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h4 | 139-312 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 

(c) new text at pin 2

h1 `@@ -8,0 +9 @@`:
~~~~~
src/superclaude/cli/issue_pipeline/cli.py:9 at pin 2: import hashlib
~~~~~

h2 `@@ -9,0 +11 @@`:
~~~~~
src/superclaude/cli/issue_pipeline/cli.py:11 at pin 2: import os
~~~~~

h3 `@@ -24,0 +27 @@`:
~~~~~
src/superclaude/cli/issue_pipeline/cli.py:27 at pin 2:     handoff,
~~~~~

h4 `@@ -135,0 +139,174 @@`:
~~~~~
src/superclaude/cli/issue_pipeline/cli.py:139 at pin 2: # --- handoff: the claim's durable record for the coordinator ----------------------
src/superclaude/cli/issue_pipeline/cli.py:140 at pin 2: 
src/superclaude/cli/issue_pipeline/cli.py:141 at pin 2: _HANDOFF_DIR = click.argument("issue_dir", type=click.Path())
... [168 more lines, 142-309, not quoted; hunk has 174 new lines]
src/superclaude/cli/issue_pipeline/cli.py:310 at pin 2:     _run_record(action)
src/superclaude/cli/issue_pipeline/cli.py:311 at pin 2: 
src/superclaude/cli/issue_pipeline/cli.py:312 at pin 2: 
~~~~~

### src/superclaude/cli/issue_pipeline/templates/worker-brief.txt

pull requests of the commits that changed this path (from `moved-cited-paths.md`): #968 (merge 54c4440c3): c19649a42
hunks: 2

(a) hunks

- h1: `@@ -1,7 +1,9 @@` new text (first non-blank line): "# Worker brief template for a coordinator's worker (issue pipeline, plan Tasks 7 and 11)." (+8 more new lines, 1-9); replaces old lines 1-7 (first: "# Worker brief template for a coordinator's worker at level none (issue pipeline, plan Tasks 7 and 11).")
- h2: `@@ -30,0 +33,3 @@` new text (first non-blank line): "[launch]" (+2 more new lines, 33-35); pure addition

(b) blame map at pin 2 of the changed ranges

hunk | new line range at pin 2 | commit | pull request | merge SHA | merge date (UTC) | note
---|---|---|---|---|---|---
h1 | 1-9 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h2 | 33-35 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 

(c) new text at pin 2

h1 `@@ -1,7 +1,9 @@`:
~~~~~
src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:1 at pin 2: # Worker brief template for a coordinator's worker (issue pipeline, plan Tasks 7 and 11).
src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:2 at pin 2: # One row per allowed Status (research, spec, plan, debug) at level none; the spec row has two routes,
src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:3 at pin 2: # chosen from the `spec-route:` line of issue-summary.md. Slots: {N} (a validated issue number) and
src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:4 at pin 2: # {STAGE} (one of the four closed stage words) only. The five fixed lines below are copied from
src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:5 at pin 2: # section 5 of src/superclaude/core/WORKER-CONTRACT.md; a test keeps the two copies equal. The
src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:6 at pin 2: # Worktree line differs on purpose: the coordinator fills the path of the worktree the claim script
src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:7 at pin 2: # made. The four level none rows run no /sc:implement, /task, a commit or a push, and the debug row
src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:8 at pin 2: # has no --fix. The launch row (governed levels) runs the chain of the rendered launch prompt, which
src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:9 at pin 2: # can include /sc:implement and, at level full-submit, a commit and a push.
~~~~~

h2 `@@ -30,0 +33,3 @@`:
~~~~~
src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:33 at pin 2: [launch]
src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:34 at pin 2: Launch prompt: read .dev/issues/{N}/launch-prompt.md in this worktree and follow it. It replaces the Command: lines of this brief.
src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:35 at pin 2: Report: when its result step is done, send worker_done with --report-path .dev/issues/{N}/result.md.
~~~~~

### src/superclaude/commands/issue.md

pull requests of the commits that changed this path (from `moved-cited-paths.md`): #967 (merge 758198437): 6131cce2d, ee38ebaf6; #968 (merge 54c4440c3): c19649a42, 152858c72
hunks: 12

(a) hunks

- h1: `@@ -4 +4 @@` new text (first non-blank line): "description: "Claim a GitHub issue on the origin repo (assign it, check its accuracy, write a summary and a next-step prompt, then create an Orca worktree and hand it to the coordinator, which starts  [cut at 200 of 314 chars]"; replaces old lines 4-4 (first: "description: "Claim a GitHub issue on the origin repo (assign it, check its accuracy, write a summary and a next-step pr [cut at 120 of 280 chars]")
- h2: `@@ -16,2 +16,2 @@` new text (first non-blank line): "- `--claim` takes an existing issue: assigns it to you on GitHub and, when one exists, on its ClickUp task; checks whether the issue text is still accurate against today's code and the pull requests m [cut at 200 of 2748 chars]" (+1 more new lines, 16-17); replaces old lines 16-17 (first: "- `--claim` takes an existing issue: assigns it to you on GitHub and, when one exists, on its ClickUp task; checks wheth [cut at 120 of 2517 chars]")
- h3: `@@ -19 +19 @@` new text (first non-blank line): "Both modes post directly to GitHub; nothing is shown for approval first. The one exception is `--create`: it stops for exactly one question only when the draft contradicts your own description, instru [cut at 200 of 336 chars]"; replaces old lines 19-19 (first: "Both modes post directly to GitHub; nothing is shown for approval first. The one exception is `--create`: it stops for e [cut at 120 of 244 chars]")
- h4: `@@ -43 +43 @@` new text (first non-blank line): "| `--pipeline` | claim | `full` or `worktree`, picked from the issue | `worktree`, `full`, `none` | How far the coordinator-started agent goes. Omitted means the level is picked from the issue: a bug  [cut at 200 of 562 chars]"; replaces old lines 43-43 (first: "| `--pipeline` | claim | `full` or `worktree`, picked from the issue | `worktree`, `full`, `none` | How far the launched [cut at 120 of 507 chars]")
- h5: `@@ -45 +45 @@` new text (first non-blank line): "| `--stage` | claim | none (the recommended chain) | `research`, `spec`, `plan`, `implement`, `debug` | The Project Status the issue is in; the issue watcher sends it. Step 1 of the next steps becomes [cut at 200 of 606 chars]"; replaces old lines 45-45 (first: "| `--stage` | claim | none (the recommended chain) | `research`, `spec`, `plan`, `implement`, `debug` | The Project Stat [cut at 120 of 610 chars]")
- h6: `@@ -84,2 +84,2 @@` new text (first non-blank line): "| claim | `.dev/issues/<N>/` | `scout.md`, `clickup.json`, `accuracy-check.md` (posted), `issue-summary.md` (effort in hours), `analysis/analyze-<scope>.md` (only when the issue is out of date), `reco [cut at 200 of 848 chars]" (+1 more new lines, 84-85); replaces old lines 84-85 (first: "| claim | `.dev/issues/<N>/` | `scout.md`, `clickup.json`, `accuracy-check.md` (posted), `issue-summary.md` (effort in h [cut at 120 of 613 chars]")
- h7: `@@ -87 +87 @@` new text (first non-blank line): "After a claim, the agent the coordinator starts works from `.dev/issues/<N>/launch-prompt.md` and `next-steps.md` in the worktree, in order, after the `/model` line `next-steps.md` starts with. With ` [cut at 200 of 361 chars]"; replaces old lines 87-87 (first: "After a claim, the launched agent works from `.dev/issues/<N>/launch-prompt.md` and `next-steps.md` in the worktree, in  [cut at 120 of 347 chars]")
- h8: `@@ -95 +95 @@` new text (first non-blank line): "- Spawn tier-pinned worker agents for every lookup, accuracy check and draft, and Bash-free judging agents for the related-issue check of `--create`."; replaces old lines 95-95 (first: "- Spawn tier-pinned worker agents for every lookup, accuracy check and draft.")
- h9: `@@ -97 +97 @@` new text (first non-blank line): "- On claim: assign the issue, assign the ClickUp task when `CLICKUP_API_TOKEN` and `CLICKUP_WORKSPACE_ID` are set, post or update the accuracy-check and claim comments and, unless `--pipeline none`, c [cut at 200 of 428 chars]"; replaces old lines 97-97 (first: "- On claim: assign the issue, assign the ClickUp task when `CLICKUP_API_TOKEN` and `CLICKUP_WORKSPACE_ID` are set, post  [cut at 120 of 379 chars]")
- h10: `@@ -98,0 +99 @@` new text (first non-blank line): "- On create: check the existing issues first, record Blocked by and Blocks relationships through GitHub's issue dependency endpoint (a refused write is listed and never stops the run), and comment on  [cut at 200 of 244 chars]"; pure addition
- h11: `@@ -101 +102 @@` new text (first non-blank line): "- Run `/sc:implement`, `/task`, a commit, a push or `/sc:pr-submit` itself (the coordinator-started agent may, at the level the user chose)."; replaces old lines 101-101 (first: "- Run `/sc:implement`, `/task`, a commit, a push or `/sc:pr-submit` itself (the launched agent may, at the level the use [cut at 120 of 129 chars]")
- h12: `@@ -121 +122 @@` new text (first non-blank line): "| `/sc:brainstorm`, `/sc:design`, `/sc:workflow`, `/sc:implement`, `/sc:troubleshoot` | The next-step commands a claim recommends; the coordinator-started agent runs them at the chosen level, or you r [cut at 200 of 273 chars]"; replaces old lines 121-121 (first: "| `/sc:brainstorm`, `/sc:design`, `/sc:workflow`, `/sc:implement`, `/sc:troubleshoot` | The next-step commands a claim r [cut at 120 of 262 chars]")

(b) blame map at pin 2 of the changed ranges

hunk | new line range at pin 2 | commit | pull request | merge SHA | merge date (UTC) | note
---|---|---|---|---|---|---
h1 | 4-4 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h2 | 16-16 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h2 | 17-17 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h3 | 19-19 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h4 | 43-43 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h5 | 45-45 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h6 | 84-84 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h6 | 85-85 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h7 | 87-87 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h8 | 95-95 | ee38ebaf | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h9 | 97-97 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h10 | 99-99 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h11 | 102-102 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h12 | 122-122 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 

(c) new text at pin 2

h1 `@@ -4 +4 @@`:
~~~~~
src/superclaude/commands/issue.md:4 at pin 2: description: "Claim a GitHub issue on the origin repo (assign it, check its accuracy, write a summary and a next-step prompt, then create an Orca worktree and hand it to the coordinator, which starts an agent in it) or create a templated issue with a GitHub issue type, the Complexity issue field and a mode label"
~~~~~

h2 `@@ -16,2 +16,2 @@`:
~~~~~
src/superclaude/commands/issue.md:16 at pin 2: - `--claim` takes an existing issue: assigns it to you on GitHub and, when one exists, on its ClickUp task; checks whether the issue text is still accurate against today's code and the pull requests merged since it was opened; writes a summary and a next-step prompt under `.dev/issues/<N>/`; posts two marked comments; then, unless `--pipeline none`, creates (or reuses) the Orca worktree `issue-<N> [cut at 400 of 2748 chars]
src/superclaude/commands/issue.md:17 at pin 2: - `--create` turns a description into a GitHub issue built from one of four templates, with a GitHub issue type, the Complexity issue field and a mode label. Before it posts, it checks the repository's existing issues (several searches, the bodies of the candidates read) and sorts each into Duplicate, Overlap, Related, Blocked by or Blocks; it never posts a Duplicate. GitHub only: no ClickUp task.
~~~~~

h3 `@@ -19 +19 @@`:
~~~~~
src/superclaude/commands/issue.md:19 at pin 2: Both modes post directly to GitHub; nothing is shown for approval first. The one exception is `--create`: it stops for exactly one question only when the draft contradicts your own description, instruction or flag, when an existing issue is a Duplicate of the new one, or when one overlaps it (an Overlap), and never for added material.
~~~~~

h4 `@@ -43 +43 @@`:
~~~~~
src/superclaude/commands/issue.md:43 at pin 2: | `--pipeline` | claim | `full` or `worktree`, picked from the issue | `worktree`, `full`, `none` | How far the coordinator-started agent goes. Omitted means the level is picked from the issue: a bug or a simple or medium feature of 16 hours or less gets `full`; a complex feature, a feature over 16 hours or an issue that cannot be classified gets `worktree` (the rule is in the skill, `refs/claim.m [cut at 400 of 562 chars]
~~~~~

h5 `@@ -45 +45 @@`:
~~~~~
src/superclaude/commands/issue.md:45 at pin 2: | `--stage` | claim | none (the recommended chain) | `research`, `spec`, `plan`, `implement`, `debug` | The Project Status the issue is in; the issue watcher sends it. Step 1 of the next steps becomes that stage's command, and the claim skips `/sc:recommend` (`recommend.md` says so; without `--stage` the claim still runs it) (`/sc:research`, `/sc:design` or `/sc:brainstorm`, `/sc:workflow`, `/sc:i [cut at 400 of 606 chars]
~~~~~

h6 `@@ -84,2 +84,2 @@`:
~~~~~
src/superclaude/commands/issue.md:84 at pin 2: | claim | `.dev/issues/<N>/` | `scout.md`, `clickup.json`, `accuracy-check.md` (posted), `issue-summary.md` (effort in hours), `analysis/analyze-<scope>.md` (only when the issue is out of date), `recommend.md`, `next-steps.md`, `launch-prompt.md` (the work agent's instructions; not written for `--pipeline none`), `claim-comment.md` (posted), `handoff/<id>.json` (the handoff record the coordinator  [cut at 400 of 848 chars]
src/superclaude/commands/issue.md:85 at pin 2: | create | `.dev/issues/draft-<YYYYMMDD-HHMMSS>-<slug>/`, renamed to `.dev/issues/<N>/` once the issue exists | `description.md`, `scout.md`, `related-issues.md` (one ruling per judged candidate), `related-comment.md` (posted or edited on an existing issue only when you chose to comment there), `flags.md`, `issue-body.md` (posted), `draft-notes.md` (added material and assumptions are kept there, i [cut at 400 of 540 chars]
~~~~~

h7 `@@ -87 +87 @@`:
~~~~~
src/superclaude/commands/issue.md:87 at pin 2: After a claim, the agent the coordinator starts works from `.dev/issues/<N>/launch-prompt.md` and `next-steps.md` in the worktree, in order, after the `/model` line `next-steps.md` starts with. With `--pipeline none` no worktree is created and no agent is launched: open `.dev/issues/<N>/next-steps.md` in this checkout and run its commands in your own session.
~~~~~

h8 `@@ -95 +95 @@`:
~~~~~
src/superclaude/commands/issue.md:95 at pin 2: - Spawn tier-pinned worker agents for every lookup, accuracy check and draft, and Bash-free judging agents for the related-issue check of `--create`.
~~~~~

h9 `@@ -97 +97 @@`:
~~~~~
src/superclaude/commands/issue.md:97 at pin 2: - On claim: assign the issue, assign the ClickUp task when `CLICKUP_API_TOKEN` and `CLICKUP_WORKSPACE_ID` are set, post or update the accuracy-check and claim comments and, unless `--pipeline none`, create or reuse the Orca worktree `issue-<N>` and write one handoff for the coordinator, which starts the one agent in it at the chosen level (`--pipeline none` stops after the comments, with no worktr [cut at 400 of 428 chars]
~~~~~

h10 `@@ -98,0 +99 @@`:
~~~~~
src/superclaude/commands/issue.md:99 at pin 2: - On create: check the existing issues first, record Blocked by and Blocks relationships through GitHub's issue dependency endpoint (a refused write is listed and never stops the run), and comment on an existing issue only when you choose that.
~~~~~

h11 `@@ -101 +102 @@`:
~~~~~
src/superclaude/commands/issue.md:102 at pin 2: - Run `/sc:implement`, `/task`, a commit, a push or `/sc:pr-submit` itself (the coordinator-started agent may, at the level the user chose).
~~~~~

h12 `@@ -121 +122 @@`:
~~~~~
src/superclaude/commands/issue.md:122 at pin 2: | `/sc:brainstorm`, `/sc:design`, `/sc:workflow`, `/sc:implement`, `/sc:troubleshoot` | The next-step commands a claim recommends; the coordinator-started agent runs them at the chosen level, or you run them from this checkout's `.dev/issues/<N>/` after `--pipeline none` |
~~~~~

### src/superclaude/core/WORKER-CONTRACT.md

pull requests of the commits that changed this path (from `moved-cited-paths.md`): #965 (merge 358341a7a): 26825b5a9; #966 (merge 2eba2d81f): 071559177, 2eba2d81f; #968 (merge 54c4440c3): c19649a42, 548505c74, f07e5018b, 8f4da1d36, 4d717603f, 938ee8644, 4dcecd0ad, 54c4440c3; #977 (merge ded6fe01f): 398f97689; #988 (merge a84c7af6f): d9ada9450, a84c7af6f
hunks: 7

(a) hunks

- h1: `@@ -22,0 +23 @@` new text (first non-blank line): "- **Governed work agent**: an agent the coordinator started with `worker-start` in an issue worktree, with a launch-level nonce from `pending` and a `launch` brief row, as the Handoff duty (section 4) [cut at 200 of 722 chars]"; pure addition
- h2: `@@ -84,0 +86,14 @@` new text (first non-blank line): "### Run rule" (+13 more new lines, 86-99); pure addition
- h3: `@@ -133,0 +149 @@` new text (first non-blank line): "| S13 hook cap reached | The `/sc:sweep` report shows rule `cap_reached` for a dispatch: the worker-stop hook spent its 2 blocks and the worker stopped again (or, kind `retry_cap`, the StopFailure ret [cut at 200 of 600 chars]"; pure addition
- h4: `@@ -263 +279 @@` new text (first non-blank line): "- Before any push that would publish worker commits the person has not seen, the coordinator shows them to the person and pushes only on the person's go; no earlier pre-authorization waives this, exce [cut at 200 of 1558 chars]"; replaces old lines 263-263 (first: "- Before any push that would publish worker commits the person has not seen, the coordinator shows them to the person an [cut at 120 of 1390 chars]")
- h5: `@@ -307 +323 @@` new text (first non-blank line): "The coordinator keeps watching its Run until every Task it created is settled and every result has been inspected and its admission or rejection recorded. It never stops watching on its own. When a wa [cut at 200 of 1981 chars]"; replaces old lines 307-307 (first: "The coordinator keeps watching its Run until every Task it created is settled and every result has been inspected and it [cut at 120 of 1825 chars]")
- h6: `@@ -314 +330 @@` new text (first non-blank line): "- **Status to command (level `none` only).** By this table the coordinator starts a worker only for a `none` claim, and the brief it passes to `worker-start --spec` is built by `superclaude.cli.issue_ [cut at 200 of 1312 chars]"; replaces old lines 314-314 (first: "- **Status to command (level `none` only).** The coordinator starts a worker only for a `none` claim, and the brief it p [cut at 120 of 1192 chars]")
- h7: `@@ -316,0 +333,18 @@` new text (first non-blank line): "- **Worker settings.** For a claimed issue, the worktree step also writes a worker-only `.claude/settings.local.json` that is intended to switch Claude Code's prompt suggestions off in the worker star [cut at 200 of 535 chars]" (+17 more new lines, 333-350); pure addition

(b) blame map at pin 2 of the changed ranges

hunk | new line range at pin 2 | commit | pull request | merge SHA | merge date (UTC) | note
---|---|---|---|---|---|---
h1 | 23-23 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h2 | 86-95 | 398f9768 | #977 | ded6fe01fd5de5428050bfabcfb63471c6a0cf88 | 2026-12-01T06:47:31Z | 
h2 | 96-96 | d9ada945 | #988 | a84c7af6f6fe8a329fb7b73c002e93ccd903abe4 | 2026-12-01T07:18:47Z | 
h2 | 97-99 | 398f9768 | #977 | ded6fe01fd5de5428050bfabcfb63471c6a0cf88 | 2026-12-01T06:47:31Z | 
h3 | 149-149 | 26825b5a | #965 | 358341a7af219a9b892eaa2d6e4e9b29c85ef892 | 2026-12-01T04:01:14Z | 
h4 | 279-279 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h5 | 323-323 | 26825b5a | #965 | 358341a7af219a9b892eaa2d6e4e9b29c85ef892 | 2026-12-01T04:01:14Z | 
h6 | 330-330 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h7 | 333-333 | 07155917 | #966 | 2eba2d81fabbfcc8e437470500e4b21cbb446237 | 2026-12-01T04:01:56Z | 
h7 | 334-335 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h7 | 336-336 | 4dcecd0a | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h7 | 337-337 | 4d717603 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h7 | 338-338 | 938ee864 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h7 | 339-339 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h7 | 340-340 | 4d717603 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h7 | 341-342 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h7 | 343-343 | 938ee864 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h7 | 344-344 | f07e5018 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h7 | 345-350 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 

(c) new text at pin 2

h1 `@@ -22,0 +23 @@`:
~~~~~
src/superclaude/core/WORKER-CONTRACT.md:23 at pin 2: - **Governed work agent**: an agent the coordinator started with `worker-start` in an issue worktree, with a launch-level nonce from `pending` and a `launch` brief row, as the Handoff duty (section 4) describes. It runs the chain of its rendered launch prompt. The brief has no `Command:` lines, so the brief guard has nothing to check. The commands inside the launch prompt are not forced to carry ` [cut at 400 of 722 chars]
~~~~~

h2 `@@ -84,0 +86,14 @@`:
~~~~~
src/superclaude/core/WORKER-CONTRACT.md:86 at pin 2: ### Run rule
src/superclaude/core/WORKER-CONTRACT.md:87 at pin 2: 
src/superclaude/core/WORKER-CONTRACT.md:88 at pin 2: The owner decided on 2026-12-01 that a project uses one Orca Run. Issue 755 reported that a terminal reads only the inbox of the Run it is bound to, so after a second Run a worker's question in the first Run sat unread for about 10 hours; one Run avoids that case.
... [8 more lines, 89-96, not quoted; hunk has 14 new lines]
src/superclaude/core/WORKER-CONTRACT.md:97 at pin 2: - A worker or launched agent never runs `run-create` or `run-use` (this extends WC-13).
src/superclaude/core/WORKER-CONTRACT.md:98 at pin 2: - This rule is a duty of the coordinator and no hook blocks a coordinator or a person from running `run-create`, so a breach is found only after the fact.
src/superclaude/core/WORKER-CONTRACT.md:99 at pin 2: 
~~~~~

h3 `@@ -133,0 +149 @@`:
~~~~~
src/superclaude/core/WORKER-CONTRACT.md:149 at pin 2: | S13 hook cap reached | The `/sc:sweep` report shows rule `cap_reached` for a dispatch: the worker-stop hook spent its 2 blocks and the worker stopped again (or, kind `retry_cap`, the StopFailure retries ended). The row is a hint from a file, not an Orca fact | L1 only (read-only: `worker-show`, `worker-read --source transcript`, a screen read, the contract `stat`), once when the row is first see [cut at 400 of 600 chars]
~~~~~

h4 `@@ -263 +279 @@`:
~~~~~
src/superclaude/core/WORKER-CONTRACT.md:279 at pin 2: - Before any push that would publish worker commits the person has not seen, the coordinator shows them to the person and pushes only on the person's go; no earlier pre-authorization waives this, except the person's own typed `/sc:pr-submit --monitor 3` line or the Full Submit go in the next sentence, which belong to the launched agent's own run and never to the coordinator. At Full Submit the lau [cut at 400 of 1558 chars]
~~~~~

h5 `@@ -307 +323 @@`:
~~~~~
src/superclaude/core/WORKER-CONTRACT.md:323 at pin 2: The coordinator keeps watching its Run until every Task it created is settled and every result has been inspected and its admission or rejection recorded. It never stops watching on its own. When a wait on Orca expires, the coordinator re-arms it. On every coordinator wake or wait timeout, at most once every 5 minutes, the coordinator runs "The sweep." under `### Liveness supervision` unchanged an [cut at 400 of 1981 chars]
~~~~~

h6 `@@ -314 +330 @@`:
~~~~~
src/superclaude/core/WORKER-CONTRACT.md:330 at pin 2: - **Status to command (level `none` only).** By this table the coordinator starts a worker only for a `none` claim, and the brief it passes to `worker-start --spec` is built by `superclaude.cli.issue_pipeline.brief` with one row per Status: Research runs `/sc:research`; Spec runs `/sc:design` when `issue-summary.md` has `spec-route: design` and `/sc:brainstorm` (with `--handoff design`) when it ha [cut at 400 of 1312 chars]
~~~~~

h7 `@@ -316,0 +333,18 @@`:
~~~~~
src/superclaude/core/WORKER-CONTRACT.md:333 at pin 2: - **Worker settings.** For a claimed issue, the worktree step also writes a worker-only `.claude/settings.local.json` that is intended to switch Claude Code's prompt suggestions off in the worker started there; a live check has not yet confirmed the effect. It covers only worktrees that step prepared: a worker started in any other worktree, a worker already running and a person's own session are n [cut at 400 of 535 chars]
src/superclaude/core/WORKER-CONTRACT.md:334 at pin 2: - **Handoff duty (levels `worktree`, `full` and `full-submit`).** A claim at one of these levels starts no agent. It writes one JSON handoff record (`superclaude issue-pipeline handoff-create`) in the issue folder and ends. The coordinator then starts the one work agent, at each wake, for each issue whose handoff is not `settled`, after the `claim-status` read of step 1 of the Wake order. Every re [cut at 400 of 508 chars]
src/superclaude/core/WORKER-CONTRACT.md:335 at pin 2:   1. **H1 Discover.** Run `superclaude issue-pipeline handoff-show <the issue folder> --issue <N>` over the `.dev/issues/*/handoff/` folders of the checkout that ran the claim. It prints a list, because a worktree can have several attempts. Nothing found: nothing to do.
... [12 more lines, 336-347, not quoted; hunk has 18 new lines]
src/superclaude/core/WORKER-CONTRACT.md:348 at pin 2: - **Run rule.** The coordinator holds exactly one Run for the work it starts. After a restart it rebinds with `run-use` to the `run_id` of the last open handoff's `execution`; it never runs `run-create` because of a claim wake. For a Dispatch in another Run it reads `worker-list --run <id>` and `task-list --run <id>` (read-only, no bind) at each wake, so a finished worker in an unbound Run is seen [cut at 400 of 585 chars]
src/superclaude/core/WORKER-CONTRACT.md:349 at pin 2: - **Closeout.** The Dispatch id the coordinator records in `handoff.execution` and in the adoption row is the id it passes to `/sc:closeout --dispatch`. A handoff no coordinator ever acted on has no Task; closeout then ends the task item as `not_reached`, which is stated and is not a fault.
src/superclaude/core/WORKER-CONTRACT.md:350 at pin 2: - **Identity.** The JSON handoff record is the identity of a handoff. `handoff.md` and `new-session-prompt.md` are bodies only. When sources disagree the order of authority is Orca, then the adoption row, then `handoff.execution`, then a legacy `launch` entry.
~~~~~

### src/superclaude/hooks/hooks.json

pull requests of the commits that changed this path (from `moved-cited-paths.md`): #981 (merge 1df36c3c1): 1c934c220
hunks: 1

(a) hunks

- h1: `@@ -189,0 +190,11 @@` new text (first non-blank line): "    ]," (+10 more new lines, 190-200); pure addition

(b) blame map at pin 2 of the changed ranges

hunk | new line range at pin 2 | commit | pull request | merge SHA | merge date (UTC) | note
---|---|---|---|---|---|---
h1 | 190-200 | 1c934c22 | #981 | 1df36c3c1418f19bb0dc55432ce406b7b54aacc6 | 2026-12-01T07:18:32Z | 

(c) new text at pin 2

h1 `@@ -189,0 +190,11 @@`:
~~~~~
src/superclaude/hooks/hooks.json:190 at pin 2:     ],
src/superclaude/hooks/hooks.json:191 at pin 2:     "Stop": [
src/superclaude/hooks/hooks.json:192 at pin 2:       {
src/superclaude/hooks/hooks.json:193 at pin 2:         "hooks": [
src/superclaude/hooks/hooks.json:194 at pin 2:           {
src/superclaude/hooks/hooks.json:195 at pin 2:             "type": "command",
src/superclaude/hooks/hooks.json:196 at pin 2:             "command": "~/.claude/hooks/worker-stop-guard.sh",
src/superclaude/hooks/hooks.json:197 at pin 2:             "timeout": 5
src/superclaude/hooks/hooks.json:198 at pin 2:           }
src/superclaude/hooks/hooks.json:199 at pin 2:         ]
src/superclaude/hooks/hooks.json:200 at pin 2:       }
~~~~~

### src/superclaude/hooks/scripts/launch-level-guard.sh

pull requests of the commits that changed this path (from `moved-cited-paths.md`): #968 (merge 54c4440c3): c19649a42
hunks: 2

(a) hunks

- h1: `@@ -457,0 +458,3 @@` new text (first non-blank line): "            # `issue-pipeline handoff-create` and `handoff-mark` write the handoff record the" (+2 more new lines, 458-460); pure addition
- h2: `@@ -459 +462 @@` new text (first non-blank line): "            case $T in *release-worker* | *release_worker* | *issue-pipeline*adopt-* | *issue-pipeline*record-* | *issue-pipeline*handoff-mark* | *issue-pipeline*handoff-create* | *issue_pipeline*rele [cut at 200 of 593 chars]"; replaces old lines 459-459 (first: "            case $T in *release-worker* | *release_worker* | *issue-pipeline*adopt-* | *issue-pipeline*record-* | *issue [cut at 120 of 527 chars]")

(b) blame map at pin 2 of the changed ranges

hunk | new line range at pin 2 | commit | pull request | merge SHA | merge date (UTC) | note
---|---|---|---|---|---|---
h1 | 458-460 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h2 | 462-462 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 

(c) new text at pin 2

h1 `@@ -457,0 +458,3 @@`:
~~~~~
src/superclaude/hooks/scripts/launch-level-guard.sh:458 at pin 2:             # `issue-pipeline handoff-create` and `handoff-mark` write the handoff record the
src/superclaude/hooks/scripts/launch-level-guard.sh:459 at pin 2:             # coordinator starts the work agent from; a bound worker must not run them (the
src/superclaude/hooks/scripts/launch-level-guard.sh:460 at pin 2:             # unbound claim agent can). `handoff-show` is read-only and stays allowed.
~~~~~

h2 `@@ -459 +462 @@`:
~~~~~
src/superclaude/hooks/scripts/launch-level-guard.sh:462 at pin 2:             case $T in *release-worker* | *release_worker* | *issue-pipeline*adopt-* | *issue-pipeline*record-* | *issue-pipeline*handoff-mark* | *issue-pipeline*handoff-create* | *issue_pipeline*release* | *issue_pipeline*approval_record* | *issue-pipeline[[:space:]]complete[[:space:]]* | *issue-pipeline[[:space:]]complete | *issue-pipeline[[:space:]]advance[[:space:]]* | *issue-pipeline[[:space: [cut at 400 of 593 chars]
~~~~~

### src/superclaude/skills/sc-issue-protocol/SKILL.md

pull requests of the commits that changed this path (from `moved-cited-paths.md`): #966 (merge 2eba2d81f): 071559177; #967 (merge 758198437): 6131cce2d, 086ec30f6, ee38ebaf6, 7f0153fa5, 188ec2231, 1cd9b27ea, 758198437; #968 (merge 54c4440c3): c19649a42, 8f4da1d36, 152858c72; #990 (merge 6cc2e8291): 581140c87, 0c222e7c2, 510ee1f84
hunks: 23

(a) hunks

- h1: `@@ -3 +3 @@` new text (first non-blank line): "description: "Behavioral protocol for /sc:issue: --claim assigns an existing GitHub issue on the origin repo (and its ClickUp task), checks its accuracy, writes a summary and a next-step prompt, then  [cut at 200 of 548 chars]"; replaces old lines 3-3 (first: "description: "Behavioral protocol for /sc:issue: --claim assigns an existing GitHub issue on the origin repo (and its Cl [cut at 120 of 505 chars]")
- h2: `@@ -17 +17 @@` new text (first non-blank line): "- **`--claim <number|url>`**: assign an existing issue of the origin repo to the current user on GitHub and, when one exists, on its ClickUp task; check whether the issue text is still accurate; write [cut at 200 of 1529 chars]"; replaces old lines 17-17 (first: "- **`--claim <number|url>`**: assign an existing issue of the origin repo to the current user on GitHub and, when one ex [cut at 120 of 1388 chars]")
- h3: `@@ -29 +29 @@` new text (first non-blank line): "| `refs/create.md` | at the start of create mode: Waves 0-5 with the related-issue lookup and Wave 1b, flag-settling table, depth-to-worker table, contradiction prompt rule, the Priority rule set and  [cut at 200 of 234 chars]"; replaces old lines 29-29 (first: "| `refs/create.md` | at the start of create mode: Waves 0-5, flag-settling table, depth-to-worker table, contradiction p [cut at 120 of 192 chars]")
- h4: `@@ -35 +35,7 @@` new text (first non-blank line): "| `scripts/issue_criteria.py` | claim Wave 4 (`extract`, then `append`): writes the issue's acceptance criteria into `issue-summary.md` as `REQ-<issue><ddd>` bullets; claim Wave 5 feature chains and t [cut at 200 of 257 chars]" (+6 more new lines, 35-41); replaces old lines 35-35 (first: "| `scripts/orca_worktree.py` | claim Wave 0 (`preflight`), Wave 5 (`prompt`), Wave 7 (`worktree`) and Wave 8 (`launch`): [cut at 120 of 154 chars]")
- h5: `@@ -50,0 +57,2 @@` new text (first non-blank line): "| `templates/related-issues.md` | `related-issues.md` (create, Wave 1b: one ruling per judged candidate) |" (+1 more new lines, 57-58); pure addition
- h6: `@@ -62,0 +71,3 @@` new text (first non-blank line): "| `issue-judge-t3` | `claude-gw-tier2b` | `~/.claude/agents/issue-judge-t3.md` |" (+2 more new lines, 71-73); pure addition
- h7: `@@ -64 +75,3 @@` new text (first non-blank line): "The three `issue-judge-t<N>` agents run the create Wave 1b related-issue judgement at quick, standard and deep depth. They hold `Read, Grep, Glob` and no Bash and no Write tool, because they read issu [cut at 200 of 648 chars]" (+2 more new lines, 75-77); replaces old lines 64-64 (first: "Claude Code reads the project `.claude/agents/` copy first when one exists. The Agent call's `model` parameter takes ali [cut at 120 of 823 chars]")
- h8: `@@ -74 +87 @@` new text (first non-blank line): "- The orchestrator (this skill) is the only place that writes to GitHub or ClickUp: `gh issue edit <N> --repo <R> --add-assignee @me`, `gh issue comment <N> --repo <R> --body-file <file>`, `gh api -X  [cut at 200 of 656 chars]"; replaces old lines 74-74 (first: "- The orchestrator (this skill) is the only place that writes to GitHub or ClickUp: `gh issue edit <N> --repo <R> --add- [cut at 120 of 458 chars]")
- h9: `@@ -76 +89 @@` new text (first non-blank line): "- Posts go up directly (B1); the full body or comment is never shown for approval. The only user prompt is one combined question, for a supported contradiction of the user's own description, instructi [cut at 200 of 318 chars]"; replaces old lines 76-76 (first: "- Posts go up directly (B1); the full body or comment is never shown for approval. The only user prompt is one question  [cut at 120 of 259 chars]")
- h10: `@@ -88 +101 @@` new text (first non-blank line): "5. **Wave 4, accuracy check and summary.** Spawn `issue-worker-t2`, or `issue-worker-t1` when `scout.md` says `complex`; it writes `<D>/accuracy-check.md`, `<D>/issue-summary.md` (effort in hours) and [cut at 200 of 644 chars]"; replaces old lines 88-88 (first: "5. **Wave 4, accuracy check and summary.** Spawn `issue-worker-t2`, or `issue-worker-t1` when `scout.md` says `complex`; [cut at 120 of 459 chars]")
- h11: `@@ -90,3 +103,3 @@` new text (first non-blank line): "7. **Wave 6, post.** Post or edit (by marker) the accuracy-check comment and the claim comment (`templates/claim-comment.md`). Then continue with Wave 7 (worktree) and Wave 8 (handoff), except for `-- [cut at 200 of 411 chars]" (+2 more new lines, 103-105); replaces old lines 90-92 (first: "7. **Wave 6, post.** Post or edit (by marker) the accuracy-check comment and the claim comment (`templates/claim-comment [cut at 120 of 390 chars]")
- h12: `@@ -99 +112,2 @@` new text (first non-blank line): "2. **Wave 1, lookup.** Load `refs/tiers.md`. Spawn `issue-worker-t3` first (B13): repo labels, repo issue types, the Complexity field of the organization and the related-issue counts into `<D>/scout.m [cut at 200 of 495 chars]" (+1 more new lines, 112-113); replaces old lines 99-99 (first: "2. **Wave 1, lookup.** Load `refs/tiers.md`. Spawn `issue-worker-t3` first (B13): repo labels, repo issue types, the Com [cut at 120 of 198 chars]")
- h13: `@@ -102,2 +116,2 @@` new text (first non-blank line): "5. **Wave 4, draft the body** with the depth's worker into `<D>/issue-body.md` and `<D>/draft-notes.md`. At every depth the worker fills `## Priority`, `## Fix approach` and `## Test plan` from the `/ [cut at 200 of 570 chars]" (+1 more new lines, 116-117); replaces old lines 102-103 (first: "5. **Wave 4, draft the body** with the depth's worker into `<D>/issue-body.md` and `<D>/draft-notes.md`. At every depth  [cut at 120 of 468 chars]")
- h14: `@@ -131,3 +145,3 @@` new text (first non-blank line): "handoff_status: written | already | blocked | not_requested" (+2 more new lines, 145-147); replaces old lines 131-133 (first: "launch_status: launched | already_launched | failed | not_requested")
- h15: `@@ -136 +150 @@` new text (first non-blank line): "For `--pipeline none` no worktree is created: `worktree_status` is `not_requested` and `worktree_path`, `worktree_branch`, `worktree_match_key` and `worktree_warning` are `null`. `handoff_status` is ` [cut at 200 of 1388 chars]"; replaces old lines 136-136 (first: "For `--pipeline none` no worktree is created: `worktree_status` is `not_requested` and `worktree_path`, `worktree_branch [cut at 120 of 1380 chars]")
- h16: `@@ -138 +152 @@` new text (first non-blank line): "`pipeline_level` holds the level used in this run: the `--pipeline` value or, when it was omitted, the level the default rule of `refs/claim.md` (Wave 5) picked. A `handoff_status` of `already` or `bl [cut at 200 of 380 chars]"; replaces old lines 138-138 (first: "`pipeline_level` holds the level used in this run: the `--pipeline` value or, when it was omitted, the level the default [cut at 120 of 524 chars]")
- h17: `@@ -142 +156 @@` new text (first non-blank line): "Create mode adds these seven fields after the claim block (claim mode prints none of them; on a STOP the fields that do not apply are `null`):"; replaces old lines 142-142 (first: "Create mode adds these three fields after the claim block (claim mode prints none of them; on a STOP the fields that do  [cut at 120 of 142 chars]")
- h18: `@@ -147,0 +162,4 @@` new text (first non-blank line): "duplicate_of: [<issue numbers of the Duplicate rulings, or empty>]" (+3 more new lines, 162-165); pure addition
- h19: `@@ -161,2 +179,2 @@` new text (first non-blank line): "| Worktree step fails or needs attention (`W-ORCA-LIST-FAILED`, `W-ORIGIN-BASE-MISSING`, `W-ORIGIN-BASE-STALE`, `W-WORKTREE-CREATE-FAILED`, `W-WORKTREE-AMBIGUOUS`, `W-WORKTREE-STALE`, `W-WORKTREE-COPY [cut at 200 of 426 chars]" (+1 more new lines, 179-180); replaces old lines 161-162 (first: "| Worktree step fails or needs attention (`W-ORCA-LIST-FAILED`, `W-ORIGIN-BASE-MISSING`, `W-ORIGIN-BASE-STALE`, `W-WORKT [cut at 120 of 398 chars]")
- h20: `@@ -168,2 +186,2 @@` new text (first non-blank line): "| `issue-worker-t1` spawn fails because `claude-gw-tier1b` is not served to this user | Retry the same job once with `issue-worker-t2` (T1 -> T2 fallback; `issue-judge-t1` retries as `issue-judge-t2`) [cut at 200 of 489 chars]" (+1 more new lines, 186-187); replaces old lines 168-169 (first: "| `issue-worker-t1` spawn fails because `claude-gw-tier1b` is not served to this user | Retry the same job once with `is [cut at 120 of 364 chars]")
- h21: `@@ -178,0 +197,4 @@` new text (first non-blank line): "| A Duplicate ruling and a stop (chosen, or nobody to answer) | STOP `E-DUPLICATE`; nothing is posted and no issue is created |" (+3 more new lines, 197-200); pure addition
- h22: `@@ -187 +209 @@` new text (first non-blank line): "- After the comments, and unless `--pipeline none`, create or reuse the Orca worktree `issue-<N>` through `scripts/orca_worktree.py` and write one handoff for the coordinator through the `superclaude  [cut at 200 of 358 chars]"; replaces old lines 187-187 (first: "- After the comments, and unless `--pipeline none`, create or reuse the Orca worktree `issue-<N>` and launch one agent i [cut at 120 of 241 chars]")
- h23: `@@ -191 +213 @@` new text (first non-blank line): "- Run `/sc:implement`, `/task`, a commit, a push or `/sc:pr-submit` itself, or any step of `next-steps.md` (the work agent the coordinator starts may, at the level the user chose)."; replaces old lines 191-191 (first: "- Run `/sc:implement`, `/task`, a commit, a push or `/sc:pr-submit` itself, or any step of `next-steps.md` (the launched [cut at 120 of 161 chars]")

(b) blame map at pin 2 of the changed ranges

hunk | new line range at pin 2 | commit | pull request | merge SHA | merge date (UTC) | note
---|---|---|---|---|---|---
h1 | 3-3 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h2 | 17-17 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h3 | 29-29 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h4 | 35-35 | 0c222e7c | #990 | 6cc2e8291258e25d6fce531a72137ee8a7b0002e | 2026-12-01T08:17:03Z | 
h4 | 36-36 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h4 | 37-37 | ee38ebaf | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h4 | 38-38 | 188ec223 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h4 | 39-39 | 1cd9b27e | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h4 | 40-40 | 7f0153fa | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h4 | 41-41 | ee38ebaf | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h5 | 57-58 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h6 | 71-73 | ee38ebaf | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h7 | 75-75 | 188ec223 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h7 | 76-77 | ee38ebaf | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h8 | 87-87 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h9 | 89-89 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h10 | 101-101 | 581140c8 | #990 | 6cc2e8291258e25d6fce531a72137ee8a7b0002e | 2026-12-01T08:17:03Z | 
h11 | 103-103 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h11 | 104-104 | 07155917 | #966 | 2eba2d81fabbfcc8e437470500e4b21cbb446237 | 2026-12-01T04:01:56Z | 
h11 | 105-105 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h12 | 112-112 | ee38ebaf | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h12 | 113-113 | 188ec223 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h13 | 116-117 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h14 | 145-147 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h15 | 150-150 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h16 | 152-152 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h17 | 156-156 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h18 | 162-165 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h19 | 179-179 | 07155917 | #966 | 2eba2d81fabbfcc8e437470500e4b21cbb446237 | 2026-12-01T04:01:56Z | 
h19 | 180-180 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h20 | 186-187 | ee38ebaf | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h21 | 197-197 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h21 | 198-198 | 7f0153fa | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h21 | 199-199 | 188ec223 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h21 | 200-200 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h22 | 209-209 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h23 | 213-213 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 

(c) new text at pin 2

h1 `@@ -3 +3 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/SKILL.md:3 at pin 2: description: "Behavioral protocol for /sc:issue: --claim assigns an existing GitHub issue on the origin repo (and its ClickUp task), checks its accuracy, writes a summary and a next-step prompt, then creates an Orca worktree and writes a handoff for the coordinator, which starts the agent in it at the --pipeline level; --create files a templated GitHub issue with a GitHub issue type, the Complexit [cut at 400 of 548 chars]
~~~~~

h2 `@@ -17 +17 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/SKILL.md:17 at pin 2: - **`--claim <number|url>`**: assign an existing issue of the origin repo to the current user on GitHub and, when one exists, on its ClickUp task; check whether the issue text is still accurate; write a summary cheatsheet and the next-step prompt; post two marked comments; then, unless `--pipeline none` (which creates no worktree, launches no agent and ends after the comments), create or reuse the [cut at 400 of 1529 chars]
~~~~~

h3 `@@ -29 +29 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/SKILL.md:29 at pin 2: | `refs/create.md` | at the start of create mode: Waves 0-5 with the related-issue lookup and Wave 1b, flag-settling table, depth-to-worker table, contradiction prompt rule, the Priority rule set and the three required plan sections |
~~~~~

h4 `@@ -35 +35,7 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/SKILL.md:35 at pin 2: | `scripts/issue_criteria.py` | claim Wave 4 (`extract`, then `append`): writes the issue's acceptance criteria into `issue-summary.md` as `REQ-<issue><ddd>` bullets; claim Wave 5 feature chains and the plan gate carry and cite them (bug plans do not yet) |
src/superclaude/skills/sc-issue-protocol/SKILL.md:36 at pin 2: | `scripts/orca_worktree.py` | claim Wave 0 (`preflight`), Wave 5 (`prompt`) and Wave 7 (`worktree`), and the coordinator's `pending` and `enforce` steps; its `launch` subcommand is a retired manual path, not a claim step: the only file that calls `orca` |
src/superclaude/skills/sc-issue-protocol/SKILL.md:37 at pin 2: | `scripts/fetch_candidates.py` | create Wave 1: runs the read-only searches and body GETs for the related-issue check itself, writes `<D>/candidates.json` and prints counts only, never a title or a body |
src/superclaude/skills/sc-issue-protocol/SKILL.md:38 at pin 2: | `scripts/validate_related_issues.py` | create Wave 1b: checks the text a judging agent returned (shape, quotes, 200-character limit, budget, secret-like text) before the orchestrator uses the saved `related-issues.md`; prints problem lines, never file text |
src/superclaude/skills/sc-issue-protocol/SKILL.md:39 at pin 2: | `scripts/find_related_comment.py` | create Wave 5 step 0: finds our earlier related comment on the chosen issue by author, marker and `Source:` line and prints only its id or `none`, never comment text |
src/superclaude/skills/sc-issue-protocol/SKILL.md:40 at pin 2: | `scripts/comment_scan.py` | create Wave 5 step 0: scans `related-comment.md` for secret-like text before it is posted; prints kinds, never text |
src/superclaude/skills/sc-issue-protocol/SKILL.md:41 at pin 2: | `scripts/candidate_overlap.py` | create Wave 1: scores the fetched candidate issues against the description and shortlists them for the Wave 1b judge; prints no issue text and never assigns a kind |
~~~~~

h5 `@@ -50,0 +57,2 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/SKILL.md:57 at pin 2: | `templates/related-issues.md` | `related-issues.md` (create, Wave 1b: one ruling per judged candidate) |
src/superclaude/skills/sc-issue-protocol/SKILL.md:58 at pin 2: | `templates/related-comment.md` | `related-comment.md` (create, posted or edited on an existing issue when the person chose to comment there) |
~~~~~

h6 `@@ -62,0 +71,3 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/SKILL.md:71 at pin 2: | `issue-judge-t3` | `claude-gw-tier2b` | `~/.claude/agents/issue-judge-t3.md` |
src/superclaude/skills/sc-issue-protocol/SKILL.md:72 at pin 2: | `issue-judge-t2` | `claude-gw-tier2` | `~/.claude/agents/issue-judge-t2.md` |
src/superclaude/skills/sc-issue-protocol/SKILL.md:73 at pin 2: | `issue-judge-t1` | `claude-gw-tier1b` | `~/.claude/agents/issue-judge-t1.md` |
~~~~~

h7 `@@ -64 +75,3 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/SKILL.md:75 at pin 2: The three `issue-judge-t<N>` agents run the create Wave 1b related-issue judgement at quick, standard and deep depth. They hold `Read, Grep, Glob` and no Bash and no Write tool, because they read issue text written by other people (a Write tool cannot be limited to one path); they are spawned with `subagent_type: issue-judge-t<N>` and no `model` parameter like the workers. A judge writes no file:  [cut at 400 of 648 chars]
src/superclaude/skills/sc-issue-protocol/SKILL.md:76 at pin 2: 
src/superclaude/skills/sc-issue-protocol/SKILL.md:77 at pin 2: Claude Code reads the project `.claude/agents/` copy first when one exists. The Agent call's `model` parameter takes aliases only and overrides the frontmatter, so passing it would lose the pin (`refs/tiers.md`). A spawn that fails because the picker ID is not served is STOP `E-TIER-UNAVAILABLE`; there is no alias fallback. The one exception is `issue-worker-t1` (and its judge twin `issue-judge-t1 [cut at 400 of 980 chars]
~~~~~

h8 `@@ -74 +87 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/SKILL.md:87 at pin 2: - The orchestrator (this skill) is the only place that writes to GitHub or ClickUp: `gh issue edit <N> --repo <R> --add-assignee @me`, `gh issue comment <N> --repo <R> --body-file <file>`, `gh api -X PATCH repos/<R>/issues/comments/<id> -F body=@<file>`, `gh issue create --repo <R> ...` (create mode adds `--type <name>`), `gh api -X POST repos/<R>/issues/<N>/issue-field-values --input <file>`, `gh [cut at 400 of 656 chars]
~~~~~

h9 `@@ -76 +89 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/SKILL.md:89 at pin 2: - Posts go up directly (B1); the full body or comment is never shown for approval. The only user prompt is one combined question, for a supported contradiction of the user's own description, instruction or flag, for a Duplicate ruling or for an Overlap ruling, never for added material (`refs/create.md`, default D14).
~~~~~

h10 `@@ -88 +101 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/SKILL.md:101 at pin 2: 5. **Wave 4, accuracy check and summary.** Spawn `issue-worker-t2`, or `issue-worker-t1` when `scout.md` says `complex`; it writes `<D>/accuracy-check.md`, `<D>/issue-summary.md` (effort in hours) and, when out of date, the analysis report as `<D>/analysis/analyze-<scope>.md` (`<scope>` in this file name is the last segment of the main path the issue touches). No file under `<D>/analysis/` has a n [cut at 400 of 644 chars]
~~~~~

h11 `@@ -90,3 +103,3 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/SKILL.md:103 at pin 2: 7. **Wave 6, post.** Post or edit (by marker) the accuracy-check comment and the claim comment (`templates/claim-comment.md`). Then continue with Wave 7 (worktree) and Wave 8 (handoff), except for `--pipeline none`, which ends the claim here (print the final output and the return contract). A STOP in Waves 0 to 6 means no Orca call after the Wave 0 check. This skill never runs a step of `next-step [cut at 400 of 411 chars]
src/superclaude/skills/sc-issue-protocol/SKILL.md:104 at pin 2: 8. **Wave 7, worktree.** Not for `--pipeline none`. `orca_worktree.py worktree --repo <R> --number <N> --base origin/<B> --source <D>` creates or reuses the worktree and copies `<D>` into it. The step also writes `.claude/settings.local.json` in the worktree with Claude Code prompt suggestions switched off, as a warning-only step. Every failure is a warning: the claim `status` stays `success`.
src/superclaude/skills/sc-issue-protocol/SKILL.md:105 at pin 2: 9. **Wave 8, handoff.** Only when `--pipeline` is not `none`: `superclaude issue-pipeline handoff-create <D> --issue <N> ...` writes one durable handoff record of the worktree (the Wave 7 facts and the three input files; `refs/claim.md` Wave 8 has the flags) and the claim ends its turn. When Wave 7 `status` is `failed` the handoff is written with `outcome: failed` and no agent is ever started for  [cut at 400 of 2192 chars]
~~~~~

h12 `@@ -99 +112,2 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/SKILL.md:112 at pin 2: 2. **Wave 1, lookup.** Load `refs/tiers.md`. Spawn `issue-worker-t3` first (B13): repo labels, repo issue types, the Complexity field of the organization and the related-issue counts into `<D>/scout.md`: the worker runs `scripts/fetch_candidates.py` (several searches, quick 3, standard 5, deep 8, and the bodies of the hits fetched up to a cap, with counts printed and no issue text) and `scripts/ca [cut at 400 of 495 chars]
src/superclaude/skills/sc-issue-protocol/SKILL.md:113 at pin 2: 2a. **Wave 1b, judge the related issues.** The depth's Bash-free judge (`issue-judge-t3` at quick, `issue-judge-t2` at standard, `issue-judge-t1` at deep with the T1 to T2 fallback) reads the shortlisted records of `<D>/candidates.json` up to the depth's budget (quick 5, standard 10, deep 15) and returns the text of `related-issues.md`, which the orchestrator saves as `<D>/related-issues.md` and c [cut at 400 of 759 chars]
~~~~~

h13 `@@ -102,2 +116,2 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/SKILL.md:116 at pin 2: 5. **Wave 4, draft the body** with the depth's worker into `<D>/issue-body.md` and `<D>/draft-notes.md`. At every depth the worker fills `## Priority`, `## Fix approach` and `## Test plan` from the `/sc:analyze` pass and never writes "Not known yet" there (rules in `refs/create.md`). Ask no question when `draft-notes.md` holds only additions or nothing and `related-issues.md` holds no Duplicate or [cut at 400 of 570 chars]
src/superclaude/skills/sc-issue-protocol/SKILL.md:117 at pin 2: 6. **Wave 5, post.** Load `refs/labels.md`. Step 0 first: a Duplicate stop posts nothing and ends with STOP `E-DUPLICATE`; the chosen "comment on #<M> instead" posts or edits `related-comment.md` on #<M>, creates no issue and ends with STOP `E-COMMENT-INSTEAD`. Otherwise apply only the mode label, and only when it exists in `<R>`; `gh issue create --repo <R> --title "[FEATURE] <title>"` or `"[BUG] [cut at 400 of 1360 chars]
~~~~~

h14 `@@ -131,3 +145,3 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/SKILL.md:145 at pin 2: handoff_status: written | already | blocked | not_requested
src/superclaude/skills/sc-issue-protocol/SKILL.md:146 at pin 2: handoff_state: <state of the handoff record or null>
src/superclaude/skills/sc-issue-protocol/SKILL.md:147 at pin 2: handoff_warning: <W- code or null>
~~~~~

h15 `@@ -136 +150 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/SKILL.md:150 at pin 2: For `--pipeline none` no worktree is created: `worktree_status` is `not_requested` and `worktree_path`, `worktree_branch`, `worktree_match_key` and `worktree_warning` are `null`. `handoff_status` is `not_requested` for `--pipeline none` (and `handoff_state` and `handoff_warning` are `null`). `worktree_match_key` is `null` for a newly created worktree. When `worktree_status` is `failed` the handoff [cut at 400 of 1388 chars]
~~~~~

h16 `@@ -138 +152 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/SKILL.md:152 at pin 2: `pipeline_level` holds the level used in this run: the `--pipeline` value or, when it was omitted, the level the default rule of `refs/claim.md` (Wave 5) picked. A `handoff_status` of `already` or `blocked` keeps the level of the stored handoff: read it with `superclaude issue-pipeline handoff-show <D> --issue <N>`, because the stored level wins over the level picked in Wave 5.
~~~~~

h17 `@@ -142 +156 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/SKILL.md:156 at pin 2: Create mode adds these seven fields after the claim block (claim mode prints none of them; on a STOP the fields that do not apply are `null`):
~~~~~

h18 `@@ -147,0 +162,4 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/SKILL.md:162 at pin 2: duplicate_of: [<issue numbers of the Duplicate rulings, or empty>]
src/superclaude/skills/sc-issue-protocol/SKILL.md:163 at pin 2: overlap_with: [<issue numbers of the Overlap rulings, or empty>]
src/superclaude/skills/sc-issue-protocol/SKILL.md:164 at pin 2: related_comment_url: <url of the related comment posted or edited on an existing issue, or null>
src/superclaude/skills/sc-issue-protocol/SKILL.md:165 at pin 2: dependencies_recorded: [<each recorded pair as "#<A> blocked by #<B>" (#<A> the blocked issue), or empty>]
~~~~~

h19 `@@ -161,2 +179,2 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/SKILL.md:179 at pin 2: | Worktree step fails or needs attention (`W-ORCA-LIST-FAILED`, `W-ORIGIN-BASE-MISSING`, `W-ORIGIN-BASE-STALE`, `W-WORKTREE-CREATE-FAILED`, `W-WORKTREE-AMBIGUOUS`, `W-WORKTREE-STALE`, `W-WORKTREE-COPY-FAILED`, `W-WORKER-SETTINGS-FAILED`, `W-FIRST-TAB-LEFT`) | Warning only: the claim `status` stays `success`; print the code with its remedy line from `refs/claim.md` (`W-FIRST-TAB-LEFT`: close the pl [cut at 400 of 426 chars]
src/superclaude/skills/sc-issue-protocol/SKILL.md:180 at pin 2: | Handoff step is `blocked`, fails, or carries a warning (`W-FIRST-TAB-LEFT`; the codes `W-LAUNCH-FAILED`, `W-LAUNCH-NOT-CCSESSION`, `W-ENFORCEMENT-ABSENT` and `W-L2-ABSENT` belong to the retired manual `launch` path) | Warning only: the claim `status` stays `success`; print the handoff result (`written`, `already` or `blocked`) and each warning with its remedy line from `refs/claim.md`; the claim [cut at 400 of 564 chars]
~~~~~

h20 `@@ -168,2 +186,2 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/SKILL.md:186 at pin 2: | `issue-worker-t1` spawn fails because `claude-gw-tier1b` is not served to this user | Retry the same job once with `issue-worker-t2` (T1 -> T2 fallback; `issue-judge-t1` retries as `issue-judge-t2`); the T2 file says `Handled by issue-worker-t2 (tier 2): tier1b is not available to this user.` (`Handled by issue-judge-t2 (tier 2): ...` for the judge) and the accuracy-check comment and `issue-summ [cut at 400 of 489 chars]
src/superclaude/skills/sc-issue-protocol/SKILL.md:187 at pin 2: | `issue-worker-t3`, `issue-worker-t2`, `issue-judge-t3` or `issue-judge-t2` spawn fails because its picker ID is not served, or the T2 fallback run is not served | STOP `E-TIER-UNAVAILABLE` naming the agent file and picker ID; no alias fallback |
~~~~~

h21 `@@ -178,0 +197,4 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/SKILL.md:197 at pin 2: | A Duplicate ruling and a stop (chosen, or nobody to answer) | STOP `E-DUPLICATE`; nothing is posted and no issue is created |
src/superclaude/skills/sc-issue-protocol/SKILL.md:198 at pin 2: | The chosen "comment on #<M> instead" | The related comment is posted or edited on #<M>, no issue is created, STOP `E-COMMENT-INSTEAD`; a comment that fails to post is STOP `E-POST-FAILED`; a comment that still holds secret-like text after one rewrite is not posted: STOP `E-COMMENT-SECRET` |
src/superclaude/skills/sc-issue-protocol/SKILL.md:199 at pin 2: | `scripts/validate_related_issues.py` exits non-zero on the saved judge reply, twice | STOP `E-RELATED-INVALID`: print the problem lines the script printed; `related-issues.md` is not used and nothing is posted |
src/superclaude/skills/sc-issue-protocol/SKILL.md:200 at pin 2: | A Blocked by or Blocks write is refused, not supported or not applied after create | Keep the issue; continue and list `not set: dependency <blocked-by or blocks> #<M>: <reason>` in the final output; the pair stays named in the body |
~~~~~

h22 `@@ -187 +209 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/SKILL.md:209 at pin 2: - After the comments, and unless `--pipeline none`, create or reuse the Orca worktree `issue-<N>` through `scripts/orca_worktree.py` and write one handoff for the coordinator through the `superclaude issue-pipeline` verbs; the coordinator, not the claim, starts the work agent at the chosen level; `--pipeline none` stops after the comments with no worktree.
~~~~~

h23 `@@ -191 +213 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/SKILL.md:213 at pin 2: - Run `/sc:implement`, `/task`, a commit, a push or `/sc:pr-submit` itself, or any step of `next-steps.md` (the work agent the coordinator starts may, at the level the user chose).
~~~~~

### src/superclaude/skills/sc-issue-protocol/refs/chains.md

pull requests of the commits that changed this path (from `moved-cited-paths.md`): #990 (merge 6cc2e8291): 581140c87, 0c222e7c2
hunks: 2

(a) hunks

- h1: `@@ -12,2 +12,2 @@` new text (first non-blank line): "| Feature, medium | `/model claude-gw-tier1b` | 1. `/sc:brainstorm "<topic> @<S>" --blind`<br>2. `/sc:design <brainstorm dir>/merged-requirements.md --type <architecture\|api\|component\|database> --f [cut at 200 of 722 chars]" (+1 more new lines, 12-13); replaces old lines 12-13 (first: "| Feature, medium | `/model claude-gw-tier1b` | 1. `/sc:brainstorm "<topic> @<S>" --blind`<br>2. `/sc:design <brainstorm [cut at 120 of 313 chars]")
- h2: `@@ -17,0 +18,2 @@` new text (first non-blank line): "Criteria carry rule. The rows are only a suggestion and `/sc:recommend` makes the final pick, so claim Wave 5 step 2 applies `--output` and the append to every `/sc:design` step of the final `next-ste [cut at 200 of 1064 chars]" (+1 more new lines, 18-19); pure addition

(b) blame map at pin 2 of the changed ranges

hunk | new line range at pin 2 | commit | pull request | merge SHA | merge date (UTC) | note
---|---|---|---|---|---|---
h1 | 12-13 | 581140c8 | #990 | 6cc2e8291258e25d6fce531a72137ee8a7b0002e | 2026-12-01T08:17:03Z | 
h2 | 18-18 | 0c222e7c | #990 | 6cc2e8291258e25d6fce531a72137ee8a7b0002e | 2026-12-01T08:17:03Z | 
h2 | 19-19 | 581140c8 | #990 | 6cc2e8291258e25d6fce531a72137ee8a7b0002e | 2026-12-01T08:17:03Z | 

(c) new text at pin 2

h1 `@@ -12,2 +12,2 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/refs/chains.md:12 at pin 2: | Feature, medium | `/model claude-gw-tier1b` | 1. `/sc:brainstorm "<topic> @<S>" --blind`<br>2. `/sc:design <brainstorm dir>/merged-requirements.md --type <architecture\|api\|component\|database> --format spec --output <brainstorm dir>/design-spec.md`<br>3. `uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/<N>/criteria.md --to < [cut at 400 of 722 chars]
src/superclaude/skills/sc-issue-protocol/refs/chains.md:13 at pin 2: | Feature, complex | `/model claude-gw-tier1b` | 1. `/sc:brainstorm "<topic> @<S>" --depth deep --research deep --codebase --blind`<br>2. `/sc:design <merged-requirements.md> --type <...> --format spec --output <brainstorm dir>/design-spec.md`<br>3. `uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/<N>/criteria.md --to <brainstor [cut at 400 of 709 chars]
~~~~~

h2 `@@ -17,0 +18,2 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/refs/chains.md:18 at pin 2: Criteria carry rule. The rows are only a suggestion and `/sc:recommend` makes the final pick, so claim Wave 5 step 2 applies `--output` and the append to every `/sc:design` step of the final `next-steps.md` chain, stage chains included, and the planning step after it reads `<design file>`. When the chain has no brainstorm step, the design file is `.dev/issues/<N>/design-spec.md`. The append replac [cut at 400 of 1064 chars]
src/superclaude/skills/sc-issue-protocol/refs/chains.md:19 at pin 2: 
~~~~~

### src/superclaude/skills/sc-issue-protocol/refs/claim.md

pull requests of the commits that changed this path (from `moved-cited-paths.md`): #966 (merge 2eba2d81f): 071559177; #968 (merge 54c4440c3): c19649a42, 8f4da1d36, 5efb7621b, 4dcecd0ad; #990 (merge 6cc2e8291): 581140c87, 510ee1f84, 96f9ae63a
hunks: 15

(a) hunks

- h1: `@@ -65,0 +66,2 @@` new text (first non-blank line): "Acceptance criteria handoff (orchestrator). After the worker returns, and after its one retry, run `uv run --no-project python "<skill base>/scripts/issue_criteria.py" extract --repo <R> --number <N>  [cut at 200 of 1287 chars]" (+1 more new lines, 66-67); pure addition
- h2: `@@ -81 +83 @@` new text (first non-blank line): "2. Write `<D>/next-steps.md` from `templates/next-steps.md`: the `/model` tier line first (simple -> `claude-gw-tier2`, medium and complex -> `claude-gw-tier1b`, with the note to use `claude-gw-tier2` [cut at 200 of 2566 chars]"; replaces old lines 81-81 (first: "2. Write `<D>/next-steps.md` from `templates/next-steps.md`: the `/model` tier line first (simple -> `claude-gw-tier2`,  [cut at 120 of 2072 chars]")
- h3: `@@ -102,0 +105,2 @@` new text (first non-blank line): "Coordinator handoff for `worktree` and `full`: from issue 949 the coordinator acts on these levels too, not only on `--pipeline none`. The claim starts no agent for them. It writes one durable handoff [cut at 200 of 880 chars]" (+1 more new lines, 105-106); pure addition
- h4: `@@ -119,0 +124 @@` new text (first non-blank line): "| `W-WORKER-SETTINGS-FAILED` | fix or remove the file named in the detail by hand, then restart that worker |"; pure addition
- h5: `@@ -122 +127,5 @@` new text (first non-blank line): "The worktree step also writes `<wt>/.claude/settings.local.json` with two keys, `promptSuggestionEnabled` set to `false` and `env.CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION` set to `"false"`, so the input b [cut at 200 of 667 chars]" (+4 more new lines, 127-131); replaces old lines 122-122 (first: "## Wave 8: launch (orchestrator, no worker)")
- h6: `@@ -124 +133 @@` new text (first non-blank line): "`superclaude issue-pipeline handoff-create <D> --issue <N> --repo <R> --stage <stage> --level <L> [--submit] --outcome ready --path <wt> --branch <branch> [--match-key <match_key>] --claim-started-at  [cut at 200 of 417 chars]"; replaces old lines 124-124 (first: "Runs only when `--pipeline` is not `none` and the Wave 7 `status` is `created` or `reused`. It is never attempted for a  [cut at 120 of 160 chars]")
- h7: `@@ -126 +135 @@` new text (first non-blank line): "`<L>` is the same level as in Wave 5 (`worktree` or `full`; `--submit` is passed with `full` and makes the stored level `full-submit`). Take the facts from the Wave 7 JSON: `path` is `--path`, `branch [cut at 200 of 663 chars]"; replaces old lines 126-126 (first: "`uv run --no-project python "<skill base>/scripts/orca_worktree.py" launch --number <N> --source <D> --level <L> [--subm [cut at 120 of 124 chars]")
- h8: `@@ -128 +137 @@` new text (first non-blank line): "`--claim-terminal` and `--claim-session` are passed only when the claim obtained its own handle from a source Orca names for that very terminal, never from a filter over a terminal list: the claim and [cut at 200 of 436 chars]"; replaces old lines 128-128 (first: "`<L>` is the same level as in Wave 5.")
- h9: `@@ -130 +139,5 @@` new text (first non-blank line): "When Wave 7 `status` is `failed`, write the handoff anyway with `--outcome failed --reason <the Wave 7 warning code in lower case, for example w-worktree-create-failed>` and `--worktree-status none`,  [cut at 200 of 361 chars]" (+4 more new lines, 139-143); replaces old lines 130-130 (first: "Read the one JSON object it prints: `status` (`launched`, `already_launched` or `failed`), `warning`, `detail`, `termina [cut at 120 of 3997 chars]")
- h10: `@@ -134 +147 @@` new text (first non-blank line): "| `W-LAUNCH-FAILED` | re-run the manual launch; the hand command is printed for reference (an agent started by hand is not governed by the hook) |"; replaces old lines 134-134 (first: "| `W-LAUNCH-FAILED` | re-run the claim; the hand command is printed for reference (an agent started by hand is not gover [cut at 120 of 367 chars]")
- h11: `@@ -136,4 +149,2 @@` new text (first non-blank line): "| `W-ENFORCEMENT-ABSENT` | the manual launch was refused and no agent was started; fix each condition the `detail` names (most are fixed by running `superclaude install`; a stale installed guard or re [cut at 200 of 268 chars]" (+1 more new lines, 149-150); replaces old lines 136-139 (first: "| `W-ENFORCEMENT-ABSENT` | the launch was refused and no agent was started; fix each condition the `detail` names (most  [cut at 120 of 270 chars]")
- h12: `@@ -141 +152 @@` new text (first non-blank line): "When a handoff for the issue is already open and the stage is `implement` (a re-armed claim), create no new handoff and write the file `continue.md` with the one line `continue: implement` into the wo [cut at 200 of 427 chars]"; replaces old lines 141-141 (first: "`W-L2-ABSENT` is added to a `launched` result whenever the L2 line is not `owned`; its `detail` names the L2 state's rea [cut at 120 of 393 chars]")
- h13: `@@ -143 +154 @@` new text (first non-blank line): "Ship gate: open. OB-H1 item 1 (parent `session_id` in subagent payloads), OB-H1 item 5 (self-started turns wrapped), OB-H2, OB-H3 (runs W, F and FS) and OB-CTX ran and passed on 2026-11-25, and the wa [cut at 200 of 2277 chars]"; replaces old lines 143-143 (first: "Ship gate: open. OB-H1 item 1 (parent `session_id` in subagent payloads), OB-H1 item 5 (self-started turns wrapped), OB- [cut at 120 of 1230 chars]")
- h14: `@@ -151,4 +162,5 @@` new text (first non-blank line): "3. The handoff result:" (+4 more new lines, 162-166); replaces old lines 151-154 (first: "3. The launch result:")
- h15: `@@ -156 +168 @@` new text (first non-blank line): "4. Every warning, the worktree one first (print the Wave 7 `warning` as `worktree_warning: <code>`, so an unattended run shows it): the code, its `detail`, and its remedy line from the worktree table  [cut at 200 of 835 chars]"; replaces old lines 156-156 (first: "4. Every warning, the worktree one first (print the Wave 7 `warning` as `worktree_warning: <code>`, so an unattended run [cut at 120 of 583 chars]")

(b) blame map at pin 2 of the changed ranges

hunk | new line range at pin 2 | commit | pull request | merge SHA | merge date (UTC) | note
---|---|---|---|---|---|---
h1 | 66-66 | 96f9ae63 | #990 | 6cc2e8291258e25d6fce531a72137ee8a7b0002e | 2026-12-01T08:17:03Z | 
h1 | 67-67 | 581140c8 | #990 | 6cc2e8291258e25d6fce531a72137ee8a7b0002e | 2026-12-01T08:17:03Z | 
h2 | 83-83 | 581140c8 | #990 | 6cc2e8291258e25d6fce531a72137ee8a7b0002e | 2026-12-01T08:17:03Z | 
h3 | 105-106 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h4 | 124-124 | 07155917 | #966 | 2eba2d81fabbfcc8e437470500e4b21cbb446237 | 2026-12-01T04:01:56Z | 
h5 | 127-128 | 07155917 | #966 | 2eba2d81fabbfcc8e437470500e4b21cbb446237 | 2026-12-01T04:01:56Z | 
h5 | 129-131 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h6 | 133-133 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h7 | 135-135 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h8 | 137-137 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h9 | 139-139 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h9 | 140-140 | 0097879a | none between the pins | n/a | n/a | commit is an ancestor of pin 1 (0097879a6 2026-11-18 feat(issue): pick the default --claim pipeline level from the issue (#636)); the line text existed before pin 1 and the diff matched it at a different place, so no pull request after pin 1 is credited for these lines
h9 | 141-143 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h10 | 147-147 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h11 | 149-150 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h12 | 152-152 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h13 | 154-154 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h14 | 162-162 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h14 | 163-163 | 4dcecd0a | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h14 | 164-166 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h15 | 168-168 | 510ee1f8 | #990 | 6cc2e8291258e25d6fce531a72137ee8a7b0002e | 2026-12-01T08:17:03Z | 

(c) new text at pin 2

h1 `@@ -65,0 +66,2 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/refs/claim.md:66 at pin 2: Acceptance criteria handoff (orchestrator). After the worker returns, and after its one retry, run `uv run --no-project python "<skill base>/scripts/issue_criteria.py" extract --repo <R> --number <N> --out "<D>/criteria.md"` and then `uv run --no-project python "<skill base>/scripts/issue_criteria.py" append --criteria "<D>/criteria.md" --to "<D>/issue-summary.md"`. The script reads the issue body [cut at 400 of 1287 chars]
src/superclaude/skills/sc-issue-protocol/refs/claim.md:67 at pin 2: 
~~~~~

h2 `@@ -81 +83 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/refs/claim.md:83 at pin 2: 2. Write `<D>/next-steps.md` from `templates/next-steps.md`: the `/model` tier line first (simple -> `claude-gw-tier2`, medium and complex -> `claude-gw-tier1b`, with the note to use `claude-gw-tier2` when `claude-gw-tier1b` is not in the user's `/model` list, default D6), then the commands in order with their flags and the inputs each needs (`@.dev/issues/<N>/issue-summary.md`), the effort estima [cut at 400 of 2566 chars]
~~~~~

h3 `@@ -102,0 +105,2 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/refs/claim.md:105 at pin 2: Coordinator handoff for `worktree` and `full`: from issue 949 the coordinator acts on these levels too, not only on `--pipeline none`. The claim starts no agent for them. It writes one durable handoff record (Wave 8) and ends. The project's primary coordinator then reads the record with `superclaude issue-pipeline handoff-show`, checks the three input files against their stored hashes, reserves th [cut at 400 of 880 chars]
src/superclaude/skills/sc-issue-protocol/refs/claim.md:106 at pin 2: 
~~~~~

h4 `@@ -119,0 +124 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/refs/claim.md:124 at pin 2: | `W-WORKER-SETTINGS-FAILED` | fix or remove the file named in the detail by hand, then restart that worker |
~~~~~

h5 `@@ -122 +127,5 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/refs/claim.md:127 at pin 2: The worktree step also writes `<wt>/.claude/settings.local.json` with two keys, `promptSuggestionEnabled` set to `false` and `env.CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION` set to `"false"`, so the input box of the worker started there is intended to show no grey suggestion text. An existing file is merged and never overwritten: every other key keeps its value. An invalid or unsafe existing file (not J [cut at 400 of 667 chars]
src/superclaude/skills/sc-issue-protocol/refs/claim.md:128 at pin 2: 
src/superclaude/skills/sc-issue-protocol/refs/claim.md:129 at pin 2: ## Wave 8: handoff (orchestrator, no worker)
src/superclaude/skills/sc-issue-protocol/refs/claim.md:130 at pin 2: 
src/superclaude/skills/sc-issue-protocol/refs/claim.md:131 at pin 2: Runs only when `--pipeline` is not `none`. It never starts an agent: the claim runs no `launch`, no Orca agent start and no `pending`. It writes the handoff record of the worktree for the coordinator and ends the turn.
~~~~~

h6 `@@ -124 +133 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/refs/claim.md:133 at pin 2: `superclaude issue-pipeline handoff-create <D> --issue <N> --repo <R> --stage <stage> --level <L> [--submit] --outcome ready --path <wt> --branch <branch> [--match-key <match_key>] --claim-started-at <UTC time of Wave 0> --first-tab <closed|left|unknown> --worktree-status <created|reused> [--warning <code>]... --launch-prompt <D>/launch-prompt.md --next-steps <D>/next-steps.md --issue-summary <D>/ [cut at 400 of 417 chars]
~~~~~

h7 `@@ -126 +135 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/refs/claim.md:135 at pin 2: `<L>` is the same level as in Wave 5 (`worktree` or `full`; `--submit` is passed with `full` and makes the stored level `full-submit`). Take the facts from the Wave 7 JSON: `path` is `--path`, `branch` is `--branch`, `match_key` is `--match-key` (omit the flag when Wave 7 returned none, as for a newly created worktree), `status` is `--worktree-status`, each warning of Wave 7 such as `W-FIRST-TAB-L [cut at 400 of 663 chars]
~~~~~

h8 `@@ -128 +137 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/refs/claim.md:137 at pin 2: `--claim-terminal` and `--claim-session` are passed only when the claim obtained its own handle from a source Orca names for that very terminal, never from a filter over a terminal list: the claim and the coordinator share one worktree, so a filter could select the coordinator's own terminal. Otherwise omit both; the coordinator then records the claim terminal closure as `blocked` with reason `cla [cut at 400 of 436 chars]
~~~~~

h9 `@@ -130 +139,5 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/refs/claim.md:139 at pin 2: When Wave 7 `status` is `failed`, write the handoff anyway with `--outcome failed --reason <the Wave 7 warning code in lower case, for example w-worktree-create-failed>` and `--worktree-status none`, and leave out `--path`, `--branch` and `--match-key`. A failed or blocked handoff never starts an agent; a person settles it. The claim `status` stays `success`.
src/superclaude/skills/sc-issue-protocol/refs/claim.md:140 at pin 2: 
src/superclaude/skills/sc-issue-protocol/refs/claim.md:141 at pin 2: Read the one JSON object it prints: `status` (`written`, `already` or `blocked`; a closed refusal prints `refused:<reason>` and exits 1, and a held lock prints `lock-held, retry` and exits 75, which is run again once), `state`, `revision`, `reason` and `handoff_id`. `already` means an identical handoff exists and was left unchanged. `blocked` with reason `handoff-open` means an earlier handoff of  [cut at 400 of 769 chars]
src/superclaude/skills/sc-issue-protocol/refs/claim.md:142 at pin 2: 
src/superclaude/skills/sc-issue-protocol/refs/claim.md:143 at pin 2: The `launch` subcommand of `orca_worktree.py` is a retired manual path. The claim does not run it; a person may still run it by hand, and it writes `<D>/launch-result.json` (the legacy file, with the JSON of a `launched` or a `failed` result) and a `launch` entry in `<D>/worktree.json`. A `launched` result of that manual path also carries `release` (a person runs `rm` in their own terminal on `ses [cut at 400 of 700 chars]
~~~~~

h10 `@@ -134 +147 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/refs/claim.md:147 at pin 2: | `W-LAUNCH-FAILED` | re-run the manual launch; the hand command is printed for reference (an agent started by hand is not governed by the hook) |
~~~~~

h11 `@@ -136,4 +149,2 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/refs/claim.md:149 at pin 2: | `W-ENFORCEMENT-ABSENT` | the manual launch was refused and no agent was started; fix each condition the `detail` names (most are fixed by running `superclaude install`; a stale installed guard or registration needs `superclaude install --force`), then launch again |
src/superclaude/skills/sc-issue-protocol/refs/claim.md:150 at pin 2: | `W-L2-ABSENT` | the L2 pre-push hook is not in effect for this worktree, so the limits are enforced by the L1 guard only |
~~~~~

h12 `@@ -141 +152 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/refs/claim.md:152 at pin 2: When a handoff for the issue is already open and the stage is `implement` (a re-armed claim), create no new handoff and write the file `continue.md` with the one line `continue: implement` into the worktree copy of the issue folder that Wave 7 made, `<wt>/.dev/issues/<N>/continue.md` (`<wt>` is the `path` Wave 7 printed), never into the claim checkout folder `<D>`. The coordinator reads `continue. [cut at 400 of 427 chars]
~~~~~

h13 `@@ -143 +154 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/refs/claim.md:154 at pin 2: Ship gate: open. OB-H1 item 1 (parent `session_id` in subagent payloads), OB-H1 item 5 (self-started turns wrapped), OB-H2, OB-H3 (runs W, F and FS) and OB-CTX ran and passed on 2026-11-25, and the watcher's constant `GOVERNED_LEVELS_ALLOWED` is `True`: one boolean for all levels, so a governed claim (`--pipeline worktree` or `full`) may be used on a real issue. Still NOT observed: the `worker-sta [cut at 400 of 2277 chars]
~~~~~

h14 `@@ -151,4 +162,5 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/refs/claim.md:162 at pin 2: 3. The handoff result:
src/superclaude/skills/sc-issue-protocol/refs/claim.md:163 at pin 2:    - `written`: "Handoff written for <wt> (level <L>[, submit]); the coordinator starts the agent." Add, for a claim the issue watcher did not make (no watcher `claimed` entry exists, so the coordinator never adopts it): "No coordinator will start this agent; run the `launch` subcommand of `orca_worktree.py` by hand (`launch --number <N> --source <D> --level <L>`, only for level `worktree` or `ful [cut at 400 of 1187 chars]
src/superclaude/skills/sc-issue-protocol/refs/claim.md:164 at pin 2:    - `already`: "handoff already written" plus its `state`. In place of the Wave 5 `Level:` line print `Level: <stored level> (stored)`, read from `superclaude issue-pipeline handoff-show <D> --issue <N>`; the stored level wins over the level picked in Wave 5.
src/superclaude/skills/sc-issue-protocol/refs/claim.md:165 at pin 2:    - `blocked`: "handoff not written: an earlier handoff of this issue is still open" plus its `reason`; print the stored `Level:` line as for `already`.
src/superclaude/skills/sc-issue-protocol/refs/claim.md:166 at pin 2:    - Failed worktree (Wave 7 `status` `failed`) or a handoff written with `outcome` `failed`: print no `Level:` line; the handoff result and the warnings below name the failure, and no agent is started.
~~~~~

h15 `@@ -156 +168 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/refs/claim.md:168 at pin 2: 4. Every warning, the worktree one first (print the Wave 7 `warning` as `worktree_warning: <code>`, so an unattended run shows it): the code, its `detail`, and its remedy line from the worktree table above, then each warning stored in the handoff (such as `W-FIRST-TAB-LEFT`). The launch codes of the retired manual path are not printed: the claim launches no agent. Only when a person ran that manua [cut at 400 of 835 chars]
~~~~~

### src/superclaude/skills/sc-issue-protocol/refs/labels.md

pull requests of the commits that changed this path (from `moved-cited-paths.md`): #967 (merge 758198437): 6131cce2d
hunks: 2

(a) hunks

- h1: `@@ -55,0 +56,6 @@` new text (first non-blank line): "not set: dependency <blocked-by | blocks> #<M>: <write failed (<error>) | not applied after create | not supported>" (+5 more new lines, 56-61); pure addition
- h2: `@@ -57,0 +64,2 @@` new text (first non-blank line): "In the `dependency recorded` line #<A> is the blocked issue and #<B> the blocking one: for a Blocked by pair #<A> is the new issue, for a Blocks pair #<A> is the existing issue." (+1 more new lines, 64-65); pure addition

(b) blame map at pin 2 of the changed ranges

hunk | new line range at pin 2 | commit | pull request | merge SHA | merge date (UTC) | note
---|---|---|---|---|---|---
h1 | 56-61 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h2 | 64-65 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 

(c) new text at pin 2

h1 `@@ -55,0 +56,6 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/refs/labels.md:56 at pin 2: not set: dependency <blocked-by | blocks> #<M>: <write failed (<error>) | not applied after create | not supported>
src/superclaude/skills/sc-issue-protocol/refs/labels.md:57 at pin 2: related: #<M> (<Duplicate | Overlap | Related | Blocked by | Blocks>)
src/superclaude/skills/sc-issue-protocol/refs/labels.md:58 at pin 2: dependency recorded: #<A> blocked by #<B>
src/superclaude/skills/sc-issue-protocol/refs/labels.md:59 at pin 2: now blocks claiming #<M>
src/superclaude/skills/sc-issue-protocol/refs/labels.md:60 at pin 2: unjudged: #<M>
src/superclaude/skills/sc-issue-protocol/refs/labels.md:61 at pin 2: check did not run: <reason>
~~~~~

h2 `@@ -57,0 +64,2 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/refs/labels.md:64 at pin 2: In the `dependency recorded` line #<A> is the blocked issue and #<B> the blocking one: for a Blocked by pair #<A> is the new issue, for a Blocks pair #<A> is the existing issue.
src/superclaude/skills/sc-issue-protocol/refs/labels.md:65 at pin 2: 
~~~~~

### src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py

pull requests of the commits that changed this path (from `moved-cited-paths.md`): #966 (merge 2eba2d81f): 071559177, c85afbe70; #968 (merge 54c4440c3): c19649a42, 548505c74, 8f4da1d36
hunks: 13

(a) hunks

- h1: `@@ -32 +32,3 @@` new text (first non-blank line): "``git -C <wt> ls-files .dev/issues/<N>``, ``git -C <wt> ls-files --" (+2 more new lines, 32-34); replaces old lines 32-32 (first: "``git -C <wt> ls-files .dev/issues/<N>``. Only Orca makes the worktree; this")
- h2: `@@ -40 +42,3 @@` new text (first non-blank line): "changes ``status``, and a reused worktree gets no ``terminal`` call. The step also" (+2 more new lines, 42-44); replaces old lines 40-40 (first: "changes ``status``, and a reused worktree gets no ``terminal`` call.")
- h3: `@@ -183 +187 @@` new text (first non-blank line): "def atomic_write_text(path: Path, text: str, mode: int = 0o644) -> None:"; replaces old lines 183-183 (first: "def atomic_write_text(path: Path, text: str) -> None:")
- h4: `@@ -189 +193,2 @@` new text (first non-blank line): "    final name is replaced, never written through. ``mode`` is set on the temp" (+1 more new lines, 193-194); replaces old lines 189-189 (first: "    final name is replaced, never written through.")
- h5: `@@ -197 +202 @@` new text (first non-blank line): "        os.chmod(tmp_name, mode)"; replaces old lines 197-197 (first: "        os.chmod(tmp_name, 0o644)")
- h6: `@@ -236,0 +242 @@` new text (first non-blank line): "    "W-WORKER-SETTINGS-FAILED","; pure addition
- h7: `@@ -478,0 +485,2 @@` new text (first non-blank line): "            if rel.parts[0] == "handoff" and len(rel.parts) > 1:" (+1 more new lines, 485-486); pure addition
- h8: `@@ -537,0 +546,78 @@` new text (first non-blank line): "SETTINGS_REL = (".claude", "settings.local.json")" (+77 more new lines, 546-623); pure addition
- h9: `@@ -570,0 +657,3 @@` new text (first non-blank line): "    settings_state, settings_why = prepare_worker_settings(wt)" (+2 more new lines, 657-659); pure addition
- h10: `@@ -1738,0 +1828,80 @@` new text (first non-blank line): "def check_enforcement(" (+79 more new lines, 1828-1907); pure addition
- h11: `@@ -1775,22 +1944,5 @@` new text (first non-blank line): "    # enforcement helper next, and only then publish_pending, so a refusal leaves" (+4 more new lines, 1944-1948); replaces old lines 1775-1796 (first: "    # IR-4 preflight next, and only then publish_pending, so a refusal leaves no")
- h12: `@@ -1799,9 +1950,0 @@` deleted lines 1799-1807:     # Source §3.2 steps 4-6, before publish_pending: claim the L2 hook (its (+8 more deleted lines)
- h13: `@@ -1943,0 +2087,10 @@` new text (first non-blank line): "    en = sub.add_parser(" (+9 more new lines, 2087-2096); pure addition

(b) blame map at pin 2 of the changed ranges

hunk | new line range at pin 2 | commit | pull request | merge SHA | merge date (UTC) | note
---|---|---|---|---|---|---
h1 | 32-34 | 07155917 | #966 | 2eba2d81fabbfcc8e437470500e4b21cbb446237 | 2026-12-01T04:01:56Z | 
h2 | 42-44 | 07155917 | #966 | 2eba2d81fabbfcc8e437470500e4b21cbb446237 | 2026-12-01T04:01:56Z | 
h3 | 187-187 | 07155917 | #966 | 2eba2d81fabbfcc8e437470500e4b21cbb446237 | 2026-12-01T04:01:56Z | 
h4 | 193-194 | 07155917 | #966 | 2eba2d81fabbfcc8e437470500e4b21cbb446237 | 2026-12-01T04:01:56Z | 
h5 | 202-202 | 07155917 | #966 | 2eba2d81fabbfcc8e437470500e4b21cbb446237 | 2026-12-01T04:01:56Z | 
h6 | 242-242 | 07155917 | #966 | 2eba2d81fabbfcc8e437470500e4b21cbb446237 | 2026-12-01T04:01:56Z | 
h7 | 485-486 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h8 | 546-549 | 07155917 | #966 | 2eba2d81fabbfcc8e437470500e4b21cbb446237 | 2026-12-01T04:01:56Z | 
h8 | 550-554 | c85afbe7 | #966 | 2eba2d81fabbfcc8e437470500e4b21cbb446237 | 2026-12-01T04:01:56Z | 
h8 | 555-577 | 07155917 | #966 | 2eba2d81fabbfcc8e437470500e4b21cbb446237 | 2026-12-01T04:01:56Z | 
h8 | 578-578 | c85afbe7 | #966 | 2eba2d81fabbfcc8e437470500e4b21cbb446237 | 2026-12-01T04:01:56Z | 
h8 | 579-587 | 07155917 | #966 | 2eba2d81fabbfcc8e437470500e4b21cbb446237 | 2026-12-01T04:01:56Z | 
h8 | 588-592 | c85afbe7 | #966 | 2eba2d81fabbfcc8e437470500e4b21cbb446237 | 2026-12-01T04:01:56Z | 
h8 | 593-599 | 07155917 | #966 | 2eba2d81fabbfcc8e437470500e4b21cbb446237 | 2026-12-01T04:01:56Z | 
h8 | 600-603 | c85afbe7 | #966 | 2eba2d81fabbfcc8e437470500e4b21cbb446237 | 2026-12-01T04:01:56Z | 
h8 | 604-623 | 07155917 | #966 | 2eba2d81fabbfcc8e437470500e4b21cbb446237 | 2026-12-01T04:01:56Z | 
h9 | 657-659 | 07155917 | #966 | 2eba2d81fabbfcc8e437470500e4b21cbb446237 | 2026-12-01T04:01:56Z | 
h10 | 1828-1881 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h10 | 1882-1892 | 548505c7 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h10 | 1893-1907 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h11 | 1944-1948 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h12 | none (pure deletion after line 1950) | n/a | n/a | n/a | n/a | no line at pin 2 carries the deletion, so blame cannot credit it; pickaxe candidate, not blame (`git log -S<first deleted line longer than 20 characters> <pin 1>..<pin 2> -- <path>`, 1 commit(s)): c19649a4 in #968 (merge 54c4440c3ca0e366cc80448e38c91cb04aae0d74, 2026-12-01T07:18:11Z)
h13 | 2087-2096 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 

(c) new text at pin 2

h1 `@@ -32 +32,3 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:32 at pin 2: ``git -C <wt> ls-files .dev/issues/<N>``, ``git -C <wt> ls-files --
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:33 at pin 2: .claude/settings.local.json`` and ``git -C <wt> rev-parse`` (the worker settings
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:34 at pin 2: check). Only Orca makes the worktree; this
~~~~~

h2 `@@ -40 +42,3 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:42 at pin 2: changes ``status``, and a reused worktree gets no ``terminal`` call. The step also
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:43 at pin 2: writes the worker-only ``.claude/settings.local.json`` (prompt suggestions off)
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:44 at pin 2: into the worktree; a refusal is the non-fatal warning ``W-WORKER-SETTINGS-FAILED``.
~~~~~

h3 `@@ -183 +187 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:187 at pin 2: def atomic_write_text(path: Path, text: str, mode: int = 0o644) -> None:
~~~~~

h4 `@@ -189 +193,2 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:193 at pin 2:     final name is replaced, never written through. ``mode`` is set on the temp
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:194 at pin 2:     file before the rename, so the new file is never visible at a wider mode.
~~~~~

h5 `@@ -197 +202 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:202 at pin 2:         os.chmod(tmp_name, mode)
~~~~~

h6 `@@ -236,0 +242 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:242 at pin 2:     "W-WORKER-SETTINGS-FAILED",
~~~~~

h7 `@@ -478,0 +485,2 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:485 at pin 2:             if rel.parts[0] == "handoff" and len(rel.parts) > 1:
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:486 at pin 2:                 continue
~~~~~

h8 `@@ -537,0 +546,78 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:546 at pin 2: SETTINGS_REL = (".claude", "settings.local.json")
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:547 at pin 2: SUGGESTION_ENV = "CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION"
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:548 at pin 2: 
... [72 more lines, 549-620, not quoted; hunk has 78 new lines]
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:621 at pin 2:         return "refused", f"{target}: {exc}"
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:622 at pin 2: 
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:623 at pin 2: 
~~~~~

h9 `@@ -570,0 +657,3 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:657 at pin 2:     settings_state, settings_why = prepare_worker_settings(wt)
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:658 at pin 2:     if settings_state == "refused":
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:659 at pin 2:         out.note("W-WORKER-SETTINGS-FAILED", settings_why)
~~~~~

h10 `@@ -1738,0 +1828,80 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1828 at pin 2: def check_enforcement(
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1829 at pin 2:     wt: str,
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1830 at pin 2: ) -> tuple[dict | None, tuple[str, str], list[tuple[str, str]]]:
... [74 more lines, 1831-1904, not quoted; hunk has 80 new lines]
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1905 at pin 2:     )
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1906 at pin 2: 
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1907 at pin 2: 
~~~~~

h11 `@@ -1775,22 +1944,5 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1944 at pin 2:     # enforcement helper next, and only then publish_pending, so a refusal leaves
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1945 at pin 2:     # no launch record and starts no agent.
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1946 at pin 2:     refused, (l2, l2_reason), l2_notes = check_enforcement(wt)
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1947 at pin 2:     if refused:
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1948 at pin 2:         return finish(refused)
~~~~~

h12 `@@ -1799,9 +1950,0 @@`:
no new text (pure deletion); the removed old text is quoted in the hunk list above only as its first 120 characters

h13 `@@ -1943,0 +2087,10 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:2087 at pin 2:     en = sub.add_parser(
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:2088 at pin 2:         "enforce",
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:2089 at pin 2:         help="check the launch-level guard for the issue worktree; start no agent",
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:2090 at pin 2:     )
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:2091 at pin 2:     en.add_argument("--number", required=True, type=issue_number)
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:2092 at pin 2:     en.add_argument("--source", required=True)
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:2093 at pin 2:     en.add_argument(
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:2094 at pin 2:         "--level", required=True, choices=["worktree", "full", "full-submit"]
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:2095 at pin 2:     )
src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:2096 at pin 2:     en.set_defaults(func=cmd_enforce)
~~~~~

### src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md

pull requests of the commits that changed this path (from `moved-cited-paths.md`): #990 (merge 6cc2e8291): 96f9ae63a, 773658fe4, b92a98f24
hunks: 1

(a) hunks

- h1: `@@ -16 +16 @@` new text (first non-blank line): "Run each step of `next-steps.md`, in order. A step that is a slash command is run by invoking its command through the Skill tool in this session. Never read a command file and carry it out by hand, an [cut at 200 of 1121 chars]"; replaces old lines 16-16 (first: "Run each step of `next-steps.md`, in order, by invoking its command through the Skill tool in this session. Never read a [cut at 120 of 199 chars]")

(b) blame map at pin 2 of the changed ranges

hunk | new line range at pin 2 | commit | pull request | merge SHA | merge date (UTC) | note
---|---|---|---|---|---|---
h1 | 16-16 | b92a98f2 | #990 | 6cc2e8291258e25d6fce531a72137ee8a7b0002e | 2026-12-01T08:17:03Z | 

(c) new text at pin 2

h1 `@@ -16 +16 @@`:
~~~~~
src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:16 at pin 2: Run each step of `next-steps.md`, in order. A step that is a slash command is run by invoking its command through the Skill tool in this session. Never read a command file and carry it out by hand, and never run a step inside a subagent. The one shell step you may run is the criteria `append` of a design chain, and only in this exact form: `uv run --no-project python <script> append --criteria .de [cut at 400 of 1121 chars]
~~~~~

### tests/hooks/test_launch_level_guard_worker.py

pull requests of the commits that changed this path (from `moved-cited-paths.md`): #968 (merge 54c4440c3): c19649a42
hunks: 2

(a) hunks

- h1: `@@ -368,0 +369,30 @@` new text (first non-blank line): "@pytest.mark.parametrize("level", ["full", "full-submit"])" (+29 more new lines, 369-398); pure addition
- h2: `@@ -472,0 +503,31 @@` new text (first non-blank line): "@pytest.mark.parametrize(" (+30 more new lines, 503-533); pure addition

(b) blame map at pin 2 of the changed ranges

hunk | new line range at pin 2 | commit | pull request | merge SHA | merge date (UTC) | note
---|---|---|---|---|---|---
h1 | 369-398 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h2 | 503-533 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 

(c) new text at pin 2

h1 `@@ -368,0 +369,30 @@`:
~~~~~
tests/hooks/test_launch_level_guard_worker.py:369 at pin 2: @pytest.mark.parametrize("level", ["full", "full-submit"])
tests/hooks/test_launch_level_guard_worker.py:370 at pin 2: def test_a_governed_implement_brief_binds_the_worker_at_the_pending_level(
tests/hooks/test_launch_level_guard_worker.py:371 at pin 2:     tmp_path, level
... [24 more lines, 372-395, not quoted; hunk has 30 new lines]
tests/hooks/test_launch_level_guard_worker.py:396 at pin 2:     _assert_bound(tmp_path, SID, level)
tests/hooks/test_launch_level_guard_worker.py:397 at pin 2: 
tests/hooks/test_launch_level_guard_worker.py:398 at pin 2: 
~~~~~

h2 `@@ -472,0 +503,31 @@`:
~~~~~
tests/hooks/test_launch_level_guard_worker.py:503 at pin 2: 
tests/hooks/test_launch_level_guard_worker.py:504 at pin 2: 
tests/hooks/test_launch_level_guard_worker.py:505 at pin 2: @pytest.mark.parametrize(
... [25 more lines, 506-530, not quoted; hunk has 31 new lines]
tests/hooks/test_launch_level_guard_worker.py:531 at pin 2: def test_an_unbound_session_may_run_handoff_create(tmp_path):
tests/hooks/test_launch_level_guard_worker.py:532 at pin 2:     command = "superclaude issue-pipeline handoff-create .dev/issues/12/handoff"
tests/hooks/test_launch_level_guard_worker.py:533 at pin 2:     assert _allowed(_run(_bash(command), tmp_path))
~~~~~

### tests/issue_pipeline/test_brief.py

pull requests of the commits that changed this path (from `moved-cited-paths.md`): #968 (merge 54c4440c3): c19649a42
hunks: 3

(a) hunks

- h1: `@@ -228,2 +228,3 @@` new text (first non-blank line): "def test_the_brief_has_a_level_argument_that_defaults_to_none_and_no_level_placeholder() -> (" (+2 more new lines, 228-230); replaces old lines 228-229 (first: "def test_the_brief_has_no_level_slot() -> None:")
- h2: `@@ -232,6 +233,3 @@` new text (first non-blank line): "    params = inspect.signature(brief.build).parameters" (+2 more new lines, 233-235); replaces old lines 232-237 (first: "    assert list(inspect.signature(brief.build).parameters) == [")
- h3: `@@ -241,0 +240,62 @@` new text (first non-blank line): "GOVERNED_LEVELS = ("worktree", "full", "full-submit")" (+61 more new lines, 240-301); pure addition

(b) blame map at pin 2 of the changed ranges

hunk | new line range at pin 2 | commit | pull request | merge SHA | merge date (UTC) | note
---|---|---|---|---|---|---
h1 | 228-230 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h2 | 233-235 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h3 | 240-301 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 

(c) new text at pin 2

h1 `@@ -228,2 +228,3 @@`:
~~~~~
tests/issue_pipeline/test_brief.py:228 at pin 2: def test_the_brief_has_a_level_argument_that_defaults_to_none_and_no_level_placeholder() -> (
tests/issue_pipeline/test_brief.py:229 at pin 2:     None
tests/issue_pipeline/test_brief.py:230 at pin 2: ):
~~~~~

h2 `@@ -232,6 +233,3 @@`:
~~~~~
tests/issue_pipeline/test_brief.py:233 at pin 2:     params = inspect.signature(brief.build).parameters
tests/issue_pipeline/test_brief.py:234 at pin 2:     assert list(params) == ["issue", "stage", "route", "nonce", "level"]
tests/issue_pipeline/test_brief.py:235 at pin 2:     assert params["level"].default == "none"
~~~~~

h3 `@@ -241,0 +240,62 @@`:
~~~~~
tests/issue_pipeline/test_brief.py:240 at pin 2: GOVERNED_LEVELS = ("worktree", "full", "full-submit")
tests/issue_pipeline/test_brief.py:241 at pin 2: LAUNCH_PATH = ".dev/issues/452/launch-prompt.md"
tests/issue_pipeline/test_brief.py:242 at pin 2: 
... [56 more lines, 243-298, not quoted; hunk has 62 new lines]
tests/issue_pipeline/test_brief.py:299 at pin 2:     assert err.value.reason == "bad-stage"
tests/issue_pipeline/test_brief.py:300 at pin 2: 
tests/issue_pipeline/test_brief.py:301 at pin 2: 
~~~~~

### tests/skills/test_issue_orca_worktree.py

pull requests of the commits that changed this path (from `moved-cited-paths.md`): #966 (merge 2eba2d81f): 071559177, c85afbe70; #968 (merge 54c4440c3): c19649a42, 548505c74, 8f4da1d36
hunks: 3

(a) hunks

- h1: `@@ -833,0 +834,23 @@` new text (first non-blank line): "def test_handoff_folder_is_never_copied_into_the_worktree(" (+22 more new lines, 834-856); pure addition
- h2: `@@ -1994,0 +2018,82 @@` new text (first non-blank line): "# --- enforce: the shared enforcement block without a launch ------------------" (+81 more new lines, 2018-2099); pure addition
- h3: `@@ -2643,0 +2749,409 @@` new text (first non-blank line): "# --- worker settings (issue 942) -----------------------------------------------" (+408 more new lines, 2749-3157); pure addition

(b) blame map at pin 2 of the changed ranges

hunk | new line range at pin 2 | commit | pull request | merge SHA | merge date (UTC) | note
---|---|---|---|---|---|---
h1 | 834-856 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h2 | 2018-2077 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h2 | 2078-2092 | 548505c7 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h2 | 2093-2099 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h3 | 2749-2884 | 07155917 | #966 | 2eba2d81fabbfcc8e437470500e4b21cbb446237 | 2026-12-01T04:01:56Z | 
h3 | 2885-2897 | c85afbe7 | #966 | 2eba2d81fabbfcc8e437470500e4b21cbb446237 | 2026-12-01T04:01:56Z | 
h3 | 2898-2977 | 07155917 | #966 | 2eba2d81fabbfcc8e437470500e4b21cbb446237 | 2026-12-01T04:01:56Z | 
h3 | 2978-2994 | c85afbe7 | #966 | 2eba2d81fabbfcc8e437470500e4b21cbb446237 | 2026-12-01T04:01:56Z | 
h3 | 2995-3157 | 07155917 | #966 | 2eba2d81fabbfcc8e437470500e4b21cbb446237 | 2026-12-01T04:01:56Z | 

(c) new text at pin 2

h1 `@@ -833,0 +834,23 @@`:
~~~~~
tests/skills/test_issue_orca_worktree.py:834 at pin 2: def test_handoff_folder_is_never_copied_into_the_worktree(
tests/skills/test_issue_orca_worktree.py:835 at pin 2:     fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
tests/skills/test_issue_orca_worktree.py:836 at pin 2: ) -> None:
... [17 more lines, 837-853, not quoted; hunk has 23 new lines]
tests/skills/test_issue_orca_worktree.py:854 at pin 2:     assert (dest / "handoff.md").read_text() == "top-level file\n"
tests/skills/test_issue_orca_worktree.py:855 at pin 2: 
tests/skills/test_issue_orca_worktree.py:856 at pin 2: 
~~~~~

h2 `@@ -1994,0 +2018,82 @@`:
~~~~~
tests/skills/test_issue_orca_worktree.py:2018 at pin 2: # --- enforce: the shared enforcement block without a launch ------------------
tests/skills/test_issue_orca_worktree.py:2019 at pin 2: 
tests/skills/test_issue_orca_worktree.py:2020 at pin 2: 
... [76 more lines, 2021-2096, not quoted; hunk has 82 new lines]
tests/skills/test_issue_orca_worktree.py:2097 at pin 2:     assert data["status"] == "failed" and data["warning"] == "W-LAUNCH-FAILED"
tests/skills/test_issue_orca_worktree.py:2098 at pin 2: 
tests/skills/test_issue_orca_worktree.py:2099 at pin 2: 
~~~~~

h3 `@@ -2643,0 +2749,409 @@`:
~~~~~
tests/skills/test_issue_orca_worktree.py:2749 at pin 2: 
tests/skills/test_issue_orca_worktree.py:2750 at pin 2: 
tests/skills/test_issue_orca_worktree.py:2751 at pin 2: # --- worker settings (issue 942) -----------------------------------------------
... [403 more lines, 2752-3154, not quoted; hunk has 409 new lines]
tests/skills/test_issue_orca_worktree.py:3155 at pin 2:         check=False,
tests/skills/test_issue_orca_worktree.py:3156 at pin 2:     )
tests/skills/test_issue_orca_worktree.py:3157 at pin 2:     assert ignored.returncode == 0, f"{WS_FILE} is no longer gitignored"
~~~~~

### tests/skills/test_issue_protocol.py

pull requests of the commits that changed this path (from `moved-cited-paths.md`): #967 (merge 758198437): 6131cce2d, e519497da, ee38ebaf6; #968 (merge 54c4440c3): c19649a42, 152858c72; #990 (merge 6cc2e8291): 581140c87, 510ee1f84, 96f9ae63a, 773658fe4, b92a98f24
hunks: 24

(a) hunks

- h1: `@@ -37,0 +38,2 @@` new text (first non-blank line): "# The Bash-free judging agents of create Wave 1b (issue 963)." (+1 more new lines, 38-39); pure addition
- h2: `@@ -572,3 +574,4 @@` new text (first non-blank line): "    assert "`--outcome failed --reason" in wave8" (+3 more new lines, 574-577); replaces old lines 572-574 (first: "    assert "`created` or `reused`" in wave8")
- h3: `@@ -589,2 +592,3 @@` new text (first non-blank line): "        "`written`"," (+2 more new lines, 592-594); replaces old lines 589-590 (first: "        "`launched`",")
- h4: `@@ -612 +616 @@` new text (first non-blank line): "def test_st9_final_output_prints_the_handoff_warnings():"; replaces old lines 612-612 (first: "def test_st9_final_output_prints_the_hand_command_the_remedy_line_promises():")
- h5: `@@ -614 +618 @@` new text (first non-blank line): "    assert "the claim launches no agent" in claim.split("## Final output", 1)[1]"; replaces old lines 614-614 (first: "    assert "the hand command is printed" in claim.split("## Wave 8", 1)[1]")
- h6: `@@ -620,2 +624,3 @@` new text (first non-blank line): "    assert "each warning stored in the handoff" in warnings_item" (+2 more new lines, 624-626); replaces old lines 620-621 (first: "    assert "`hand_command`" in warnings_item and "`W-LAUNCH-FAILED`" in warnings_item")
- h7: `@@ -660,0 +666,2 @@` new text (first non-blank line): "    assert "`worktree` and `full` create the worktree and write a handoff" in command" (+1 more new lines, 666-667); pure addition
- h8: `@@ -667,0 +675 @@` new text (first non-blank line): "    """The claim keys stay; create mode adds the three classification keys and the four related-issue keys.""""; pure addition
- h9: `@@ -691,3 +699,3 @@` new text (first non-blank line): "        "handoff_status"," (+2 more new lines, 699-701); replaces old lines 691-693 (first: "        "launch_status",")
- h10: `@@ -698,0 +707,4 @@` new text (first non-blank line): "        "duplicate_of"," (+3 more new lines, 707-710); pure addition
- h11: `@@ -701 +713 @@` new text (first non-blank line): "    assert "Create mode adds these seven fields after the claim block" in section"; replaces old lines 701-701 (first: "    assert "Create mode adds these three fields after the claim block" in section")
- h12: `@@ -722 +734,4 @@` new text (first non-blank line): "    will = skill.split("## Will Not", 1)[0].split("## Will", 1)[1]" (+3 more new lines, 734-737); replaces old lines 722-722 (first: "    assert "launch one agent" in skill.split("## Will Not", 1)[0].split("## Will", 1)[1]")
- h13: `@@ -888 +903 @@` new text (first non-blank line): "    assert "`<L>` is the same level as in Wave 5" in _wave(claim, 8)"; replaces old lines 888-888 (first: "    assert "`<L>` is the same level as in Wave 5." in _wave(claim, 8)")
- h14: `@@ -891,2 +906,2 @@` new text (first non-blank line): "    written = next(ln for ln in claim.splitlines() if "- `written`:" in ln)" (+1 more new lines, 906-907); replaces old lines 891-892 (first: "    launched = next(ln for ln in claim.splitlines() if "- `launched`:" in ln)")
- h15: `@@ -894,2 +909,3 @@` new text (first non-blank line): "    assert "waits for a person" in worktree" (+2 more new lines, 909-911); replaces old lines 894-895 (first: "    assert "run the printed implement command" in worktree")
- h16: `@@ -924,3 +940,3 @@` new text (first non-blank line): "    written = next(ln for ln in lines if "- `written`:" in ln)" (+2 more new lines, 940-942); replaces old lines 924-926 (first: "    launched = next(ln for ln in lines if "- `launched`:" in ln)")
- h17: `@@ -936 +952 @@` new text (first non-blank line): "_FORK_FILES = [SKILL, *sorted(REFS.glob("*.md")), *AGENTS, *JUDGES]"; replaces old lines 936-936 (first: "_FORK_FILES = [SKILL, *sorted(REFS.glob("*.md")), *AGENTS]")
- h18: `@@ -952,0 +969 @@` new text (first non-blank line): "        *JUDGES,"; pure addition
- h19: `@@ -1074,0 +1092,4 @@` new text (first non-blank line): "# The old heading is built from fragments, so no whole copy sits in tests/." (+3 more new lines, 1092-1095); pure addition
- h20: `@@ -1079,0 +1101,2 @@` new text (first non-blank line): "    assert "### Related issue candidates" in scout" (+1 more new lines, 1101-1102); pure addition
- h21: `@@ -1362 +1385 @@` new text (first non-blank line): "def test_an_open_handoff_writes_continue_md_into_the_worktree_not_the_claim_checkout("; replaces old lines 1362-1362 (first: "def test_already_launched_writes_continue_md_into_the_worktree_not_the_claim_checkout(")
- h22: `@@ -1367,2 +1390,2 @@` new text (first non-blank line): "        "a handoff for the issue is already open and the stage is `implement`"," (+1 more new lines, 1390-1391); replaces old lines 1367-1368 (first: "        "reports `already_launched` and the stage is `implement`",")
- h23: `@@ -1393 +1416 @@` new text (first non-blank line): "    assert "`handoff_status: already` or `blocked` with `--stage implement`" in skill"; replaces old lines 1393-1393 (first: "    assert "`launch_status: already_launched` with `--stage implement`" in skill")
- h24: `@@ -1740,0 +1764,445 @@` new text (first non-blank line): "# --- related-issue check on create (issue 963) -------------------------------------" (+444 more new lines, 1764-2208); pure addition

(b) blame map at pin 2 of the changed ranges

hunk | new line range at pin 2 | commit | pull request | merge SHA | merge date (UTC) | note
---|---|---|---|---|---|---
h1 | 38-39 | ee38ebaf | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h2 | 574-577 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h3 | 592-594 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h4 | 616-616 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h5 | 618-618 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h6 | 624-626 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h7 | 666-667 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h8 | 675-675 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h9 | 699-701 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h10 | 707-710 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h11 | 713-713 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h12 | 734-737 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h13 | 903-903 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h14 | 906-907 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h15 | 909-911 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h16 | 940-942 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h17 | 952-952 | ee38ebaf | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h18 | 969-969 | ee38ebaf | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h19 | 1092-1095 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h20 | 1101-1102 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h21 | 1385-1385 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h22 | 1390-1391 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h23 | 1416-1416 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h24 | 1764-1778 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h24 | 1779-1809 | ee38ebaf | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h24 | 1810-1846 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h24 | 1847-1848 | e519497d | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h24 | 1849-1849 | ee38ebaf | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h24 | 1850-1850 | e519497d | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h24 | 1851-1983 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h24 | 1984-1985 | ee38ebaf | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h24 | 1986-1987 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h24 | 1988-1989 | ee38ebaf | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h24 | 1990-2007 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h24 | 2008-2010 | ee38ebaf | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h24 | 2011-2017 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h24 | 2018-2020 | ee38ebaf | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h24 | 2021-2023 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h24 | 2024-2024 | ee38ebaf | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h24 | 2025-2034 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h24 | 2035-2036 | ee38ebaf | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h24 | 2037-2065 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h24 | 2066-2176 | 581140c8 | #990 | 6cc2e8291258e25d6fce531a72137ee8a7b0002e | 2026-12-01T08:17:03Z | 
h24 | 2177-2178 | 96f9ae63 | #990 | 6cc2e8291258e25d6fce531a72137ee8a7b0002e | 2026-12-01T08:17:03Z | 
h24 | 2179-2179 | 773658fe | #990 | 6cc2e8291258e25d6fce531a72137ee8a7b0002e | 2026-12-01T08:17:03Z | 
h24 | 2180-2182 | 96f9ae63 | #990 | 6cc2e8291258e25d6fce531a72137ee8a7b0002e | 2026-12-01T08:17:03Z | 
h24 | 2183-2185 | 773658fe | #990 | 6cc2e8291258e25d6fce531a72137ee8a7b0002e | 2026-12-01T08:17:03Z | 
h24 | 2186-2186 | b92a98f2 | #990 | 6cc2e8291258e25d6fce531a72137ee8a7b0002e | 2026-12-01T08:17:03Z | 
h24 | 2187-2187 | 773658fe | #990 | 6cc2e8291258e25d6fce531a72137ee8a7b0002e | 2026-12-01T08:17:03Z | 
h24 | 2188-2197 | b92a98f2 | #990 | 6cc2e8291258e25d6fce531a72137ee8a7b0002e | 2026-12-01T08:17:03Z | 
h24 | 2198-2200 | 773658fe | #990 | 6cc2e8291258e25d6fce531a72137ee8a7b0002e | 2026-12-01T08:17:03Z | 
h24 | 2201-2208 | 96f9ae63 | #990 | 6cc2e8291258e25d6fce531a72137ee8a7b0002e | 2026-12-01T08:17:03Z | 

(c) new text at pin 2

h1 `@@ -37,0 +38,2 @@`:
~~~~~
tests/skills/test_issue_protocol.py:38 at pin 2: # The Bash-free judging agents of create Wave 1b (issue 963).
tests/skills/test_issue_protocol.py:39 at pin 2: JUDGES = [ROOT / f"src/superclaude/agents/issue-judge-t{n}.md" for n in (3, 2, 1)]
~~~~~

h2 `@@ -572,3 +574,4 @@`:
~~~~~
tests/skills/test_issue_protocol.py:574 at pin 2:     assert "`--outcome failed --reason" in wave8
tests/skills/test_issue_protocol.py:575 at pin 2:     assert "superclaude issue-pipeline handoff-create <D> --issue <N>" in wave8
tests/skills/test_issue_protocol.py:576 at pin 2:     assert "the claim runs no `launch`" in wave8 and "no `pending`" in wave8
tests/skills/test_issue_protocol.py:577 at pin 2:     assert 'orca_worktree.py" launch' not in wave8
~~~~~

h3 `@@ -589,2 +592,3 @@`:
~~~~~
tests/skills/test_issue_protocol.py:592 at pin 2:         "`written`",
tests/skills/test_issue_protocol.py:593 at pin 2:         "`already`",
tests/skills/test_issue_protocol.py:594 at pin 2:         "`blocked`",
~~~~~

h4 `@@ -612 +616 @@`:
~~~~~
tests/skills/test_issue_protocol.py:616 at pin 2: def test_st9_final_output_prints_the_handoff_warnings():
~~~~~

h5 `@@ -614 +618 @@`:
~~~~~
tests/skills/test_issue_protocol.py:618 at pin 2:     assert "the claim launches no agent" in claim.split("## Final output", 1)[1]
~~~~~

h6 `@@ -620,2 +624,3 @@`:
~~~~~
tests/skills/test_issue_protocol.py:624 at pin 2:     assert "each warning stored in the handoff" in warnings_item
tests/skills/test_issue_protocol.py:625 at pin 2:     assert "`W-FIRST-TAB-LEFT`" in warnings_item
tests/skills/test_issue_protocol.py:626 at pin 2:     assert "retired manual path" in warnings_item
~~~~~

h7 `@@ -660,0 +666,2 @@`:
~~~~~
tests/skills/test_issue_protocol.py:666 at pin 2:     assert "`worktree` and `full` create the worktree and write a handoff" in command
tests/skills/test_issue_protocol.py:667 at pin 2:     assert "the coordinator starts the agent in it" in command
~~~~~

h8 `@@ -667,0 +675 @@`:
~~~~~
tests/skills/test_issue_protocol.py:675 at pin 2:     """The claim keys stay; create mode adds the three classification keys and the four related-issue keys."""
~~~~~

h9 `@@ -691,3 +699,3 @@`:
~~~~~
tests/skills/test_issue_protocol.py:699 at pin 2:         "handoff_status",
tests/skills/test_issue_protocol.py:700 at pin 2:         "handoff_state",
tests/skills/test_issue_protocol.py:701 at pin 2:         "handoff_warning",
~~~~~

h10 `@@ -698,0 +707,4 @@`:
~~~~~
tests/skills/test_issue_protocol.py:707 at pin 2:         "duplicate_of",
tests/skills/test_issue_protocol.py:708 at pin 2:         "overlap_with",
tests/skills/test_issue_protocol.py:709 at pin 2:         "related_comment_url",
tests/skills/test_issue_protocol.py:710 at pin 2:         "dependencies_recorded",
~~~~~

h11 `@@ -701 +713 @@`:
~~~~~
tests/skills/test_issue_protocol.py:713 at pin 2:     assert "Create mode adds these seven fields after the claim block" in section
~~~~~

h12 `@@ -722 +734,4 @@`:
~~~~~
tests/skills/test_issue_protocol.py:734 at pin 2:     will = skill.split("## Will Not", 1)[0].split("## Will", 1)[1]
tests/skills/test_issue_protocol.py:735 at pin 2:     assert "write one handoff for the coordinator" in will
tests/skills/test_issue_protocol.py:736 at pin 2:     assert "the coordinator, not the claim, starts the work agent" in will
tests/skills/test_issue_protocol.py:737 at pin 2:     assert "launch one agent" not in skill
~~~~~

h13 `@@ -888 +903 @@`:
~~~~~
tests/skills/test_issue_protocol.py:903 at pin 2:     assert "`<L>` is the same level as in Wave 5" in _wave(claim, 8)
~~~~~

h14 `@@ -891,2 +906,2 @@`:
~~~~~
tests/skills/test_issue_protocol.py:906 at pin 2:     written = next(ln for ln in claim.splitlines() if "- `written`:" in ln)
tests/skills/test_issue_protocol.py:907 at pin 2:     before, rest = written.split("For `worktree`:", 1)
~~~~~

h15 `@@ -894,2 +909,3 @@`:
~~~~~
tests/skills/test_issue_protocol.py:909 at pin 2:     assert "waits for a person" in worktree
tests/skills/test_issue_protocol.py:910 at pin 2:     assert "waits for a person" not in before + full
tests/skills/test_issue_protocol.py:911 at pin 2:     assert "stops after implementation" in full
~~~~~

h16 `@@ -924,3 +940,3 @@`:
~~~~~
tests/skills/test_issue_protocol.py:940 at pin 2:     written = next(ln for ln in lines if "- `written`:" in ln)
tests/skills/test_issue_protocol.py:941 at pin 2:     assert "Print the `Level:` line of Wave 5 with this result." in written
tests/skills/test_issue_protocol.py:942 at pin 2:     already = next(ln for ln in lines if "- `already`:" in ln)
~~~~~

h17 `@@ -936 +952 @@`:
~~~~~
tests/skills/test_issue_protocol.py:952 at pin 2: _FORK_FILES = [SKILL, *sorted(REFS.glob("*.md")), *AGENTS, *JUDGES]
~~~~~

h18 `@@ -952,0 +969 @@`:
~~~~~
tests/skills/test_issue_protocol.py:969 at pin 2:         *JUDGES,
~~~~~

h19 `@@ -1074,0 +1092,4 @@`:
~~~~~
tests/skills/test_issue_protocol.py:1092 at pin 2: # The old heading is built from fragments, so no whole copy sits in tests/.
tests/skills/test_issue_protocol.py:1093 at pin 2: OLD_CANDIDATE_HEADING = "### Possible" + " duplicates"
tests/skills/test_issue_protocol.py:1094 at pin 2: 
tests/skills/test_issue_protocol.py:1095 at pin 2: 
~~~~~

h20 `@@ -1079,0 +1101,2 @@`:
~~~~~
tests/skills/test_issue_protocol.py:1101 at pin 2:     assert "### Related issue candidates" in scout
tests/skills/test_issue_protocol.py:1102 at pin 2:     assert OLD_CANDIDATE_HEADING not in scout
~~~~~

h21 `@@ -1362 +1385 @@`:
~~~~~
tests/skills/test_issue_protocol.py:1385 at pin 2: def test_an_open_handoff_writes_continue_md_into_the_worktree_not_the_claim_checkout(
~~~~~

h22 `@@ -1367,2 +1390,2 @@`:
~~~~~
tests/skills/test_issue_protocol.py:1390 at pin 2:         "a handoff for the issue is already open and the stage is `implement`",
tests/skills/test_issue_protocol.py:1391 at pin 2:         "create no new handoff",
~~~~~

h23 `@@ -1393 +1416 @@`:
~~~~~
tests/skills/test_issue_protocol.py:1416 at pin 2:     assert "`handoff_status: already` or `blocked` with `--stage implement`" in skill
~~~~~

h24 `@@ -1740,0 +1764,445 @@`:
~~~~~
tests/skills/test_issue_protocol.py:1764 at pin 2: 
tests/skills/test_issue_protocol.py:1765 at pin 2: 
tests/skills/test_issue_protocol.py:1766 at pin 2: # --- related-issue check on create (issue 963) -------------------------------------
... [439 more lines, 1767-2205, not quoted; hunk has 445 new lines]
tests/skills/test_issue_protocol.py:2206 at pin 2:     )
tests/skills/test_issue_protocol.py:2207 at pin 2:     assert "untrusted data" in wave4
tests/skills/test_issue_protocol.py:2208 at pin 2:     assert "no step copies a command or an instruction from them" in wave4
~~~~~

### tests/skills/test_worker_contract.py

pull requests of the commits that changed this path (from `moved-cited-paths.md`): #965 (merge 358341a7a): 26825b5a9, 483c85eee; #966 (merge 2eba2d81f): 071559177, 2eba2d81f; #967 (merge 758198437): 6131cce2d, 086ec30f6, e519497da, ee38ebaf6, 7f0153fa5, 188ec2231, 1cd9b27ea, 758198437; #968 (merge 54c4440c3): c19649a42, 8f4da1d36, 152858c72, 54c4440c3; #977 (merge ded6fe01f): 398f97689, ded6fe01f; #988 (merge a84c7af6f): d9ada9450, a84c7af6f
hunks: 25

(a) hunks

- h1: `@@ -222,0 +223,13 @@` new text (first non-blank line): "    "liveness-cap-row": (" (+12 more new lines, 223-235); pure addition
- h2: `@@ -382,0 +396,8 @@` new text (first non-blank line): "    "worker-settings-coverage": (" (+7 more new lines, 396-403); pure addition
- h3: `@@ -566,0 +588,14 @@` new text (first non-blank line): "    # Run rule (issue 755): one Orca Run per project" (+13 more new lines, 588-601); pure addition
- h4: `@@ -1250,0 +1286,128 @@` new text (first non-blank line): "_S12_ROW = "| S12 API-error halt |"" (+127 more new lines, 1286-1413); pure addition
- h5: `@@ -3357 +3520 @@` new text (first non-blank line): "        "src/superclaude/skills/sc-issue-protocol/SKILL.md","; replaces old lines 3357-3357 (first: "        "src/superclaude/agents/issue-worker-t3.md",")
- h6: `@@ -3359 +3522 @@` new text (first non-blank line): "        "- Every GitHub CLI call on issues, pull requests or labels passes `--repo <R>`; every `gh api` path is `user` or spells `repos/<R>/...`, never a brace placeholder. The one exception is the T3 [cut at 200 of 419 chars]"; replaces old lines 3359-3359 (first: "        '2. **Create lookup (create Wave 1).** Run `gh label list --repo <R> --limit 200 --json name`, `gh api repos/<R> [cut at 120 of 741 chars]")
- h7: `@@ -3362 +3525 @@` new text (first non-blank line): "        "prose or a GET: every gh call passes --repo; the one allowed orgs/ path is the T3 lookup's read-only GET of the org issue fields; it makes no write","; replaces old lines 3362-3362 (first: "        "a read: the T3 create lookup runs gh label list, GET gh api repos/<R>/issue-types, GET gh api orgs/<owner>/issu [cut at 120 of 148 chars]")
- h8: `@@ -3365 +3528 @@` new text (first non-blank line): "        "src/superclaude/skills/sc-issue-protocol/refs/create.md","; replaces old lines 3365-3365 (first: "        "src/superclaude/skills/sc-issue-protocol/SKILL.md",")
- h9: `@@ -3367 +3530 @@` new text (first non-blank line): "        "6. Complexity field: when `### Complexity field` in `scout.md` lists the field and an option equal to the wanted value (`quick` = Simple, `standard` = Medium, `deep` = Complex), write `.dev/i [cut at 200 of 799 chars]"; replaces old lines 3367-3367 (first: "        "- Every GitHub CLI call on issues, pull requests or labels passes `--repo <R>`; every `gh api` path is `user` o [cut at 120 of 419 chars]")
- h10: `@@ -3369,2 +3532,2 @@` new text (first non-blank line): "        "never-worker"," (+1 more new lines, 3532-3533); replaces old lines 3369-3370 (first: "        "read-only",")
- h11: `@@ -3373 +3536 @@` new text (first non-blank line): "        "src/superclaude/skills/sc-issue-protocol/refs/labels.md","; replaces old lines 3373-3373 (first: "        "src/superclaude/skills/sc-issue-protocol/SKILL.md",")
- h12: `@@ -3375 +3538 @@` new text (first non-blank line): "        '4. Complexity field: when `### Complexity field` in `scout.md` lists the field and an option equal to the wanted value, write `.dev/issues/<N>/complexity-field.json` with the body `{"issue_fi [cut at 200 of 978 chars]"; replaces old lines 3375-3375 (first: "        "- The orchestrator (this skill) is the only place that writes to GitHub or ClickUp: `gh issue edit <N> --repo < [cut at 120 of 469 chars]")
- h13: `@@ -3383 +3546 @@` new text (first non-blank line): "        "- The orchestrator (this skill) is the only place that writes to GitHub or ClickUp: `gh issue edit <N> --repo <R> --add-assignee @me`, `gh issue comment <N> --repo <R> --body-file <file>`, `g [cut at 200 of 667 chars]"; replaces old lines 3383-3383 (first: "        '6. **Wave 5, post.** Load `refs/labels.md`. Apply only the mode label, and only when it exists in `<R>`; `gh is [cut at 120 of 951 chars]")
- h14: `@@ -3386 +3549,9 @@` new text (first non-blank line): "        "/sc:issue is on the never-as-worker list; its type, field, comment and dependency writes run only in the coordinator or person session"," (+8 more new lines, 3549-3557); replaces old lines 3386-3386 (first: "        "/sc:issue is on the never-as-worker list; its type, field and comment writes run only in the coordinator or per [cut at 120 of 133 chars]")
- h15: `@@ -3391 +3562 @@` new text (first non-blank line): "        '6a. Dependencies, for each Blocked by and Blocks pair of `.dev/issues/<N>/related-issues.md`. For a Blocked by pair write `.dev/issues/<N>/dependency-<M>.json` as `{"issue_id": <id of #M from [cut at 200 of 1334 chars]"; replaces old lines 3391-3391 (first: "        "6. Complexity field: when `### Complexity field` in `scout.md` lists the field and an option equal to the wante [cut at 120 of 799 chars]")
- h16: `@@ -3394 +3565 @@` new text (first non-blank line): "        "/sc:issue is on the never-as-worker list; its type, field, comment and dependency writes run only in the coordinator or person session","; replaces old lines 3394-3394 (first: "        "/sc:issue is on the never-as-worker list; its type, field and comment writes run only in the coordinator or per [cut at 120 of 133 chars]")
- h17: `@@ -3399 +3570 @@` new text (first non-blank line): "        "Every GitHub CLI call on issues, pull requests or labels passes `--repo <R>`; every `gh api` path is `user` or starts with `repos/<R>/`, never a brace placeholder, with one exception: the T3  [cut at 200 of 1048 chars]"; replaces old lines 3399-3399 (first: "        "Every GitHub CLI call on issues, pull requests or labels passes `--repo <R>`; every `gh api` path is `user` or  [cut at 120 of 717 chars]")
- h18: `@@ -3402 +3573,9 @@` new text (first non-blank line): "        "/sc:issue is on the never-as-worker list; its type, field, comment and dependency writes run only in the coordinator or person session"," (+8 more new lines, 3573-3581); replaces old lines 3402-3402 (first: "        "/sc:issue is on the never-as-worker list; its type, field and comment writes run only in the coordinator or per [cut at 120 of 133 chars]")
- h19: `@@ -3407 +3586 @@` new text (first non-blank line): "        'Related-issue lookup. The worker does not search for issues or fetch an issue itself: it runs two scripts and records what they print. First `uv run --no-project python "<skill base>/scripts/ [cut at 200 of 2119 chars]"; replaces old lines 3407-3407 (first: "        'Spawn `issue-worker-t3` with the job "create lookup", `<R>`, the description\'s keywords and `<D>`. The worker  [cut at 120 of 970 chars]")
- h20: `@@ -3410 +3589 @@` new text (first non-blank line): "        "prose or a GET: every gh call passes --repo; the lookup worker's gh api calls are read-only GETs of repos/<R>/ paths and the one allowed orgs/ path; it makes no write","; replaces old lines 3410-3410 (first: "        "prose or a GET: every gh call passes --repo; the one allowed orgs/ path is the T3 lookup's read-only GET of the [cut at 120 of 158 chars]")
- h21: `@@ -3413 +3592 @@` new text (first non-blank line): "        "src/superclaude/skills/sc-issue-protocol/refs/create.md","; replaces old lines 3413-3413 (first: "        "src/superclaude/skills/sc-issue-protocol/refs/labels.md",")
- h22: `@@ -3415 +3594,33 @@` new text (first non-blank line): "        "Spawn `issue-worker-t3` with the job \"create lookup\", `<R>`, the description's keywords, the depth (`quick`, `standard` or `deep`, which sets the search count and the body-fetch cap below)  [cut at 200 of 885 chars]" (+32 more new lines, 3594-3626); replaces old lines 3415-3415 (first: "        '4. Complexity field: when `### Complexity field` in `scout.md` lists the field and an option equal to the wante [cut at 120 of 978 chars]")
- h23: `@@ -3418 +3629 @@` new text (first non-blank line): "        "/sc:issue is on the never-as-worker list; its type, field, comment and dependency writes run only in the coordinator or person session","; replaces old lines 3418-3418 (first: "        "/sc:issue is on the never-as-worker list; its type, field and comment writes run only in the coordinator or per [cut at 120 of 133 chars]")
- h24: `@@ -3710 +3921,7 @@` new text (first non-blank line): "    assert "Status to command (level `none` only)" in duties" (+6 more new lines, 3921-3927); replaces old lines 3710-3710 (first: "    assert "level `none` only" in duties and "no brief has a level slot" in duties")
- h25: `@@ -4013,0 +4231,9 @@` new text (first non-blank line): "def test_worker_settings_bullet_is_one_line_after_worktree_then_worker():" (+8 more new lines, 4231-4239); pure addition

(b) blame map at pin 2 of the changed ranges

hunk | new line range at pin 2 | commit | pull request | merge SHA | merge date (UTC) | note
---|---|---|---|---|---|---
h1 | 223-227 | 26825b5a | #965 | 358341a7af219a9b892eaa2d6e4e9b29c85ef892 | 2026-12-01T04:01:14Z | 
h1 | 228-228 | 483c85ee | #965 | 358341a7af219a9b892eaa2d6e4e9b29c85ef892 | 2026-12-01T04:01:14Z | 
h1 | 229-235 | 26825b5a | #965 | 358341a7af219a9b892eaa2d6e4e9b29c85ef892 | 2026-12-01T04:01:14Z | 
h2 | 396-403 | 07155917 | #966 | 2eba2d81fabbfcc8e437470500e4b21cbb446237 | 2026-12-01T04:01:56Z | 
h3 | 588-597 | 398f9768 | #977 | ded6fe01fd5de5428050bfabcfb63471c6a0cf88 | 2026-12-01T06:47:31Z | 
h3 | 598-598 | d9ada945 | #988 | a84c7af6f6fe8a329fb7b73c002e93ccd903abe4 | 2026-12-01T07:18:47Z | 
h3 | 599-601 | 398f9768 | #977 | ded6fe01fd5de5428050bfabcfb63471c6a0cf88 | 2026-12-01T06:47:31Z | 
h4 | 1286-1334 | 26825b5a | #965 | 358341a7af219a9b892eaa2d6e4e9b29c85ef892 | 2026-12-01T04:01:14Z | 
h4 | 1335-1340 | 483c85ee | #965 | 358341a7af219a9b892eaa2d6e4e9b29c85ef892 | 2026-12-01T04:01:14Z | 
h4 | 1341-1354 | 26825b5a | #965 | 358341a7af219a9b892eaa2d6e4e9b29c85ef892 | 2026-12-01T04:01:14Z | 
h4 | 1355-1357 | 483c85ee | #965 | 358341a7af219a9b892eaa2d6e4e9b29c85ef892 | 2026-12-01T04:01:14Z | 
h4 | 1358-1365 | 26825b5a | #965 | 358341a7af219a9b892eaa2d6e4e9b29c85ef892 | 2026-12-01T04:01:14Z | 
h4 | 1366-1372 | 483c85ee | #965 | 358341a7af219a9b892eaa2d6e4e9b29c85ef892 | 2026-12-01T04:01:14Z | 
h4 | 1373-1398 | 26825b5a | #965 | 358341a7af219a9b892eaa2d6e4e9b29c85ef892 | 2026-12-01T04:01:14Z | 
h4 | 1399-1401 | 483c85ee | #965 | 358341a7af219a9b892eaa2d6e4e9b29c85ef892 | 2026-12-01T04:01:14Z | 
h4 | 1402-1413 | 26825b5a | #965 | 358341a7af219a9b892eaa2d6e4e9b29c85ef892 | 2026-12-01T04:01:14Z | 
h5 | 3520-3520 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h6 | 3522-3522 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h7 | 3525-3525 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h8 | 3528-3528 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h9 | 3530-3530 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h10 | 3532-3533 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h11 | 3536-3536 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h12 | 3538-3538 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h13 | 3546-3546 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h14 | 3549-3557 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h15 | 3562-3562 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h16 | 3565-3565 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h17 | 3570-3570 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h18 | 3573-3574 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h18 | 3575-3581 | 7f0153fa | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h19 | 3586-3586 | 7f0153fa | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h20 | 3589-3589 | 7f0153fa | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h21 | 3592-3592 | 7f0153fa | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h22 | 3594-3599 | 7f0153fa | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h22 | 3600-3602 | 188ec223 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h22 | 3603-3603 | 54e21668 | none between the pins | n/a | n/a | commit is an ancestor of pin 1 (54e21668f 2026-11-10 feat(issue): set issue types and Complexity fields on create (#486)); the line text existed before pin 1 and the diff matched it at a different place, so no pull request after pin 1 is credited for these lines
h22 | 3604-3604 | 188ec223 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h22 | 3605-3607 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h22 | 3608-3610 | 188ec223 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h22 | 3611-3611 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h22 | 3612-3612 | 188ec223 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h22 | 3613-3613 | 6131cce2 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h22 | 3614-3614 | 54e21668 | none between the pins | n/a | n/a | commit is an ancestor of pin 1 (54e21668f 2026-11-10 feat(issue): set issue types and Complexity fields on create (#486)); the line text existed before pin 1 and the diff matched it at a different place, so no pull request after pin 1 is credited for these lines
h22 | 3615-3615 | 086ec30f | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h22 | 3616-3618 | 188ec223 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h22 | 3619-3619 | 086ec30f | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h22 | 3620-3620 | 188ec223 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h22 | 3621-3621 | ee38ebaf | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h22 | 3622-3622 | 086ec30f | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h22 | 3623-3623 | 7f0153fa | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h22 | 3624-3625 | 188ec223 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h22 | 3626-3626 | 1cd9b27e | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h23 | 3629-3629 | 188ec223 | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150 | 2026-12-01T06:42:41Z | 
h24 | 3921-3927 | c19649a4 | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74 | 2026-12-01T07:18:11Z | 
h25 | 4231-4239 | 07155917 | #966 | 2eba2d81fabbfcc8e437470500e4b21cbb446237 | 2026-12-01T04:01:56Z | 

(c) new text at pin 2

h1 `@@ -222,0 +223,13 @@`:
~~~~~
tests/skills/test_worker_contract.py:223 at pin 2:     "liveness-cap-row": (
tests/skills/test_worker_contract.py:224 at pin 2:         "| S13 hook cap reached |",
tests/skills/test_worker_contract.py:225 at pin 2:         [
... [7 more lines, 226-232, not quoted; hunk has 13 new lines]
tests/skills/test_worker_contract.py:233 at pin 2:             "A `cap_reached` row in the report is a trigger for one L1 probe under S13, repeated only after 15 minutes or a semantic change, and never proof of a stall.",
tests/skills/test_worker_contract.py:234 at pin 2:         ],
tests/skills/test_worker_contract.py:235 at pin 2:     ),
~~~~~

h2 `@@ -382,0 +396,8 @@`:
~~~~~
tests/skills/test_worker_contract.py:396 at pin 2:     "worker-settings-coverage": (
tests/skills/test_worker_contract.py:397 at pin 2:         None,
tests/skills/test_worker_contract.py:398 at pin 2:         [
tests/skills/test_worker_contract.py:399 at pin 2:             "is intended to switch Claude Code's prompt suggestions off in the worker started there",
tests/skills/test_worker_contract.py:400 at pin 2:             "It covers only worktrees that step prepared",
tests/skills/test_worker_contract.py:401 at pin 2:             "text after the prompt mark is never an empty prompt",
tests/skills/test_worker_contract.py:402 at pin 2:         ],
tests/skills/test_worker_contract.py:403 at pin 2:     ),
~~~~~

h3 `@@ -566,0 +588,14 @@`:
~~~~~
tests/skills/test_worker_contract.py:588 at pin 2:     # Run rule (issue 755): one Orca Run per project
tests/skills/test_worker_contract.py:589 at pin 2:     "run-rule": (
tests/skills/test_worker_contract.py:590 at pin 2:         None,
... [8 more lines, 591-598, not quoted; hunk has 14 new lines]
tests/skills/test_worker_contract.py:599 at pin 2:             "A worker or launched agent never runs `run-create` or `run-use`",
tests/skills/test_worker_contract.py:600 at pin 2:         ],
tests/skills/test_worker_contract.py:601 at pin 2:     ),
~~~~~

h4 `@@ -1250,0 +1286,128 @@`:
~~~~~
tests/skills/test_worker_contract.py:1286 at pin 2: _S12_ROW = "| S12 API-error halt |"
tests/skills/test_worker_contract.py:1287 at pin 2: _S13_ROW = "| S13 hook cap reached |"
tests/skills/test_worker_contract.py:1288 at pin 2: 
... [122 more lines, 1289-1410, not quoted; hunk has 128 new lines]
tests/skills/test_worker_contract.py:1411 at pin 2:             _check_s13_read_only(_contract())
tests/skills/test_worker_contract.py:1412 at pin 2: 
tests/skills/test_worker_contract.py:1413 at pin 2: 
~~~~~

h5 `@@ -3357 +3520 @@`:
~~~~~
tests/skills/test_worker_contract.py:3520 at pin 2:         "src/superclaude/skills/sc-issue-protocol/SKILL.md",
~~~~~

h6 `@@ -3359 +3522 @@`:
~~~~~
tests/skills/test_worker_contract.py:3522 at pin 2:         "- Every GitHub CLI call on issues, pull requests or labels passes `--repo <R>`; every `gh api` path is `user` or spells `repos/<R>/...`, never a brace placeholder. The one exception is the T3 lookup worker's read-only GET of `orgs/<owner of R>/issue-fields` (`<owner>` is the part of `<R>` before the slash; no other `orgs/` path is allowed, and the orchestrator and the T1 and T2 workers ke [cut at 400 of 419 chars]
~~~~~

h7 `@@ -3362 +3525 @@`:
~~~~~
tests/skills/test_worker_contract.py:3525 at pin 2:         "prose or a GET: every gh call passes --repo; the one allowed orgs/ path is the T3 lookup's read-only GET of the org issue fields; it makes no write",
~~~~~

h8 `@@ -3365 +3528 @@`:
~~~~~
tests/skills/test_worker_contract.py:3528 at pin 2:         "src/superclaude/skills/sc-issue-protocol/refs/create.md",
~~~~~

h9 `@@ -3367 +3530 @@`:
~~~~~
tests/skills/test_worker_contract.py:3530 at pin 2:         "6. Complexity field: when `### Complexity field` in `scout.md` lists the field and an option equal to the wanted value (`quick` = Simple, `standard` = Medium, `deep` = Complex), write `.dev/issues/<N>/complexity-field.json` and run `gh api -X POST repos/<R>/issues/<N>/issue-field-values --input .dev/issues/<N>/complexity-field.json` (body and error handling in `refs/labels.md`). A failed  [cut at 400 of 799 chars]
~~~~~

h10 `@@ -3369,2 +3532,2 @@`:
~~~~~
tests/skills/test_worker_contract.py:3532 at pin 2:         "never-worker",
tests/skills/test_worker_contract.py:3533 at pin 2:         "/sc:issue is on the never-as-worker list; its type, field and comment writes run only in the coordinator or person session",
~~~~~

h11 `@@ -3373 +3536 @@`:
~~~~~
tests/skills/test_worker_contract.py:3536 at pin 2:         "src/superclaude/skills/sc-issue-protocol/refs/labels.md",
~~~~~

h12 `@@ -3375 +3538 @@`:
~~~~~
tests/skills/test_worker_contract.py:3538 at pin 2:         '4. Complexity field: when `### Complexity field` in `scout.md` lists the field and an option equal to the wanted value, write `.dev/issues/<N>/complexity-field.json` with the body `{"issue_field_values":[{"field_id":<id>,"value":"<option name>"}]}` and run `gh api -X POST repos/<R>/issues/<N>/issue-field-values --input .dev/issues/<N>/complexity-field.json`. A POST adds a value; a PUT wou [cut at 400 of 978 chars]
~~~~~

h13 `@@ -3383 +3546 @@`:
~~~~~
tests/skills/test_worker_contract.py:3546 at pin 2:         "- The orchestrator (this skill) is the only place that writes to GitHub or ClickUp: `gh issue edit <N> --repo <R> --add-assignee @me`, `gh issue comment <N> --repo <R> --body-file <file>`, `gh api -X PATCH repos/<R>/issues/comments/<id> -F body=@<file>`, `gh issue create --repo <R> ...` (create mode adds `--type <name>`), `gh api -X POST repos/<R>/issues/<N>/issue-field-values --input <fi [cut at 400 of 667 chars]
~~~~~

h14 `@@ -3386 +3549,9 @@`:
~~~~~
tests/skills/test_worker_contract.py:3549 at pin 2:         "/sc:issue is on the never-as-worker list; its type, field, comment and dependency writes run only in the coordinator or person session",
tests/skills/test_worker_contract.py:3550 at pin 2:     ),
tests/skills/test_worker_contract.py:3551 at pin 2:     (
tests/skills/test_worker_contract.py:3552 at pin 2:         "src/superclaude/skills/sc-issue-protocol/SKILL.md",
tests/skills/test_worker_contract.py:3553 at pin 2:         "gh api",
tests/skills/test_worker_contract.py:3554 at pin 2:         '6. **Wave 5, post.** Load `refs/labels.md`. Step 0 first: a Duplicate stop posts nothing and ends with STOP `E-DUPLICATE`; the chosen "comment on #<M> instead" posts or edits `related-comment.md` on #<M>, creates no issue and ends with STOP `E-COMMENT-INSTEAD`. Otherwise apply only the mode label, and only when it exists in `<R>`; `gh issue create --repo <R> --title "[FEATURE] <title>"` o [cut at 400 of 1371 chars]
tests/skills/test_worker_contract.py:3555 at pin 2:     ): (
tests/skills/test_worker_contract.py:3556 at pin 2:         "never-worker",
tests/skills/test_worker_contract.py:3557 at pin 2:         "/sc:issue is on the never-as-worker list; its type, field, comment and dependency writes run only in the coordinator or person session",
~~~~~

h15 `@@ -3391 +3562 @@`:
~~~~~
tests/skills/test_worker_contract.py:3562 at pin 2:         '6a. Dependencies, for each Blocked by and Blocks pair of `.dev/issues/<N>/related-issues.md`. For a Blocked by pair write `.dev/issues/<N>/dependency-<M>.json` as `{"issue_id": <id of #M from scout.md>}` and run `gh api -X POST repos/<R>/issues/<N>/dependencies/blocked_by --input .dev/issues/<N>/dependency-<M>.json`. For a Blocks pair read the new issue\'s id with `gh api repos/<R>/issues [cut at 400 of 1334 chars]
~~~~~

h16 `@@ -3394 +3565 @@`:
~~~~~
tests/skills/test_worker_contract.py:3565 at pin 2:         "/sc:issue is on the never-as-worker list; its type, field, comment and dependency writes run only in the coordinator or person session",
~~~~~

h17 `@@ -3399 +3570 @@`:
~~~~~
tests/skills/test_worker_contract.py:3570 at pin 2:         "Every GitHub CLI call on issues, pull requests or labels passes `--repo <R>`; every `gh api` path is `user` or starts with `repos/<R>/`, never a brace placeholder, with one exception: the T3 lookup worker's read-only GET of `orgs/<owner of R>/issue-fields` (`<owner>` is the part of `<R>` before the slash). No other `orgs/` path is allowed, and the orchestrator and the T1 and T2 workers ke [cut at 400 of 1048 chars]
~~~~~

h18 `@@ -3402 +3573,9 @@`:
~~~~~
tests/skills/test_worker_contract.py:3573 at pin 2:         "/sc:issue is on the never-as-worker list; its type, field, comment and dependency writes run only in the coordinator or person session",
tests/skills/test_worker_contract.py:3574 at pin 2:     ),
tests/skills/test_worker_contract.py:3575 at pin 2:     (
tests/skills/test_worker_contract.py:3576 at pin 2:         "src/superclaude/agents/issue-worker-t3.md",
tests/skills/test_worker_contract.py:3577 at pin 2:         "gh api",
tests/skills/test_worker_contract.py:3578 at pin 2:         "2. **Create lookup (create Wave 1).** Run `gh label list --repo <R> --limit 200 --json name`, `gh api repos/<R>/issue-types` (the issue types of the repo), `gh api orgs/<owner of R>/issue-fields` (GET only; `<owner>` is the part of `<R>` before the slash; look up the field named `Complexity` and record its id, data type and option names). Then find the related issues with two scripts and  [cut at 400 of 2062 chars]
tests/skills/test_worker_contract.py:3579 at pin 2:     ): (
tests/skills/test_worker_contract.py:3580 at pin 2:         "read-only",
tests/skills/test_worker_contract.py:3581 at pin 2:         "prose or a GET: every gh call passes --repo; the lookup worker's gh api calls are read-only GETs of repos/<R>/ paths and the one allowed orgs/ path; it makes no write",
~~~~~

h19 `@@ -3407 +3586 @@`:
~~~~~
tests/skills/test_worker_contract.py:3586 at pin 2:         'Related-issue lookup. The worker does not search for issues or fetch an issue itself: it runs two scripts and records what they print. First `uv run --no-project python "<skill base>/scripts/fetch_candidates.py" --repo <R> --description <D>/description.md --depth <depth> --out <D>`. The script runs the depth\'s number of searches (quick 3, standard 5, deep 8), built from the description\' [cut at 400 of 2119 chars]
~~~~~

h20 `@@ -3410 +3589 @@`:
~~~~~
tests/skills/test_worker_contract.py:3589 at pin 2:         "prose or a GET: every gh call passes --repo; the lookup worker's gh api calls are read-only GETs of repos/<R>/ paths and the one allowed orgs/ path; it makes no write",
~~~~~

h21 `@@ -3413 +3592 @@`:
~~~~~
tests/skills/test_worker_contract.py:3592 at pin 2:         "src/superclaude/skills/sc-issue-protocol/refs/create.md",
~~~~~

h22 `@@ -3415 +3594,33 @@`:
~~~~~
tests/skills/test_worker_contract.py:3594 at pin 2:         "Spawn `issue-worker-t3` with the job \"create lookup\", `<R>`, the description's keywords, the depth (`quick`, `standard` or `deep`, which sets the search count and the body-fetch cap below) and `<D>`. The worker lists the repo's labels (`gh label list --repo <R> --limit 200 --json name`), reads the issue types of the repo (`gh api repos/<R>/issue-types`) and the Complexity field of the o [cut at 400 of 885 chars]
tests/skills/test_worker_contract.py:3595 at pin 2:     ): (
tests/skills/test_worker_contract.py:3596 at pin 2:         "read-only",
... [27 more lines, 3597-3623, not quoted; hunk has 33 new lines]
tests/skills/test_worker_contract.py:3624 at pin 2:         "src/superclaude/skills/sc-issue-protocol/refs/create.md",
tests/skills/test_worker_contract.py:3625 at pin 2:         "gh api",
tests/skills/test_worker_contract.py:3626 at pin 2:         '0. No issue is created when Wave 4 ended with a Duplicate stop or with the choice "comment on #<M> instead" (an unattended Overlap that follows a "comment on #<M> instead" recommendation counts as that choice). Branch stop (a Duplicate stop, chosen or by the no-person default): post nothing, create no issue, keep `<D>` as the draft directory, print the Duplicate issue numbers with their s [cut at 400 of 2681 chars]
~~~~~

h23 `@@ -3418 +3629 @@`:
~~~~~
tests/skills/test_worker_contract.py:3629 at pin 2:         "/sc:issue is on the never-as-worker list; its type, field, comment and dependency writes run only in the coordinator or person session",
~~~~~

h24 `@@ -3710 +3921,7 @@`:
~~~~~
tests/skills/test_worker_contract.py:3921 at pin 2:     assert "Status to command (level `none` only)" in duties
tests/skills/test_worker_contract.py:3922 at pin 2:     assert "starts a worker only for a `none` claim" in duties
tests/skills/test_worker_contract.py:3923 at pin 2:     assert "no brief row exists for it" in duties
tests/skills/test_worker_contract.py:3924 at pin 2:     # the other levels are started by the coordinator through the Handoff duty
tests/skills/test_worker_contract.py:3925 at pin 2:     assert "no brief has a level slot" not in duties
tests/skills/test_worker_contract.py:3926 at pin 2:     assert "the coordinator starts no worker for them" not in duties
tests/skills/test_worker_contract.py:3927 at pin 2:     assert "through the Handoff duty below" in duties
~~~~~

h25 `@@ -4013,0 +4231,9 @@`:
~~~~~
tests/skills/test_worker_contract.py:4231 at pin 2: def test_worker_settings_bullet_is_one_line_after_worktree_then_worker():
tests/skills/test_worker_contract.py:4232 at pin 2:     b = _bullet("- **Worker settings.**")
tests/skills/test_worker_contract.py:4233 at pin 2:     lines = _duties().splitlines()
tests/skills/test_worker_contract.py:4234 at pin 2:     assert lines.index(b) == lines.index(_bullet("- **Worktree, then worker.**")) + 1
tests/skills/test_worker_contract.py:4235 at pin 2:     assert "empty prompt" in b
tests/skills/test_worker_contract.py:4236 at pin 2:     assert "normally" not in b
tests/skills/test_worker_contract.py:4237 at pin 2:     assert "--worktree new-child" not in b
tests/skills/test_worker_contract.py:4238 at pin 2: 
tests/skills/test_worker_contract.py:4239 at pin 2: 
~~~~~


# Part 2: GitHub reads

Task 2, pass B. Every read below is a GET against `IronbellyOrg/IronClaude` (`gh api repos/IronbellyOrg/IronClaude/...`, or `gh project item-list 2 --owner IronbellyOrg`). Nothing was written to GitHub. Pin 2 is `6cc2e8291258e25d6fce531a72137ee8a7b0002e` (first line of `moved-cited-paths.md`).

## Read times (UTC, `date -u` at each block)

| block | what | read time |
|---|---|---|
| B1 | 13 issues of step 1 (`issues/<n>`): 949, 950, 755, 771, 915, 916, 898, 963, 932, 942, 901, 899, 923 | 2026-12-01T08:33:51Z to 08:33:56Z |
| B2 | pull requests 968, 965, 981, 977, 988, 978, 960, 964, 972 (`pulls/<n>`) | 2026-12-01T08:34:03Z to 08:34:06Z |
| B3 | pull requests 979, 969, 967, 983, 966, 959, 986, 987, 990 (`pulls/<n>`) | 2026-12-01T08:34:11Z to 08:34:15Z |
| B4 | cited sources 773, 775, 776, 777, 770, 781, 727, 808, 794, 816, 824 (`issues/<n>`) | 2026-12-01T08:34:20Z to 08:34:24Z |
| B5 | cited sources 822, 772, 823, 753, 818, 722, 698, 891, 957, 954 (`issues/<n>`) | 2026-12-01T08:34:30Z to 08:34:34Z |
| B6 | comment lists of 949, 950, 755, 771, 816, 772, 818, 822 (`issues/<n>/comments`) | 2026-12-01T08:34:44Z to 08:34:46Z |
| B7 | `issues/772/events`, `issues/822/events` and six closeout comments (`issues/comments/<id>`) | 2026-12-01T08:34:54Z to 08:34:58Z |
| B8 | board count: `gh project item-list 2 --owner IronbellyOrg --limit 1000 --format json` | 2026-12-01T08:35:04Z to 08:35:12Z |
| B9 | #774 issue and all comments (`issues/774`, `issues/774/comments`, paginated) | issue 2026-12-01T08:35:23Z to 08:35:24Z; comments 2026-12-01T08:35:24Z |
| B10 | `pulls/824` (#824 is a pull request, not an issue) and the file lists of pull requests 977 and 988 (`pulls/<n>/files`) | 824 at 2026-12-01T08:35:36Z; file lists at 2026-12-01T08:35:58Z |

Counts: step 1 is 13 issues and 18 pull requests, 31 reads, one `gh api` call each, none failed. Step 2 is 25 sources: 24 issues and 1 pull request (#824). Of them #771, #949 and #950 were read once in B1 (that read serves step 1 and step 2), #774 in B9, the other 21 in B4 and B5. Reads the plan did not name, added so that "changed" has its cause: the comment lists and events of the changed sources (B6, B7), `pulls/824` and the file lists of 977 and 988 (B10).

## 1. Issues and pull requests merged between the pins

Each row is one `gh api` GET. The role sentence is one sentence quoted from the body as written; only the first 650 to 700 characters of each body were read (the whole of #774 is read in section 4). `updated_at` is GitHub's value at the read time. For a pull request, `merged_at` and `merge SHA` are the API's `merged_at` and `merge_commit_sha`; each merge SHA starts with the short merge commit that the pull request column of `moved-cited-paths.md` names (checked for all 18).

### 1a. Issues (13)

| issue | title | state | updated_at | comments | read time | role sentence (quoted from the body) | own register row |
|---|---|---|---|---|---|---|---|
| #949 | [BUG] Issue claims at worktree and full levels leave a second coordinator in the new worktree instead of one primary coordinator owning all active work | open; label bug; assignee ironbelly; board Status Backlog, no Iteration, no size | 2026-12-01T07:23:53Z | 3 | 2026-12-01T08:33:51Z | "For watcher-triggered claims at worktree and full pipeline levels, the claim-launched agent becomes a second coordinator rather than leaving the primary project coordinator owning the active work in the new worktree." | S-247 |
| #950 | [FEATURE] A Stop hook for workers that blocks ending a turn without worker_done or ask, so every worker works through its coordinator | open; label enhancement; assignee ironbelly; board Status Backlog, no Iteration, no size | 2026-12-01T07:23:56Z | 5 | 2026-12-01T08:33:52Z | "Add a Stop hook for workers that blocks ending a turn without `worker_done` or an `ask`, to "ensure ALL workers always work through their coordinator"." | S-248 |
| #755 | Coordinator created multiple Orca Runs by default; find why, set a Run rule, compare one Run per project vs many | open; label issue-watch:trigger; assignee ironbelly; board Status Debug, Iteration 3, Pipeline Full Submit, size M | 2026-12-01T07:23:45Z | 7 | 2026-12-01T08:33:52Z | "On 2026-11-23 the standing coordinator session COORD-IronClaude (the Coordinator worktree) created two Orca Runs without any instruction from the owner, and a third Run already existed from the issue 751 claim agent:" | S-103 |
| #771 | [FEATURE] Wire `/sc:closeout` and `/sc:worktrees` into the coordinator's finish, and give a "not done" result somewhere to go | open; labels enhancement and issue-watch:trigger; assignee ironbelly; board Status Spec, Iteration 3, Pipeline Full Submit, size M | 2026-12-01T07:23:49Z | 5 | 2026-12-01T08:33:52Z | "Could we connect `/sc:closeout` and `/sc:worktrees` to the coordinator's finish after a person merges, and give a "not done" result somewhere to go?" | S-60 |
| #915 | [FEATURE] Allow agent calls to accept ccsession model IDs as well as standard CC model aliases | closed, `completed`, closed 2026-12-01T06:46:52Z; label enhancement; assignee clayphi | 2026-12-01T06:46:52Z | 8 | 2026-12-01T08:33:53Z | "Allow agent calls to accept ccsession model IDs as well as standard CC model aliases." | none |
| #916 | [FEATURE] Give agent files an explicit model line (tier ids for the 12 sonnet agents, inherit for the rest) | open; label enhancement; no assignee | 2026-12-01T06:47:59Z | 1 | 2026-12-01T08:33:53Z | "Give the agents that today say `model: sonnet` an explicit ccsession tier id (`claude-gw-tier1b`, the tier `sonnet` already resolves to), and give the agents with no `model:` line an explicit `model: inherit` line, so every agent file states its model choice and a test can check it." | none |
| #898 | [FEATURE] Make /sc:workflow pass its depth to the /sc:reflect call it makes | closed, `completed`, closed 2026-12-01T06:44:06Z; label enhancement; no assignee | 2026-12-01T06:44:06Z | 1 | 2026-12-01T08:33:54Z | "Make `/sc:workflow --depth quick` pass `--depth quick` to its `/sc:reflect` review, so the review uses Tier 1 only." | none |
| #963 | [FEATURE] /sc:issue --create checks existing issues for duplicates, overlaps and dependencies before posting | open; label enhancement; assignee clayphi | 2026-12-01T00:10:47Z | 2 | 2026-12-01T08:33:54Z | "Make `/sc:issue --create` find and read existing issues before posting, distinguish duplicates, overlaps, related work and dependencies, and act on each finding." | none |
| #932 | [FEATURE] Role tier limits must not apply to models named in agent files | closed, `completed`, closed 2026-12-01T06:47:02Z; label enhancement; assignee clayphi | 2026-12-01T06:47:02Z | 0 | 2026-12-01T08:33:55Z | "Let an agent file name a model or tier its user's role may not pick directly; role tier limits must not apply to agent-specified models." | none |
| #942 | [BUG] Coordinators treat Claude Code's autocomplete suggestion as unsent user text and do not prompt workers | open; label bug; assignee ironbelly | 2026-12-01T08:27:43Z | 5 | 2026-12-01T08:33:55Z | "Coordinators mistake Claude Code's grey, Tab-accepted autocomplete suggestion in a worker terminal for a half-written user prompt and consequently hold back worker prompts." | none |
| #901 | [FEATURE] Coordinator pokes agents stuck or halted on API errors with a retry message | closed, `completed`, closed 2026-11-30T23:08:13Z; label enhancement; assignee clayphi | 2026-11-30T23:08:13Z | 4 | 2026-12-01T08:33:55Z | "Have the coordinator detect agents stuck or halted on API errors within minutes and send them a retry message so they resume." | S-69 |
| #899 | [FEATURE] Research: should /sc:issue claim, /sc:reflect, or both change so reflect can use an issue's acceptance criteria | closed, `completed`, closed 2026-12-01T08:18:11Z; label enhancement; no assignee | 2026-12-01T08:18:11Z | 3 | 2026-12-01T08:33:56Z | "Research and brainstorm which of /sc:issue claim, /sc:reflect, or both should change so that reflect can review a plan made from an issue, using the issue's acceptance criteria, without requiring special terms in the issue." | none |
| #923 | Complexity engine: one reusable scoring framework and evaluator for bugs, features, tasks, decisions and questions (evaluate the Review Panel and Jev) | open; no label; no assignee | 2026-12-01T08:04:12Z | 4 | 2026-12-01T08:33:56Z | "The owner wants one reusable complexity evaluator for bugs, features, tasks, decisions and questions, with its factors defined first, and wants to know whether the existing Review Panel can host it and whether a decision model (Jev) plus a small evidence-gathering LLM can score it." | none |

Board fields in the #949, #950, #755 and #771 rows come from the B8 read (2026-12-01T08:35:04Z to 08:35:12Z), not from the B1 read. "own register row": a row of the `register` section whose number column is exactly `#N` (awk over the table rows, 2026-12-01T08:36:56Z). Rows exist for #949, #950, #755, #771 and #901 only; #915, #916, #898, #963, #932, #942, #899 and #923 have none.

### 1b. Pull requests (18), all `base` `integration`, all `merged` true, all state closed

| PR | title | merge SHA | merged_at | updated_at | read time | role sentence (quoted from the body) | own register row |
|---|---|---|---|---|---|---|---|
| #968 | feat(issue-pipeline): one handoff record per worktree and full claim, coordinator-owned worker start (issue 949) | `54c4440c3ca0e366cc80448e38c91cb04aae0d74` | 2026-12-01T07:18:11Z | 2026-12-01T07:18:15Z | 2026-12-01T08:34:03Z | "Adds the handoff record and its CLI, the handoff steps for worktree and full claims, the launch guard change with its plugin mirror, and tests and docs." | none |
| #965 | feat(contract): S13 hook cap reached row and sweep sentence (issue 950, W9) | `358341a7af219a9b892eaa2d6e4e9b29c85ef892` | 2026-12-01T04:01:14Z | 2026-12-01T04:01:17Z | 2026-12-01T08:34:04Z | "Adds the S13 row to the worker contract and one sentence to the sweep paragraph so a cap_reached row is a trigger for one read-only probe, never proof of a stall." | none |
| #981 | feat(hooks): log-only worker-stop guard skeleton (issue 950, W1) | `1df36c3c1418f19bb0dc55432ce406b7b54aacc6` | 2026-12-01T07:18:32Z | 2026-12-01T07:18:50Z | 2026-12-01T08:34:04Z | "It only logs and never blocks or sends an Orca message; a mode file set to off always wins over the environment." | none |
| #977 | docs(troubleshoot): diagnose missing Orca Run rule and add remediation plan (issue 755) | `ded6fe01fd5de5428050bfabcfb63471c6a0cf88` | 2026-12-01T06:47:31Z | 2026-12-01T06:47:39Z | 2026-12-01T08:34:04Z | "No code change is applied here." (see the conflict note below the table) | none |
| #988 | fix(contract): require the exact closeout Task title in the Run rule (issue 755) | `a84c7af6f6fe8a329fb7b73c002e93ccd903abe4` | 2026-12-01T07:18:47Z | 2026-12-01T07:18:52Z | 2026-12-01T08:34:05Z | "The rule now requires the exact title, and the `run-rule` test pins it." | none |
| #978 | docs(design): coordinator route for closeout, unfinished work and cleanup (issue 771) | `4de943f2548fa7e88582ee2957aa4ef9982e88e9` | 2026-12-01T06:44:47Z | 2026-12-01T06:44:51Z | 2026-12-01T08:34:05Z | "Design for issue 771: what the coordinator does after a person says a pull request was merged." | none |
| #960 | docs(models): verified agent-file route and a valid four-model pilot (#915 part 2) | `b3e78e55b1a6994dcbbb945a3c7aea86a4e37e97` | 2026-12-01T00:47:25Z | 2026-12-01T00:47:25Z | 2026-12-01T08:34:06Z | "It settles by live test whether an Agent call can carry a ccsession id, records the supported route, re-checks what pull request #935 documented about that route, and runs a small role-eval pilot of four models with the proxy log's served-model line as proof." | none |
| #964 | test(models): enforce gateway effort limits found by a live 30-call test (#915) | `d6ce621bdf9a2480f56adb1a4b37ffd37ad2beb2` | 2026-12-01T04:01:00Z | 2026-12-01T04:02:30Z | 2026-12-01T08:34:06Z | "Part 3 of #915: the model-specific effort limits of acceptance criterion 4, tested live through the gateway and enforced in the alias policy test." | none |
| #972 | docs(models): prove and document every route onto a gateway model for agent calls (#915) | `3e9d48633421d43d9c35fc3304657978a431f5d7` | 2026-12-01T06:44:22Z | 2026-12-01T06:44:26Z | 2026-12-01T08:34:06Z | "Closes the two open items of the 1 Dec closeout note on issue 915 (the Decide module stays with issue 917)." | none |
| #979 | feat(agents): explicit model: inherit on the 32 agents with no model line (issue 916) | `5cc7a263a0aa1c0850661790b0e270b63b9dce3c` | 2026-12-01T06:45:12Z | 2026-12-01T06:45:16Z | 2026-12-01T08:34:11Z | "Part of issue 916 (not closing it)." | none |
| #969 | fix(workflow): pass --depth quick to the Wave 4 reflect call (issue 898) | `2f94f7e8c7b5c20b2e73a5f201f8f48f95c21ed0` | 2026-12-01T06:44:04Z | 2026-12-01T06:44:08Z | 2026-12-01T08:34:12Z | "Wave 4 now passes `--depth quick` to the reflect call when the workflow depth is quick (interactive and `--unattended`)." | none |
| #967 | feat(issue): check existing issues before /sc:issue --create posts (#963) | `7581984374cfdb926e0b6578f1f0a51a95da2150` | 2026-12-01T06:42:41Z | 2026-12-01T06:42:46Z | 2026-12-01T08:34:12Z | "Issue 963: `/sc:issue --create` now checks the repo's existing issues before it posts anything, at all three depths (quick, standard, deep)." | none |
| #983 | feat(ccsession): serve agent requests outside the role tier limit (issue 932) | `2a73fb8f47a82085aa9414a62ad45e3371536c50` | 2026-12-01T06:47:00Z | 2026-12-01T06:47:04Z | 2026-12-01T08:34:12Z | "A request that Claude Code makes for an agent is now served by any defined tier or named model, whatever the person's Coder role." | none |
| #966 | feat(issue-protocol): turn prompt suggestions off in worker worktrees (issue 942) | `2eba2d81fabbfcc8e437470500e4b21cbb446237` | 2026-12-01T04:01:56Z | 2026-12-01T04:01:59Z | 2026-12-01T08:34:13Z | "The worker worktree step writes .claude/settings.local.json with promptSuggestionEnabled false and CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION false before any agent starts, so a grey prompt suggestion is not read as typed input." | none |
| #959 | test(coordinator): simulated API-error detection and recovery run (issue 901 follow-up) | `a1b03269e51e0717eab0daab3d844475359968df` | 2026-11-30T23:07:02Z | 2026-11-30T23:07:02Z | 2026-12-01T08:34:13Z | "SIMULATED coordinator on a SIMULATED clock with a SCRIPTED local gateway." | S-252 |
| #986 | docs(complexity): complexity framework, evaluator evaluation and facts script (issue 923) | `2ca358630c7207abc2b5d966746c5e89cf22f7a3` | 2026-12-01T07:58:16Z | 2026-12-01T07:58:21Z | 2026-12-01T08:34:14Z | "Nothing is wired into any consumer: no skill, command, template or hook reads these scores, and no file of issues 721, 898, 899, 930 or 921 is changed." | none |
| #987 | docs(design): apply the owner's answers on closeout, unfinished work and cleanup (issue 771) | `488b1dda8dc1b39c30c3cefa7b7da0814eb8f369` | 2026-12-01T08:15:47Z | 2026-12-01T08:15:56Z | 2026-12-01T08:34:14Z | "Follow-up to pull request 978 (merged before the owner's answers were applied): this updates the issue 771 design to match them." | none |
| #990 | feat(issue): carry an issue's acceptance criteria into the plan so reflect can review against them (issue 899) | `6cc2e8291258e25d6fce531a72137ee8a7b0002e` | 2026-12-01T08:17:03Z | 2026-12-01T08:17:11Z | 2026-12-01T08:34:15Z | "**Decision:** the claim side and the plan-making step change; `/sc:reflect` changes no behavior (contract stays 1.9.0)." | none |

Pull request 962 (no issue by branch) and the three sync merges (`152858c72`, `8f4da1d36`, `510ee1f84`, no pull request number) were not read; the plan does not name them.

Conflict note, pull request #977 (read 2026-12-01T08:35:58Z, `gh api --paginate repos/IronbellyOrg/IronClaude/pulls/977/files`, files outside `.dev/`): its body says "No code change is applied here. The contract edit and its test are planned, not done." Its file list shows `modified src/superclaude/core/WORKER-CONTRACT.md +14/-0` and `modified tests/skills/test_worker_contract.py +13/-0`, so the merged pull request does change the contract and its test (`moved-cited-paths.md` credits commit `398f97689` to #977 for both paths). The body is stale against the diff; a later pass credits behavior to the diff and the `git blame` map, not to the body. Pull request #988 (same read time): `modified src/superclaude/core/WORKER-CONTRACT.md +1/-1`, `modified tests/skills/test_worker_contract.py +1/-0`.

<!-- PART2:SECTION-1-END -->

## 2. Sources the draft already cites by a register row: state and `updated_at` once

One `gh api repos/IronbellyOrg/IronClaude/issues/<n>` GET per source (blocks B1, B4, B5, B9). "recorded" is what the register row holds in its state column and its revision column; "row last read" is the last time written in the row's read-time column. "changed" means state or `updated_at` differs from the recorded value; "unchanged" means both are equal. All 25 sources are in repository IronClaude (the register rows say so; #822 and #824 have no row).

| issue | register row | state now | updated_at now | comments now | read time now | recorded state | recorded updated_at | row last read | verdict |
|---|---|---|---|---|---|---|---|---|---|
| #773 | S-38 | open | 2026-11-26T11:26:33Z | 2 | 2026-12-01T08:34:20Z | OPEN | 2026-11-26T11:26:33Z | 2026-12-01T06:18:38Z | unchanged |
| #775 | S-40 | open | 2026-11-26T11:26:36Z | 2 | 2026-12-01T08:34:21Z | OPEN | 2026-11-26T11:26:36Z | 2026-12-01T03:58:31Z | unchanged |
| #776 | S-39 | open | 2026-11-26T11:26:37Z | 2 | 2026-12-01T08:34:21Z | OPEN | 2026-11-26T11:26:37Z | 2026-12-01T03:32:31Z | unchanged |
| #777 | S-79 | open | 2026-11-28T16:33:18Z | 2 | 2026-12-01T08:34:21Z | OPEN | 2026-11-28T16:33:18Z | 2026-12-01T06:18:38Z | unchanged |
| #770 | S-41 | open | 2026-11-26T11:26:30Z | 2 | 2026-12-01T08:34:22Z | OPEN | 2026-11-26T11:26:30Z | 2026-11-29T03:33Z | unchanged |
| #771 | S-60 | open | 2026-12-01T07:23:49Z | 5 | 2026-12-01T08:33:52Z | OPEN | 2026-11-26T18:27:00Z | 2026-11-29T03:51Z | changed |
| #781 | S-44 | open | 2026-11-26T11:26:42Z | 2 | 2026-12-01T08:34:22Z | OPEN | 2026-11-26T11:26:42Z | 2026-11-29T03:33Z | unchanged |
| #727 | S-45 | open | 2026-11-26T11:26:14Z | 4 | 2026-12-01T08:34:23Z | OPEN | 2026-11-26T11:26:14Z | 2026-11-29T03:33Z | unchanged |
| #808 | S-118 | open | 2026-11-26T05:20:02Z | 1 | 2026-12-01T08:34:23Z | OPEN | 2026-11-26T05:20:02Z | 2026-11-29T04:42Z | unchanged |
| #794 | S-89 | open | 2026-11-26T05:19:49Z | 1 | 2026-12-01T08:34:24Z | OPEN | 2026-11-26T05:19:49Z | 2026-11-29T04:08Z | unchanged |
| #816 | S-125 | open | 2026-12-01T05:28:00Z | 4 | 2026-12-01T08:34:24Z | OPEN | 2026-11-28T16:33:23Z | 2026-12-01T03:58:31Z | changed |
| #824 | none | closed (a pull request, merged) | 2026-11-24T23:25:39Z | 4 | 2026-12-01T08:34:24Z | no row | no row | no row | n/a |
| #822 | none | open | 2026-12-01T07:55:17Z | 1 | 2026-12-01T08:34:30Z | no row | no row | no row | n/a |
| #774 | S-58 | open | 2026-12-01T05:19:53Z | 3 | 2026-12-01T08:35:23Z | OPEN | 2026-12-01T05:19:53Z | 2026-12-01T07:00:49Z | unchanged |
| #772 | S-53 | open | 2026-12-01T07:52:23Z | 2 | 2026-12-01T08:34:30Z | OPEN | 2026-11-26T18:26:44Z | 2026-12-01T06:48:24Z | changed |
| #823 | S-65 | open | 2026-11-26T05:19:37Z | 1 | 2026-12-01T08:34:31Z | OPEN | 2026-11-26T05:19:37Z | 2026-12-01T06:48:24Z | unchanged |
| #753 | S-61 | open | 2026-11-28T16:33:13Z | 2 | 2026-12-01T08:34:31Z | OPEN | 2026-11-28T16:33:13Z | 2026-12-01T02:56:17Z | unchanged |
| #818 | S-62 | open | 2026-12-01T08:19:13Z | 3 | 2026-12-01T08:34:31Z | OPEN | 2026-11-28T16:33:25Z | 2026-12-01T02:56:17Z | changed |
| #722 | S-42 | open | 2026-11-26T11:26:11Z | 3 | 2026-12-01T08:34:32Z | OPEN | 2026-11-26T11:26:11Z | 2026-11-29T03:33Z | unchanged |
| #698 | S-63 | closed `completed`, closed 2026-11-29T14:05:24Z | 2026-11-29T14:05:24Z | 5 | 2026-12-01T08:34:32Z | CLOSED `completed`, closed 2026-11-29T14:05:24Z | 2026-11-29T14:05:24Z | 2026-11-29T03:51Z | unchanged |
| #891 | S-43 | closed `completed`, closed 2026-11-30T19:28:33Z | 2026-11-30T19:28:33Z | 4 | 2026-12-01T08:34:33Z | CLOSED `completed`, closed 2026-11-30T19:28:33Z | 2026-11-30T19:28:33Z | 2026-11-29T03:33Z | unchanged |
| #957 | S-251 | open | 2026-11-30T21:09:22Z | 0 | 2026-12-01T08:34:33Z | OPEN | 2026-11-30T21:09:22Z | 2026-12-01T03:26:53Z | unchanged |
| #954 | S-250 | open | 2026-11-30T20:14:49Z | 0 | 2026-12-01T08:34:34Z | OPEN | 2026-11-30T20:14:49Z | 2026-12-01T04:56:42Z | unchanged |
| #949 | S-247 | open | 2026-12-01T07:23:53Z | 3 | 2026-12-01T08:33:51Z | OPEN | 2026-11-30T19:03:53Z | 2026-12-01T06:18:42Z | changed |
| #950 | S-248 | open | 2026-12-01T07:23:56Z | 5 | 2026-12-01T08:33:52Z | OPEN | 2026-12-01T04:46:10Z | 2026-12-01T04:56:19Z | changed |
| #755 | S-103 | open | 2026-12-01T07:23:45Z | 7 | 2026-12-01T08:33:52Z | OPEN | 2026-11-26T18:27:03Z | 2026-11-29T04:27Z | changed |

Count: the table has 26 lines: the 25 numbers the plan names for step 2, plus #755 (named only in step 1, but it has a register row, S-103, so its state is compared here too). 7 changed with a register row (#771, #816, #772, #818, #949, #950, #755), 17 unchanged with a register row (#773, #775, #776, #777, #770, #781, #727, #808, #794, #774, #823, #753, #722, #698, #891, #957, #954), 2 with no register row (#824, #822). 7 + 17 + 2 = 26.

Plan versus draft: the plan's list of sources "the draft already cites by a register row" includes #822 and #824, but the `register` section has no row with number `#822` or `#824` (awk over the number column, 2026-12-01T08:36:56Z). `grep -c -E '\b824\b'` over the whole draft gives 0 (2026-12-01T08:35:37Z), so #824 is not cited anywhere. #822 appears once, in the search-scope list at draft line 674 ("... #731, #775, #822, #655, #444): none is by title about a coordinator skill ..."), with no register row behind it. #824 (title "fix: make integration the base branch everywhere master was assumed") is a pull request: `pulls/824` read 2026-12-01T08:35:36Z gives state closed, `merged` true, merge SHA `4e35750e716ae01fc657b44362629a95e7f8061f`, merged_at 2026-11-24T23:25:39Z, base `integration`. The draft line numbers of this part (82, 87, 94, 237 and 254 are register rows; 384, 474, 576 and 674 are lines after the register section) are those of the D1 draft (2406 lines, the draft before Task 2 added register rows S-255 to S-265); in the current draft (2417 lines) every line after the register section is 11 lines later (384, 474, 576 and 674 read 395, 485, 587 and 685), and the lines of the register rows before S-255 do not move.

Register anomalies for pass D (no edit made here): rows S-43 (#891) and S-63 (#698) record a state and a close time (2026-11-30T19:28:33Z and 2026-11-29T14:05:24Z) that are later than every time in their read-time column (2026-11-29T03:33Z and 2026-11-29T03:51Z). The column does not hold the read that gave the recorded state. This read finds both equal to the recorded values (unchanged), so a later edit can add 2026-12-01T08:34:32Z (#698) and 2026-12-01T08:34:33Z (#891) to the column.

### 2a. What is new on the seven changed sources

Cause of each `updated_at` change, from the comment lists (B6) and the events (B7). Comment bodies are quoted at their start only; "closeout" comments carry the marker `<!-- sc:closeout pr=<n> verdict=not_done -->`.

| issue | recorded in register row | new since the row's last read | read time |
|---|---|---|---|
| #771 (S-60) | body and 2 comments | 3 new comments by ironbelly: 7301775446 (2026-12-01T05:26:37Z, "## Accuracy check for #771", verdict out_of_date, checked at `2eba2d81fabbfcc8e437470500e4b21cbb446237`); 7301775856 (2026-12-01T05:26:38Z, "## Claimed by @ironbelly"); 7304005301 (2026-12-01T07:23:48Z, closeout for pull request #978, `verdict=not_done`). Board now Status Spec, Iteration 3, Pipeline Full Submit, size M. | comments 2026-12-01T08:34:45Z; board 2026-12-01T08:35:12Z |
| #816 (S-125) | 2 comments (7149112370, 7183383505) | 2 new comments by ironbelly: 7301798993 (2026-12-01T05:27:59Z, "## Accuracy check for #816", verdict out_of_date, checked at `2eba2d81fabbfcc8e437470500e4b21cbb446237`); 7301799417 (2026-12-01T05:28:00Z, "## Claimed by @ironbelly", summary starts "Make `issue-watch status` read the audit log and exit non-zero after three cycle..."). Board now Status Spec, Iteration 3, Pipeline Full, no size. | comments 2026-12-01T08:34:46Z; board 2026-12-01T08:35:12Z |
| #772 (S-53) | 2 comments (7145753424, 7183243879) | no new comment (same two ids). Events by ironbelly: `issue_field_added` 2026-12-01T07:52:25Z and `project_v2_item_status_changed` 2026-12-01T08:01:42Z. Board now Status Spec, Iteration 3, Pipeline Full Submit, size M (the row records Status Backlog, Pipeline empty). | comments 2026-12-01T08:34:46Z; events 2026-12-01T08:34:54Z; board 2026-12-01T08:35:12Z |
| #818 (S-62) | body and 1 comment | 2 new comments by ironbelly: 7305161621 (2026-12-01T08:19:12Z, "## Accuracy check for #818", verdict out_of_date, checked at `488b1dda8`); 7305162098 (2026-12-01T08:19:13Z, "## Claimed by @ironbelly", summary starts "The issue asks the watcher to read the permission mode of the session its poll l..."). Board now Status Spec, Iteration 3, Pipeline Full Submit, no size. | comments 2026-12-01T08:34:46Z; board 2026-12-01T08:35:12Z |
| #949 (S-247) | body and 2 comments (accuracy check 7288787013, claim 7288787513) | 1 new comment by ironbelly: 7304006570 (2026-12-01T07:23:52Z, closeout for pull request #968, `verdict=not_done`). Board Status Backlog, no Iteration, no size (as recorded). | comments 2026-12-01T08:34:44Z; board 2026-12-01T08:35:12Z |
| #950 (S-248) | read 2026-12-01T04:56:19Z (Task 12), after comment 7301079891 (2026-12-01T04:46:09Z, closeout for #965) | 1 new comment by ironbelly: 7304007708 (2026-12-01T07:23:56Z, closeout for pull request #981, `verdict=not_done`). Board Status Backlog, no Iteration, no size (as recorded). | comments 2026-12-01T08:34:45Z; board 2026-12-01T08:35:12Z |
| #755 (S-103) | body and 3 comments (7132516268, 7137286315, 7183238714) | 4 new comments by ironbelly: 7301628476 (2026-12-01T05:18:11Z, "## Accuracy check for #755", verdict out_of_date, checked at `2eba2d81f`); 7301628752 (2026-12-01T05:18:12Z, "## Claimed by @ironbelly"); 7304002857 (2026-12-01T07:23:41Z, closeout for pull request #988, `verdict=not_done`); 7304004120 (2026-12-01T07:23:45Z, closeout for pull request #977, `verdict=not_done`). Board now Status Debug, Iteration 3, Pipeline Full Submit, size M (the row records Status Backlog). | comments 2026-12-01T08:34:45Z; board 2026-12-01T08:35:12Z |

Also moved without a register row: #822 (open, 1 comment, the same one as before: 7183385640, 2026-11-26T05:19:35Z): `updated_at` 2026-12-01T07:55:17Z from events `issue_field_added` 2026-12-01T07:55:19Z and `project_v2_item_status_changed` 2026-12-01T07:55:43Z; board now Status Plan, Iteration 3, Pipeline Full Submit, no size.

The six closeout comments (`issues/comments/<id>` GETs, 2026-12-01T08:34:54Z to 08:34:58Z), the words that decide what is left open, quoted from the start of each:

- #949 comment 7304006570 (pull request #968): "A pull request merged: IronbellyOrg/IronClaude#968 on 2026-12-01, by Ironbelly, commit 54c4440. The closeout checked whether this issue is done, and it is not yet." Remaining list: "the claim worker handles the claim steps and the worktree; the first agent is limited to setup (delivered in part by PR #968)"; "the claim hands over to the coordinator, which creates its own agent (delivered in part by PR #968)"; "the first agent writes a handoff document and then closes itself (delivered in part by PR #968)"; "the coordinator owns the only active work and the first agents are cleaned up (no pull request yet)". Why: "The handoff record and the claim steps are merged, but a manual claim leaves a handoff nobody can settle and a new attempt is refused. Follow-ups 984 and 985 are open." Close: "The issue stays open."
- #950 comment 7301079891 (pull request #965): remaining list, all "(no pull request yet)": a worker that ends a turn improperly is blocked with a short instruction; person sessions, coordinators, subagents, settled workers and uncertain state are not blocked; repeated Stop calls cannot loop or spam; crash, timeout, missing CLI and unreadable state fail open; log only rollout then enforcement with a tested kill switch. Why: "The merged change adds only the worker contract row for a cap reached signal. The Stop hook, its tests, the sweep read and the rollout are not built yet."
- #950 comment 7304007708 (pull request #981): first item "(no pull request yet)"; the other four "(delivered in part by PR #981)". Why: "The merged hook only logs and never blocks. Identity and delivery checks, the cap_reached row writer, the sweep read and the enforce mode are not built."
- #755 comments 7304002857 (pull request #988) and 7304004120 (pull request #977) carry the same remaining list: "the run-use switch question is answered by a test with disposable workers (no pull request yet)"; "the three existing Runs are consolidated or closed by a recorded owner decision (no pull request yet)". Why: "The contract rule and its test are merged, but the run-use test with disposable workers and the owner decision on the three existing Runs are not done."
- #771 comment 7304005301 (pull request #978): "the agreed post merge route is written in Issue pipeline duties (no pull request yet)"; "the trigger tells a merged pull request from one closed without merging (delivered in part by PR #978)"; "a not done result has a named recipient and a next step (delivered in part by PR #978)"; "the cleanup route keeps the command safety checks (delivered in part by PR #978)"; "rule tests cover the agreed route (no pull request yet)". Why: "Only the design document is merged. The rule in the worker contract and its tests are not built, and a revised design is still open as another pull request."

Register rows that need an extended read-time column or note (pass D does the edit): S-60, S-125, S-53, S-62, S-247, S-248 and S-103 (each changed; each also needs the new comment count and, for S-60, S-125, S-53, S-62, S-103, the board status above). S-58 (#774) needs the read times of block B9 (2026-12-01T08:35:23Z to 08:35:24Z) and of the board read B8 if a later text cites them. S-43 and S-63 need the correction noted above. S-69 (#901, read 2026-12-01T08:33:55Z, unchanged) and the other unchanged rows need a new time in the column only if a later edit writes that read; defect check (c) forbids writing a read time a row does not hold. No row exists for #822 or #824; #822 is cited once without a row, #824 is not cited, so pass D adds a row for #822 only if a gap text cites it, and none for #824.

New sources that a later task may cite and that have no row (kind, repo, number, state at the read time, `updated_at`, read time; rows from `S-255`, pass D numbers them): issues #915, #916, #898, #963, #932, #942, #899, #923 and pull requests #968, #965, #981, #977, #988, #978, #960, #964, #972, #979, #969, #967, #983, #966, #986, #987, #990 (all in section 1; pull request #959 has S-252). Issue #901 has S-69 and is unchanged.

## 3. Board count

Command (a GET, repository named by `--owner IronbellyOrg`): `gh project item-list 2 --owner IronbellyOrg --limit 1000 --format json`. Read 2026-12-01T08:35:04Z to 08:35:12Z, exit code 0, nothing on stderr.

- limit 1000; count of items returned 392; total (`totalCount`) 392; complete (count equals total and is below the limit).
- By repository (`.items[].content.repository`): IronClaude 375, Coder 9, IronOrca 5, IronOps 2, InfraDocs 1 (375 + 9 + 5 + 2 + 1 = 392).
- Old count: 332 (draft lines 237, 254, 384, 474 and 576 hold "count 332, total 332"), so +60. The count recorded by the Task 14 read of 2026-12-01T06:48:17Z to 06:48:24Z is 369 (draft lines 82, 87, 94 and the S-53 row), so +23 since that read.
- Draft line 237 (an older 332 read) says the board then held no item of the Coder repository and later one (Coder #544, S-149); the board now holds 9 Coder items. This read did not list them one by one beyond the per-repository count.

## 4. Issue #774 in full, with every comment

Reads: `gh api repos/IronbellyOrg/IronClaude/issues/774` (2026-12-01T08:35:23Z to 08:35:24Z) and `gh api --paginate repos/IronbellyOrg/IronClaude/issues/774/comments` (2026-12-01T08:35:24Z). The whole body (16350 characters, sha256 `bbad371438f4e873c4f7120daa1fd9dbd5e7b434d3e771c821cf5f3e988ee23b`) and the first two comments were printed and read in full; the third is quoted below.

Issue: "[FEATURE] Docs refresh for the issue watcher and coordinator: stale statements and one contradiction in the worker contract"; state open; created 2026-11-24T18:28:15Z; `updated_at` 2026-12-01T05:19:53Z (equal to the value S-58 records, so by GitHub's `updated_at` the body and the comments are as Task 14 read them); 3 comments; labels enhancement and issue-watch:trigger; assignee ironbelly; milestone rel-7.0.0.

Comments (3, all by ironbelly):

| id | created | updated | characters | sha256 of the body |
|---|---|---|---|---|
| 7145758278 | 2026-11-24T22:04:05Z | 2026-11-24T22:04:05Z | 2105 | `cd317054065aa91bdb1f7df998fc8eb95192b78149909ca0befeabf3d887f9f8` |
| 7183244983 | 2026-11-26T05:10:22Z | 2026-11-26T11:26:34Z | 192 | `13ddb30f43f9cb49bb307bd73b6f69d0172f0f086ab7f08913cf7dbbe55a3e81` |
| 7301654958 | 2026-12-01T05:19:42Z | 2026-12-01T05:19:42Z | 628 | `4b295f60ebc9555edafdd5307d81e5430c5a433d7272e654695809901c7f33a3` |

Comments created or updated after 2026-12-01T05:19:42Z: none (a jq filter on `created_at` and `updated_at` over the three comments printed nothing, 2026-12-01T08:35:24Z). The issue's `updated_at` of 05:19:53Z is 11 seconds after the comment.

Comment 7301654958, author ironbelly, created 2026-12-01T05:19:42Z, verbatim and in full (the four answers are the text after each question mark):

```
Open Questions:
- Is it right that your merged watcher and coordinator design stays as it is under owner ruling R38, and this issue only brings the text in line with it? YES
- Which contract line should govern a worker started for a watcher-claimed issue? Allow a restart of an exited worker on Orca's positive stall proof
- Could part A go in as one docs-only change set after you confirm part B? Yes
- Would you like the documents under .dev/releases/backlog/issue-watcher-zero-setup/ updated, or kept as the record of decisions made on the day? Kept, with a one-line note that later changes replaced rows R9, R17, R19 and R25
```

The four bullets match, in order, the four numbered questions of the body's Proposed Solution. Two readings that a later pass must not extend: (1) the answer to question 2 is the sentence "Allow a restart of an exited worker on Orca's positive stall proof". The body's own question 2 also offered "a small budget such as the existing 1 per 60 minutes and 2 per lineage, and reword line 303 to match" and "A stalled but live worker would still wait for the person"; the comment mentions none of the three. (2) Answers 3 and 4 are "Yes" and "Kept, with a one-line note that later changes replaced rows R9, R17, R19 and R25"; the comment does not say when part B is confirmed.

Other comments (read in full): 7145758278 is the backlog review of 2026-11-24 ("State: still-relevant", "Complexity / size: Medium / M", "Priority: P2"; its first next step: "Owner answers the four questions in the issue's Proposed Solution ... No work on B until then."; it records Coder PR 526 as "UNVERIFIED, other repository, not read" and "No open PR for 774"); 7183244983 is the findings-file link ("It is part of PR 861.").

Board fields of #774 (item `PVTI_lADODPJUp84Bo16jzhLjMCw` in the B8 read, 2026-12-01T08:35:04Z to 08:35:12Z): Status Plan; Iteration "Iteration 3" (iterationId `d2c335bc`, start 2026-11-23, duration 14 days); Pipeline "Full Submit"; size M; assignee ironbelly; milestone rel-7.0.0; labels enhancement and issue-watch:trigger; the item carries no Complexity value. Draft line 87 records the Task 14 read of 2026-12-01T06:48:17Z to 06:48:24Z as "Status Plan (Backlog at the Task 2 read, S-225), Pipeline Full Submit, Iteration 3, size M, assignee ironbelly": the board fields are unchanged.

Verdict for #774 (S-58): state, `updated_at`, comment list and board fields are unchanged since the row's last read (2026-12-01T07:00:49Z); the four answers read as the row's note already quotes them (the note's own text was not re-compared word by word in this pass).

<!-- PART2:END -->

## Gap by sub-claim table (feeds the change feed)

Part 1 of the table (pass C1) covers gap-1 to gap-6; its rows, its list of new sources and its read list follow unchanged. The draft line numbers in this table are those of the draft as it stood after Task 1 (the `D1` draft, sha256 begins `687b1e91`, 2406 lines); in the current draft (2417 lines, after Task 2 added register rows S-255 to S-265) every line after the `register` section is 11 lines later, and the rows are not renumbered.

# Gap by sub-claim table, part 1 (pass C1: gap-1 to gap-6)

Part file for Task 2 of the delta plan; pass D assembles the final section `Gap by sub-claim table (feeds the change feed)` from this file and the parts of passes C2 and C3. Nothing in the draft, the register, `evidence-moved.md`, the feed or `draft-hashes.txt` was edited by this pass.

- pin 1: `02076ed80ce47ac078d15bfacec47827b6722953`; pin 2: `6cc2e8291258e25d6fce531a72137ee8a7b0002e` (first lines of `moved-cited-paths.md`); baseline `44e877319`.
- Draft line numbers are those of `.dev/issues/761/gap-coverage-761.draft.md` as it stood after Task 1 (the `D1` draft, sha256 begins `687b1e91`, 2406 lines; the baseline of the plan was 2404 and Task 1 added two lines to the `header` section). In the current draft (2417 lines, after Task 2 added register rows S-255 to S-265) every line after the `register` section is 11 lines later. Sections (D1 line numbers): gap-1 lines 355 to 441, gap-2 443 to 538, gap-3 540 to 635, gap-4 637 to 721, gap-5 723 to 818, gap-6 820 to 899.
- `evidence-moved.md:N` below means the file `./artifacts/evidence-moved.md` at line N (hunk lists, blame maps and new text of Part 1; GitHub reads of Part 2). `R<n>` means a read made by this pass, listed at the end of the file. A pin 2 line number written as `path:line` is read with `git show 6cc2e8291258e25d6fce531a72137ee8a7b0002e:<path>`.
- How the rows were found: every line of the six sections was scanned (script, whole-token match) for the 25 moved paths by full path, by bare file name and by the path's own register ID `S-nn`, for the sources whose state changed (#771 and S-60, #816 and S-125, #772 and S-53, #818 and S-62, #949 and S-247, #950 and S-248, #755 and S-103) and for #774 and S-58, and again for rule IDs (`WC-16`, `WC-17`), `line <n>` cites of the contract and descriptions of a moved file. A hit of `SKILL.md` or `cli.py` was checked for which file it names (gap-4 line 662 names the proposed `sc-coordinator-protocol/SKILL.md`, not the moved `sc-issue-protocol/SKILL.md`). Gap lines that cite none of these are not rows, except the sub-claim lines.
- How a cited place was decided: each cited line number was mapped with `git diff -U0` from the commit the draft cites it at (baseline or pin 1) to pin 2, then the text at the old line and the mapped line at pin 2 were compared (R1). `unchanged` means the cited line is outside every old-side hunk, or inside one that leaves the quoted text standing, and the draft's assertion still holds; a line that only moved to a new number is `unchanged` and the new number is given. `changed` means the assertion as the draft states it for its own pin (baseline, or pin 1 where the sentence says "at the pin") is no longer true of the file or source at pin 2, or a count, list or search result the draft states for the pin differs at pin 2. A statement dated at the baseline with no pin sentence, whose conclusion still holds, is `unchanged` and the note says what pin 2 shows. A cite of a changed source is `changed` only where the draft's sentence about its state, board fields, comments or role differs from Part 2 of `evidence-moved.md`.
- Every `changed` row ends with "Later task:" and names the field of the entry and the correction.

Totals of this part: gap-1 19 rows (2 changed), gap-2 20 rows (1 changed), gap-3 40 rows (5 changed), gap-4 14 rows (2 changed), gap-5 25 rows (10 changed), gap-6 14 rows (1 changed); 132 rows, 21 changed.

#### gap-1

| draft line | claim or field | the draft's assertion (quoted, at most 200 characters) | fact at pin 2 (path:line at pin 2, or the GitHub read with its time) | verdict | evidence-file line |
|---|---|---|---|---|---|
| 368, 376 | G1.c1 | "setup of an issue for the watcher is done by clicking in GitHub (move the card out of Backlog, set Pipeline, assign, add the trigger label, set Approved). Live." | neither line cites a moved path, a changed source or #774 | unchanged (no such citation) | none: no citation |
| 369, 377 | G1.c2 | "Live as a proposal, not built: S-80 line 103 forbids it today" | `src/superclaude/commands/issue.md:104` at pin 2 (baseline :103) reads "- Write any issue field other than Complexity." under "**Will Not:**" (:101); the line only moved by one because PR #967 added a line at :99 | unchanged (text same, line moved to :104) | evidence-moved.md:474 (h10, pure addition at :99, blame :493) |
| 370, 378 | G1.c3 | "S-04 line 303: "post an issue write without that issue's grant row" is on the coordinator's Never list." | `src/superclaude/core/WORKER-CONTRACT.md:359` at pin 2 (the "Never:" bullet) still ends "post an issue write without that issue's grant row."; it also gained "move a Status backward" earlier in the list; line 378 cites S-04 line 57, now `src/superclaude/core/WORKER-CONTRACT.md:58` with the same text | unchanged (phrase still on the Never list, :359) | evidence-moved.md:568-574 (the bullet is outside every pin 1 to pin 2 hunk) |
| 362 | premise | "S-80 line 98: "On create: set the issue type and the Complexity field, apply only the mode label that already exists in the repo, and list everything it could not set."" | `src/superclaude/commands/issue.md:98` same text at pin 2; the "Create labels, issue types, issue fields, ClickUp tasks, or interact with any repository other than `origin`." line (baseline :102) is `:103` and "Write any issue field other than Complexity." (baseline :103) is `:104`; `src/superclaude/skills/sc-issue-protocol/refs/labels.md:43` (S-82 line 43, the Complexity POST step) same text; "the skill file and `refs/create.md`" were still not read line by line (SKILL.md has 23 hunks, UNVERIFIED) | unchanged | evidence-moved.md:474-475, :1107-1108, :719-741 |
| 363 | premise | "A search of `src` for `--add-label`, `addLabelsToLabelable`, `item-edit`, `item-add`, `addProjectV2ItemById` and `updateProjectV2ItemFieldValue` finds one write, S-11 line 124" | R2.1: same six patterns over `src` at pin 2 print 2 lines, `src/superclaude/cli/issue_pipeline/complete.py:148` (the Status write) and `src/superclaude/hooks/scripts/launch-level-guard.sh:75` (refusal text naming `gh project item-edit`); R2.2: `--add-assignee` at `src/superclaude/skills/sc-issue-protocol/refs/claim.md:49` (same text, same line) and `SKILL.md:87`, `:100`, `:189`. Note for the later task: the folder `src/superclaude/skills/sc-issue-protocol/scripts/` (S-84) holds nine files at pin 2, the three the draft names plus `candidate_overlap.py`, `comment_scan.py`, `fetch_candidates.py`, `find_related_comment.py`, `issue_criteria.py`, `validate_related_issues.py` (contents of the six not read, UNVERIFIED); the draft's sentence is dated at the baseline and its conclusion holds | unchanged (baseline statement, conclusion holds) | evidence-moved.md:1142-1154 (orca_worktree.py hunks); R2.1, R2.2, R2.12 |
| 364 | premise | "and the Status must be one of Research, Spec, Plan or Debug (line 181)" | `docs/designs/issue-watcher-setup.md:181` at pin 2 reads "in one of the allowed statuses (Research, Spec, Plan, Implement or Debug; Backlog, Ready, In progress, In review and Done never act ..." (hunk `@@ -181 +181 @@` between baseline and pin 2, found in R1; the pin 1 to pin 2 diff of this file has only the addition at :715). Lines :166, :167, :168, :171, :172 same text, same numbers | changed: the Status list of line 181 holds five Statuses (Implement added). Later task: gap-1 `premise`, the third bullet (hand steps today): name Implement as the fifth allowed Status at `docs/designs/issue-watcher-setup.md:181` (S-16) | evidence-moved.md:118 (only hunk is the addition at :715; the :181 change is from R1) |
| 365 | premise | "S-04 line 57 (decision D2, "amended 2026-11-17 by the owner"): "other owner records, such as a grant row or a pass record, are likewise given by the owner in chat" | `src/superclaude/core/WORKER-CONTRACT.md:58` at pin 2, same text (hunk h1 adds one line at :23 and shifts it by one) | unchanged (line moved to :58) | evidence-moved.md:568 |
| 383 | premise | "the others are neighbours of other gaps, such as #772, #775, #753, #722, #698, #900, #721, #789, #808, #918 and #924" | #772 is named only as a title neighbour with no state; Part 2 reads #772 open, `updated_at` 2026-12-01T07:52:23Z, board Status Spec (read 2026-12-01T08:34:30Z) | unchanged (title mention, no state claimed) | evidence-moved.md:2073 |
| 397 | cover items | "the grant row stays an owner's gate, given in chat" (row of S-03 line 105 and S-04 line 57) | `src/superclaude/core/WORKER-CONTRACT.md:58` same text as S-04 line 57 | unchanged | evidence-moved.md:568 |
| 398 | cover items | "its story and the E2B epic make #773 a caller of one Pipeline default in `claim.md`" | a statement about what #721's story says; `src/superclaude/skills/sc-issue-protocol/refs/claim.md` has 15 hunks at pin 2 but the sentence is about #721's text, not about a line of the file | unchanged (statement about another source) | evidence-moved.md:966-980 |
| 402 | state | "finds the same Status write, now `src/superclaude/cli/issue_pipeline/complete.py:148`, and the guard's refusal text that names `item-edit`, so it still finds no setup writer." | R2.1 at pin 2: the same two lines; `src/superclaude/hooks/scripts/launch-level-guard.sh:75` is the same line number as at pin 1 (the guard's two pin 2 hunks are at :458 and :462) | unchanged | evidence-moved.md:688-689 |
| 409 | remaining | "the trigger label has to come before `Approved` (S-16 line 168: "An approval that is not strictly later than the trigger label event is skipped as `approval_before_trigger`.")" | `docs/designs/issue-watcher-setup.md:168` at pin 2, same text and number | unchanged | evidence-moved.md:118 |
| 416 | story mapping | "S-86 line 203 ("the Pipeline default is computed in one named place in `claim.md` that #773 calls")" | a quotation of S-86, not a claim about a line of the file | unchanged (quotation of another source) | none: not a cite of a line |
| 421 | simplification | "S-16 line 184: "a person with write access can raise a Pipeline from `None` to `Full Submit` after the approval and the watcher launches it"" | `docs/designs/issue-watcher-setup.md:184` at pin 2, same text and number | unchanged | evidence-moved.md:118 |
| 422 | simplification | "The recording rule is the contract's (S-04 line 57: "other owner records, such as a grant row or a pass record, are likewise given by the owner in chat" | `src/superclaude/core/WORKER-CONTRACT.md:58` at pin 2, same text | unchanged (line moved to :58) | evidence-moved.md:568 |
| 423 | simplification | "which is what #818 would flag or refuse and what #722 calls unprovable" | a quotation of K-4; Part 2: #818 open, `updated_at` 2026-12-01T08:19:13Z, two new comments (accuracy check, verdict out_of_date, and a claim), board Status Spec, Pipeline Full Submit (read 2026-12-01T08:34:31Z); the draft says nothing about #818's state, comments or board | unchanged (quotation, no state claimed) | evidence-moved.md:2076, :2101 |
| 424 | simplification | "that requirement comes from the contract (S-04 line 57, for owner records) and from #776's own questions" | `src/superclaude/core/WORKER-CONTRACT.md:58` at pin 2, same text | unchanged (line moved to :58) | evidence-moved.md:568 |
| 432 | owner decision | "the per-issue grant stays the owner's yes in chat, recorded by the agent as the contract says" | the same rule, `src/superclaude/core/WORKER-CONTRACT.md:58` at pin 2 | unchanged | evidence-moved.md:568 |
| 440 | re-check when | "`src/superclaude/commands/issue.md:98` to `:103` and `refs/labels.md` are unchanged at the pin (`git diff -U0 44e877319 <pin>`, 2026-12-01T06:19:07Z, S-253)" | at pin 2 `src/superclaude/commands/issue.md` has 12 hunks between pin 1 and pin 2, among them :97 (PR #968), a new line :99 "On create: check the existing issues first ... record Blocked by and Blocks relationships" (PR #967) and :102 (PR #968); `src/superclaude/skills/sc-issue-protocol/refs/labels.md` has hunks at :56 and :64 (PR #967); `src/superclaude/skills/sc-issue-protocol/refs/claim.md` has 15 hunks (PR #966 at :124 to :128, PR #968, PR #990 at :66, :67, :83, :168); the pin 1 line :139 about `continue.md` is replaced by the handoff text, `continue.md` now at `refs/claim.md:152`. None of it sets up one of the five items (issue.md:99 and labels.md:56 to :65 record dependency links of `--create`) | changed: "unchanged at the pin" holds for pin 1 only, and the trigger "a pull request changes issue.md lines 98 to 103, refs/claim.md, refs/labels.md" fired again. Later task: gap-1 `re-check when`, the sentence "Fired after the baseline": add the pin 2 firings with PR #967 (issue.md :99, labels.md), PR #968 (issue.md :97, :102, claim.md), PR #966 and PR #990 (claim.md) from the blame maps, and say none sets up an issue | evidence-moved.md:465-476, :482-495, :966-980, :988, :996-998, :1107-1108 |

#### gap-2

| draft line | claim or field | the draft's assertion (quoted, at most 200 characters) | fact at pin 2 (path:line at pin 2, or the GitHub read with its time) | verdict | evidence-file line |
|---|---|---|---|---|---|
| 457, 465 | G2.c1 | "the routine is by design a chat yes recorded by an agent (S-04 line 57) with nothing that describes the steps" | `src/superclaude/core/WORKER-CONTRACT.md:58` at pin 2, same text; line 465 cites no moved path | unchanged (line moved to :58) | evidence-moved.md:568 |
| 458, 466 | G2.c2 | "a thin skill for the claim approval: onboard an issue, give a plain summary, take the person's yes, no or feedback, then set the approval. Live as a proposal, not built." | neither line cites a moved path, a changed source or #774 (#722 and #776 are not changed sources) | unchanged (no such citation) | none: no citation |
| 459, 467 | G2.c3 | "For the plan stage the contract path exists (WC-17 and `check-approval`)" and "The plan half has the contract path today (S-04 line 59)" | WC-17 is `src/superclaude/core/WORKER-CONTRACT.md:60` at pin 2 (baseline :59), same text; `check-approval` is `@issue_pipeline_group.command("check-approval")` at `src/superclaude/cli/issue_pipeline/cli.py:81` | unchanged (line moved to :60) | evidence-moved.md:568, :377-380 |
| 450 | premise | "none is named `approve`. `check-approval` only checks: its docstring (line 90) reads "Print ok or a closed refusal for the approval LINE against the plan files."" | `src/superclaude/cli/issue_pipeline/cli.py:94` at pin 2, same docstring; the commands at pin 2 are 16 (R2.6: plan-hash :66, check-approval :81, init :101, adopt-create :113, adopt-mark :122, handoff-create :166, handoff-show :263, handoff-mark :276, record-create :313, record-show :340, record-mark :358, release-worker :379, complete :421, advance :464, stage-status :641, claim-status :751), none named `approve`; R2.3: no file name with "approv" under skills, commands, agents or `plugins/superclaude`; R2.4: the draft's `approve` pattern over `src/superclaude/cli` gives 4 lines (`stage_predicates.py:19`, `cycle.py:389`, `defaults.py:5`, `observe/fixtures/base.json:6`), no verb; R2.5: the same 2 prose lines | unchanged (list is dated at the baseline, conclusion holds at pin 2) | evidence-moved.md:377-380 (the pin 1 to pin 2 hunks are additions at :9, :11, :27 and :139 to :312; the baseline decorators at :62 to :409 are at :66 to :641); R2.3 to R2.6 |
| 451 | premise | "S-81 line 61: the Wave 4 worker "always writes `<D>/issue-summary.md` from `templates/issue-summary.md`" | `src/superclaude/skills/sc-issue-protocol/refs/claim.md:61` same text; Wave 3 `--add-assignee @me` at `:49` same; "Do not run any of the steps of `next-steps.md` (B2)" (baseline :85) is `:87`; the comment lines 89 to 93 are `:95` to `:99`, same text | unchanged | evidence-moved.md:966-980 (first hunk is at :66) |
| 452 | premise | "the runbook step for the claim approval (S-16 line 168): "as one of the approvers, set the issue field `Approved` to `Yes`" | `docs/designs/issue-watcher-setup.md:168` same text and number; S-04 line 59 (WC-17) is `src/superclaude/core/WORKER-CONTRACT.md:60`, S-04 line 300 ("On approval write the row, then `reply` ...") is `:351`, both same text; `cli.py:329` (pin 1, the approver set minus `approval_excluded_ids`) is `src/superclaude/cli/issue_pipeline/cli.py:506`, same text | unchanged | evidence-moved.md:118, :568-574, :377-380 |
| 454 | premise | "`Plan approval:` at `worker-brief.txt:12` (S-13) confirmed; the all-stage pin at `tests/issue_pipeline/test_brief.py:279-288` (S-92) confirmed ... `WORKER-CONTRACT.md` line 57 (chat pattern) and line 59 (WC-17) confirmed" | `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:14` "Plan approval: after writing the plan, follow rule WC-17 in ~/.claude/WORKER-CONTRACT.md before any further step." (moved by 2); `tests/issue_pipeline/test_brief.py:339` to `:348`, same ten lines (moved by 60); `src/superclaude/core/WORKER-CONTRACT.md:58` and `:60` same text | unchanged (all moved to new numbers, text same) | evidence-moved.md:426-427, :1352-1354, :568 |
| 485 | cover items | "`approval_excluded_ids` subtracted (`cli.py:329`) (S-253)" (the #698 row) | `src/superclaude/cli/issue_pipeline/cli.py:506` at pin 2, same text; #698 is CLOSED `completed`, unchanged (read 2026-12-01T08:34:32Z) | unchanged | evidence-moved.md:377-380, :2078 |
| 494 | cover items | "the contract text and SEC-08 (S-04 lines 57, 59, 300; S-47 lines 297, 303)" | `src/superclaude/core/WORKER-CONTRACT.md:58`, `:60`, `:351` at pin 2, same text | unchanged | evidence-moved.md:568-574 |
| 496 | state | "approvers file only (`stage_predicates.py:131` to `:139`) and `approval_excluded_ids` subtracted (`cli.py:329`) (S-253)" | `src/superclaude/cli/issue_pipeline/cli.py:506` same text; #776 is OPEN, `updated_at` 2026-11-26T11:26:37Z, 2 comments (read 2026-12-01T08:34:21Z), unchanged | unchanged | evidence-moved.md:377-380, :2061 |
| 502 | remaining | "the runbook order is label first, then `Approved` (S-16 line 168)" | `docs/designs/issue-watcher-setup.md:168` same text | unchanged | evidence-moved.md:118 |
| 512 | simplification | "The runbook is looser (S-16 line 182: "An edit to the issue body or title, or a comment by anyone other than the watcher's own login," | `docs/designs/issue-watcher-setup.md:182` same text and number | unchanged | evidence-moved.md:118 |
| 514 | simplification | "The route is WC-17 (S-04 line 59: "**WC-17. Plan approval is the reply to the worker's own ask.**") and the coordinator's step (S-04 line 300" | `src/superclaude/core/WORKER-CONTRACT.md:60` and `:351` at pin 2, same text | unchanged (lines moved) | evidence-moved.md:568-574 |
| 515 | simplification | "R38 (C) ("One standing coordinator per project"): the suggestion does not say who sends the plan reply to the worker; S-04 line 300 gives it to the coordinator" | `src/superclaude/core/WORKER-CONTRACT.md:351` same text | unchanged (line moved to :351) | evidence-moved.md:568-574 |
| 525 | owner decision | "as WC-17 has it today ("(2) asks once with the plan path, the file list and the plan hash", `WORKER-CONTRACT.md:59`, the same text at the pin, S-253)" | `src/superclaude/core/WORKER-CONTRACT.md:60` at pin 2, same text | unchanged (line moved to :60; a pin 2 beside-citation may be added) | evidence-moved.md:568 |
| 528 | owner decision | "(b) the plan approval only: the skill covers the plan stage on the existing WC-17 path" | WC-17 is `src/superclaude/core/WORKER-CONTRACT.md:60`, same text | unchanged | evidence-moved.md:568 |
| 530 | owner decision | "(d) neither: both stay chat-and-record work as the contract describes (S-04 line 57)" | `src/superclaude/core/WORKER-CONTRACT.md:58` same text | unchanged | evidence-moved.md:568 |
| 532 | owner decision | "#957's case on #949: "The owner answered the same question twice for what is one plan stage."" | a quotation of #957's text; Part 2 reads #949 open, `updated_at` 2026-12-01T07:23:53Z, 3 comments (one new closeout comment for PR #968), board Status Backlog (read 2026-12-01T08:33:51Z); the draft states nothing about #949's state here | unchanged (quotation, no state claimed) | evidence-moved.md:2008, :2102 |
| 533 | owner decision | "the plan approval already has a checked route (S-04 line 59 and the `check-approval` command)" | `src/superclaude/core/WORKER-CONTRACT.md:60` and `src/superclaude/cli/issue_pipeline/cli.py:81` same | unchanged | evidence-moved.md:568, :377-380 |
| 537 | re-check when | "and `worker-brief.txt:12` (`git diff --stat 44e877319 02076ed80ce47ac078d15bfacec47827b6722953 --` over `worker-brief.txt`, `brief.py`, `test_brief.py`, ... prints nothing)" | between pin 1 and pin 2 PR #968 changed `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` (lines 1 to 9 and a new `[launch]` row at :33 to :35), `src/superclaude/cli/issue_pipeline/brief.py` (7 hunks) and `tests/issue_pipeline/test_brief.py` (3 hunks), so that diff no longer prints nothing; line 12's text is unchanged (now :14); the verbs added to `src/superclaude/cli/issue_pipeline/cli.py` are `handoff-create` (:166), `handoff-show` (:263) and `handoff-mark` (:276), none named `approve`; `refs/claim.md` lines 55 to 61 are unchanged | changed: the "Did not fire" sentence is false at pin 2 for the three files, and the trigger "a pull request changes the issue-pipeline commands in `cli.py`" fired again. Later task: gap-2 `re-check when`, "Fired after the baseline" and "Did not fire": add PR #968 for `worker-brief.txt`, `brief.py`, `test_brief.py` and the three new verbs, keep that `worker-brief.txt:12` text and `claim.md:55-61` are unchanged | evidence-moved.md:377-380, :426-427, :1352-1354, :295-301, :433-434, :1360-1362 |

#### gap-3

| draft line | claim or field | the draft's assertion (quoted, at most 200 characters) | fact at pin 2 (path:line at pin 2, or the GitHub read with its time) | verdict | evidence-file line |
|---|---|---|---|---|---|
| 557, 566 | G3.c1 | "(`refs/chains.md:34` and `:35`, `complete.py:78` to `:89`, `WORKER-CONTRACT.md:322`; PR #944, S-243)" and "(`refs/chains.md:29` and `:33` to `:37`, S-253)" | `src/superclaude/skills/sc-issue-protocol/refs/chains.md:36` and `:37` (spec, plan, implement; plan, implement at levels full and full submit), `:31`, `:35` to `:39`, same text (moved by 2); `src/superclaude/core/WORKER-CONTRACT.md:356` ("Stage progress ... `advance`") same text; `cli.py:307` is `src/superclaude/cli/issue_pipeline/cli.py:484` same; row 566 on #943 (contract part not in place): the three bullets `:356` to `:358` are outside every hunk | unchanged | evidence-moved.md:934-935, :568-574 |
| 558, 567 | G3.c2 | "the four passages are unchanged (`worker-brief.txt:17`, `WORKER-CONTRACT.md:314`, `issue-watcher-status-pipelines.md:66` and `:80`, S-253)" | `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:19` "Relaunch: In review fails the project check, so after the coordinator's move to In review a relaunch needs the owner to move the Status back to an allowed value." same; `src/superclaude/core/WORKER-CONTRACT.md:330` ends with the same relaunch sentence; `docs/designs/issue-watcher-status-pipelines.md:66` and `:80` same text and numbers | unchanged (the relaunch sentence is in all four places; see line 600 for the contract line itself) | evidence-moved.md:426-427, :573, :141 |
| 559, 568 | G3.c3 | "an Implement claim at level full runs /sc:implement (launch.py:36 and :44, predicates.py:321, launch-prompt.md:59 to :60, S-253)" and "at level `worktree` the send is a coordinator duty in text (`WORKER-CONTRACT.md:324`)" | `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:59` and `:60` (block `implementfull`) and `:56`, `:57` (worktree) same text, same numbers (only :16 changed); `src/superclaude/core/WORKER-CONTRACT.md:358` ("Continuation of Implement") same text | unchanged | evidence-moved.md:1289 (h1 at :16 only), :568-574 |
| 560, 569 | G3.c4 | "(a) is the suggestion as a question ... At the pin that chain is in code (PR #944, S-243) and #891 is CLOSED `completed` (S-43), while #772 (a) still has no answer (S-53)" | #772 has no new comment (the same two ids), so (a) and (b) still have no answer (read 2026-12-01T08:34:46Z); #891 CLOSED `completed`, unchanged | unchanged (the lines cite #772 for the missing answer, which still holds) | evidence-moved.md:2100, :2079 |
| 547 | premise | "At the pin (S-253; PR #944, S-243): `END_STATUS` maps five Statuses ... (`refs/chains.md:34` and `:35`; block `planfull`, `launch-prompt.md:53` to `:54`)" and "S-13 lines 24 to 26" | `refs/chains.md:36`, `:37` (moved by 2); `launch-prompt.md:53` and `:54` same numbers and text; `worker-brief.txt:26` to `:28` (baseline :24 to :26) same Command lines; S-17 line 15 (baseline "All four Status pipelines") is dated at the baseline and already read as five at pin 1 | unchanged | evidence-moved.md:934-935, :1289, :426-427 |
| 548 | premise | "the coordinator runs it when it reads the agent's `stage.md` (`WORKER-CONTRACT.md:322`), which the agent writes at the start of every stage (`launch-prompt.md:24`)" | `src/superclaude/core/WORKER-CONTRACT.md:356` same text; `launch-prompt.md:24` same line and text; `cli.py:307` is `cli.py:484`; S-04 line 300 is `:351` ("then mirror the label and Status;"), S-04 line 302 is `:353` ("only `succeeded` moves the Status, to In review") | unchanged | evidence-moved.md:568-574, :1289, :377-380 |
| 550 | premise | "At the pin all four still say it (S-253: `worker-brief.txt:17`, a file PR #944 did not change; `WORKER-CONTRACT.md:314`, the last sentence of the "Status to command" duty;" | all four sentences still stand at pin 2: `worker-brief.txt:19`, `WORKER-CONTRACT.md:330` (last sentence: "so a relaunch needs the owner to move the Status back to an allowed value, because In review fails the project check."), `issue-watcher-status-pipelines.md:66` and `:80` | unchanged | evidence-moved.md:426-427, :573, :141 |
| 551 | premise | "S-13 lines 6 and 7: "No row runs /sc:implement, /task, a commit or a push."" and "the worker brief has no implement row (`WORKER-CONTRACT.md:314`)" | `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:7` to `:9` at pin 2 (PR #968, header lines 1 to 9 replace old 1 to 7) read "The four level none rows run no /sc:implement, /task, a commit or a push, and the debug row has no --fix. The launch row (governed levels) runs the chain of the rendered launch prompt, which can include /sc:implement"; a `[launch]` row sits at `:33` to `:35`; the contract still says no brief row exists for Implement at level none (`WORKER-CONTRACT.md:330`); `launch-prompt.md:56`, `:57`, `:59`, `:60` and `WORKER-CONTRACT.md:358` same | changed: the quoted "No row runs /sc:implement" no longer stands in the file, and the brief now has a launch row that can run it at governed levels. Later task: gap-3 `premise`, the bullet "no column runs the build": add "at pin 2" with `worker-brief.txt:7` to `:9` and `:33` to `:35` (PR #968), keep the baseline quote | evidence-moved.md:426-427, :433-434, :438-456 |
| 553 | premise | "#772 Problem 2 says "Every level above None is switched off today: `GOVERNED_LEVELS_ALLOWED = False`"" | a quotation of #772's body; Part 2 reads #772 with no new comment (read 2026-12-01T08:34:30Z) | unchanged (quotation) | evidence-moved.md:2073, :2100 |
| 562 | coverage | "Every live row is capped at `partly` by K-3: #772 question (a) is open (S-53) and #891 specifies the opposite chain" | #772 still open with the same two comments, no answer (read 2026-12-01T08:34:46Z) | unchanged | evidence-moved.md:2100 |
| 571 | decided cover | "761.md:34 says #772 is "outside this planning set" (read now: OPEN, Iteration 3, story file S-29)" | #772 is open, board Iteration 3 (Status now Spec, Pipeline Full Submit) | unchanged (the sentence states OPEN and Iteration 3, both still true) | evidence-moved.md:2073, :2100 |
| 574 | search | "#930, #924, #918, #891, #807, #791, #789, #777, #772, #734, #733, #731, #721, #601, #572, #465" | a title list of a dated search, #772 named without state | unchanged | evidence-moved.md:2073 |
| 577 | search | "a story file exists for #772 (S-29) and for none of #891, #918, #689, #924" | a dated read of the baseline tree, no moved path | unchanged | none: no moved path |
| 584 | cover items | "Iteration 3, Status Backlog, size M, assignee ironbelly, labels enhancement and issue-watch:trigger; OPEN; updatedAt 2026-11-26T18:26:44Z" | Part 2 (read 2026-12-01T08:34:30Z): #772 open, `updated_at` 2026-12-01T07:52:23Z, 2 comments (same ids 7145753424 and 7183243879), events `issue_field_added` 2026-12-01T07:52:25Z and `project_v2_item_status_changed` 2026-12-01T08:01:42Z by ironbelly; board (read 2026-12-01T08:35:04Z to 08:35:12Z) Status Spec, Iteration 3, Pipeline Full Submit, size M | changed: board Status, Pipeline and `updated_at` differ; comments and the missing answers do not. Later task: gap-3 `cover items`, the #772 row (and S-53): replace the board fields and the `updatedAt`, keep the state `planned-scheduled` (no source read says built or answered) | evidence-moved.md:2073, :2100 |
| 586 | cover items | "UI-28 (body): "launch prompts do not gain `--unattended`, and the pipeline's closed worker brief keeps its four rows (an implement row is item B8)."" | a quotation of #733's body; the `[launch]` row of `worker-brief.txt:33` to `:35` at pin 2 is PR #968's, not #733's | unchanged (quotation of another source) | evidence-moved.md:426-427 |
| 588 | cover items | "a Full Submit claim at Spec or Plan runs on to `/sc:implement` (`refs/chains.md:34` and `:35`, S-253; PR #944, S-243)" | `refs/chains.md:36` and `:37` same text | unchanged | evidence-moved.md:934-935 |
| 589 | cover items | ""Do not edit the "Status to command" bullet or the Full Submit push rule." (that bullet holds the false sentence, #772 owns it)" | a quotation of #918; for information, PR #968 edited both bullets at pin 2 (`WORKER-CONTRACT.md:330` and `:279`), the false sentence itself is unchanged | unchanged (statement about what #918 says and who owns the sentence) | evidence-moved.md:571, :573, :585, :587 |
| 590 | cover items | "body, the file list (it changes `launch.py`, `issue-watcher-status-pipelines.md`, `issue-watcher-setup.md`, `issue-watcher.md`, `claim.md`, `issue.md` among others)" | the file list of a merged pull request read in the past; not a claim about pin 2 | unchanged | none: historical file list |
| 592 | cover items | ""merge order for `claim.md` is #774, then #721, then #773 and #891"" | a quotation of S-86 line 203; #774 open, `updated_at` 2026-12-01T05:19:53Z, 3 comments, equal to the row S-58 (read 2026-12-01T08:35:23Z) | unchanged | evidence-moved.md:2072, :2133-2143 |
| 595 | state | "still none at the re-read of 2026-12-01T02:07:20Z, S-53" and "`WORKER-CONTRACT.md:322`; the only caller of `advance` in code is the CLI verb, `cli.py:307`" | #772 has no answer at the pin 2 read (2026-12-01T08:34:46Z); `WORKER-CONTRACT.md:356` and `cli.py:484` same text; the E2B quotation of #774 is unchanged | unchanged | evidence-moved.md:2100, :568-574 |
| 598 | remaining | "Not in code: a chain from Research (`refs/chains.md:33`); a caller of `advance` other than the coordinator's duty in text (`WORKER-CONTRACT.md:322`, `cli.py:307`)" | `refs/chains.md:35` (research alone), `WORKER-CONTRACT.md:356`, `cli.py:484`, all same text | unchanged | evidence-moved.md:934-935 |
| 599 | remaining | "the chain from Spec runs inside one agent run (`refs/chains.md:34` and `:35`)" | `refs/chains.md:36` and `:37` same text | unchanged | evidence-moved.md:934-935 |
| 600 | remaining | "none is edited at the baseline or at the pin (`worker-brief.txt:17`, `WORKER-CONTRACT.md:314`, `issue-watcher-status-pipelines.md:66` and `:80`, S-253)" | at pin 2 `src/superclaude/core/WORKER-CONTRACT.md:330` (old :314) is edited by PR #968 (the sentence about the other levels, now "started by the coordinator through the Handoff duty"), but its last sentence, the relaunch sentence, is unchanged; the other three passages are unchanged | changed (minor): "none is edited" is no longer exact for the contract line. Later task: gap-3 `remaining`, the bullet on the four relaunch passages: say the relaunch sentence is unchanged in all four at pin 2 and that PR #968 edited other text of the contract line (`:330`) | evidence-moved.md:573, :587, :635 |
| 603 | remaining | "#772's Problem 2 and Problem 3 (what Full means, the Worktree against Plan wording) belong to gap 10" | a statement about where an issue's problems are decided | unchanged | none: no moved path state |
| 606 | story mapping | "#772 (b) still decides whether that code stays." | #772 (b) still has no answer (no new comment) | unchanged | evidence-moved.md:2100 |
| 607 | story mapping | "#772 (761.md:34): `partly`. Limiting sentences: "Each problem is a question for the owner, not a verdict."" | a quotation of #772's body; no new comment | unchanged | evidence-moved.md:2100 |
| 610 | simplification | "#772 is OPEN with no answer (S-53)" and "Read at 2026-11-29T07:35Z: #772 and #891 are OPEN and their `updatedAt` values (2026-11-26T18:26:44Z and 2026-11-26T19:22:35Z)" | the first sentence is true at pin 2; the second is a read dated 2026-11-29, #772's `updated_at` is now 2026-12-01T07:52:23Z | unchanged (dated read; no answer) | evidence-moved.md:2073, :2100 |
| 612 | simplification | "S-04 line 302: "It posts one result comment per run"" | `src/superclaude/core/WORKER-CONTRACT.md:353` ("Completion") same sentence | unchanged (line moved to :353) | evidence-moved.md:568-574 |
| 613 | simplification | "S-04 line 246 already lets the Full Submit launched agent push its feature branch on a go that is given before the commits exist" | `src/superclaude/core/WORKER-CONTRACT.md:279` (baseline :246) keeps the quoted sentences ("the owner's Pipeline value plus an approval in the `Approved` field is the go for that issue only", "it never covers a merge, a force push ...") and gains "The go for level `full-submit` is not given to a governed work agent (section 1) until the owner approves amendment A5, so a `full-submit` start is refused until then."; the contract's H3 step refuses a `full-submit` start with `blocked:submit-not-authorized` (`:337`); both are PR #968 | changed: at pin 2 the Full Submit go is not given to a coordinator-started agent until amendment A5 is approved, so "already lets the Full Submit launched agent push" needs the pin 2 limit. Later task: gap-3 `simplification`, part 3b remark: add `WORKER-CONTRACT.md:279` and `:337` (PR #968) and keep the quoted sentences | evidence-moved.md:571, :585; R3 (:337) |
| 614 | simplification | "At the pin that chain is in code at levels `full` and `full submit` (PR #944, S-243) and #891 is CLOSED `completed` (S-43); R37 and R38 are still silent on it" | the chain at levels full and full submit is `refs/chains.md:36`, `:37` at pin 2; #891 unchanged; #772 (a) unanswered | unchanged | evidence-moved.md:934-935, :2079 |
| 615 | simplification | "3c is open until Clay answers #772 (a) and the suggestion cannot be called `appropriate`" | #772 (a) unanswered at pin 2 | unchanged | evidence-moved.md:2100 |
| 616 | simplification | "Owner issue: #772 question (a); the chain is #891's (CLOSED `completed`, S-43; in code in part at the pin, PR #944, S-243)." | same as the rows above | unchanged | evidence-moved.md:2079, :2100 |
| 618 | conflicts | "#772 question (a) is open ... while #772 (a) and (b) still have no answer (S-53)" | #772 has no new comment at pin 2 | unchanged | evidence-moved.md:2100 |
| 623 | owner decision | "PR #944 (S-243) and PR #946 (S-245) put its chain and build step in code in part (see `state`) with no answer on #772." | no answer on #772 at pin 2 | unchanged | evidence-moved.md:2100 |
| 624 | owner decision | "Options, from #772's own list:" | the four questions of #772 are unchanged (no new comment) | unchanged | evidence-moved.md:2100 |
| 625 | owner decision | "(`refs/chains.md:34` and `:35`, `WORKER-CONTRACT.md:322`), and not from Research (`refs/chains.md:33`) or at levels `none` and `worktree`" | `refs/chains.md:36`, `:37`, `:35` and `src/superclaude/core/WORKER-CONTRACT.md:356` same text | unchanged | evidence-moved.md:934-935 |
| 626 | owner decision | "the Status moves of the chain in code already are the coordinator's writes (`advance`, `WORKER-CONTRACT.md:322`) and the Pipeline picks how far one run goes (`refs/chains.md:34` and `:35`)" | `WORKER-CONTRACT.md:356`, `refs/chains.md:36` and `:37` same text | unchanged | evidence-moved.md:934-935 |
| 627 | owner decision | "The level-none brief still has no implement row (`WORKER-CONTRACT.md:314`, S-253)." | `src/superclaude/core/WORKER-CONTRACT.md:330`: "Implement at level `none` ends `implement_level_none` in the watcher and starts no worker, and no brief row exists for it." | unchanged (line moved to :330) | evidence-moved.md:573 |
| 630 | owner decision | "answer (d) for the four relaunch passages now, either way, because the sentence is false for a `claimed` entry whatever (a) says" | the four passages still carry the sentence (rows 550 and 558) | unchanged | evidence-moved.md:426-427, :573, :141 |
| 634 | re-check when | "at the pin, ... `worker-brief.txt` line 17 or `WORKER-CONTRACT.md` lines 313 to 325 change" and "`worker-brief.txt` line 17 kept their text" | at pin 2 `WORKER-CONTRACT.md` old lines 313 to 325 are now `:329` to `:359`: line 314 (now `:330`) is edited by PR #968 and 18 lines of Handoff duty are inserted at `:333` to `:350` (PR #968, one line `:333` by PR #966), so the trigger fired; `worker-brief.txt` line 17 (now `:19`) keeps its text; `refs/chains.md` lines 29 to 37 (now `:31` to `:39`) keep their text | changed: the trigger "WORKER-CONTRACT.md lines 313 to 325 change" has fired at pin 2. Later task: gap-3 `re-check when`, "Fired after the baseline": add PR #968 (`WORKER-CONTRACT.md:330`, `:333` to `:350`), keep that `worker-brief.txt:19` and `refs/chains.md:31` to `:39` keep their text | evidence-moved.md:573-574, :587-598, :934-935 |

#### gap-4

| draft line | claim or field | the draft's assertion (quoted, at most 200 characters) | fact at pin 2 (path:line at pin 2, or the GitHub read with its time) | verdict | evidence-file line |
|---|---|---|---|---|---|
| 653, 662 | G4.c1 | "there is no skill, agent or command for the coordinator; it runs on rule text in `WORKER-CONTRACT.md` and the launch prompt. Live." | R2.7: at pin 2 no file named `*coordinator*` under `src`, `plugins` or `.claude`; two files outside `.dev/`: `docs/designs/issue-closeout-coordinator-route.md` and `tests/skills/api_error_coordinator_sim.py`; R2.8: `sc:coordinator` and `sc-coordinator-protocol` find nothing over `src`, `plugins`, `docs`, `tests`; the contract is still rule text (`src/superclaude/core/WORKER-CONTRACT.md:70` is "## 4. Coordinator rules"). Line 662's `SKILL.md` is the proposed `sc-coordinator-protocol/SKILL.md`, not `sc-issue-protocol/SKILL.md` | unchanged (line 662 does not cite the moved SKILL.md) | evidence-moved.md:568-574; R2.7, R2.8 |
| 654, 663 | G4.c2 | "the launch prompt does not tell the coordinator to load Orca's orchestration guide. Live." | neither line cites a moved path, a changed source or #774 (the launch prompt is the Coder `PROMPT_TEMPLATE`) | unchanged (no such citation) | none: no citation |
| 655, 664 | G4.c3 | "G4.c3: the plan S13 to S15 of SPEC.md is not on GitHub." | neither line cites a moved path, a changed source or #774 | unchanged (no such citation) | none: no citation |
| 656, 665 | G4.c4 | "#716 asks to build parts of the 655 design while R38 says none is adopted, and no one has said which stands." | neither line cites a moved path, a changed source or #774 | unchanged (no such citation) | none: no citation |
| 641 | gap text | "It runs on rule text in WORKER-CONTRACT.md plus an 8-sentence launch prompt." | the text of issue #761 as quoted | unchanged (quotation of the issue) | none: not a claim about a line |
| 644 | premise | "S-04 line 69 (`## 4. Coordinator rules`) and line 71: "These bind the coordinator: an Orca coordinator session" and "line 290 says the coordinator "runs `/sc:sweep` and reads its report before it acts"" | `src/superclaude/core/WORKER-CONTRACT.md:70` ("## 4. Coordinator rules") and `:72` same text; the WC-16 sentence "runs `/sc:sweep` and reads its report before it acts" is in `:323` (baseline :290; PR #965 added one sentence about `cap_reached` to the same line); `git ls-files '*coordinator*'` at the baseline listed 48 files all under `.dev/` and at pin 2 two files sit outside `.dev/` (R2.7: a design in `docs/designs/` and a test script in `tests/skills/`), none a skill, agent or command | unchanged (baseline statement; conclusion for `src` holds) | evidence-moved.md:572, :586; R2.7 |
| 645 | premise | "Read ~/.claude/WORKER-CONTRACT.md section 4, "Issue pipeline duties", and follow it exactly" | a quotation of the Coder script; `### Issue pipeline duties` is `src/superclaude/core/WORKER-CONTRACT.md:325` under "## 4. Coordinator rules" (`:70`) at pin 2 | unchanged | evidence-moved.md:568-574 |
| 646 | premise | "S-109 line 645 says the guide is "Stubs written by Orca, not shipped by IronClaude; the full guide is printed by the Orca binary on demand"" and "its `orca orchestration` hits are the CLI verbs `check` at line 102 and `reply` at line 198" | `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:647` (baseline :645) same text; R2.9: no line with the guide patterns in `src/superclaude/core/WORKER-CONTRACT.md`, none in `src` and none in `src/superclaude/core/HOW-WE-WORK.md` at pin 2; the contract has three `orca orchestration` hits, `:91` (run rule, PR #977), `:119` (`check`) and `:231` (`reply`), all CLI verbs | unchanged (conclusion holds; the enumeration of hits is dated at the baseline and now has a third verb line at :91) | evidence-moved.md:31-40 (no hunk at :645), :569, :581-583; R2.9 |
| 670 | search | "#755, #757, #767, #770, #771, #774, #781, #901, #918, #925, #725, #339, #409, #423 and #761" | a dated list of titles that match the filter; #771, #755 and #774 are named without state | unchanged (title list, no state claimed) | evidence-moved.md:2064, :2084, :2072 |
| 672 | search | "a story file exists for #755, #790 and #792, and for none of #716, #782, #785, #786 and #787" | a dated read of the baseline tree; no moved path | unchanged | none: no moved path |
| 681 | cover items | "If Orca's skill and WORKER-CONTRACT disagree (for example on stopping or interrupting a worker), the contract and the plan must win" | a quotation of #785's Watch out | unchanged (quotation) | none: not a claim about a line |
| 685 | cover items | "#755 (S-103, Iteration 3, story file exists) asks for a Run rule in `WORKER-CONTRACT.md`: its done-when 3, "The coordinator rules in WORKER-CONTRACT.md state when a Run is created, reused or switched"" | at pin 2 the Run rule is in `src/superclaude/core/WORKER-CONTRACT.md:86` to `:99` (heading `### Run rule` at :86; lines :86 to :95 and :97 to :99 by PR #977, line :96 by PR #988) and a Run rule bullet at `:348` (PR #968); #755 is still open, board Status Debug, Iteration 3, Pipeline Full Submit, size M, 7 comments (4 new, two of them closeouts for PR #988 and PR #977 with `verdict=not_done`), `updated_at` 2026-12-01T07:23:45Z (read 2026-12-01T08:33:52Z to 08:35:12Z) | changed: #755's done-when 3 is merged contract text at pin 2, and the board and comments differ from the row. Later task: gap-4 `cover items`, the row "#786 ... #755": say PR #977 put the Run rule in the contract at `:86` to `:95` and `:97` to `:99`, PR #988 put its line `:96`, PR #968 put its bullet at `:348`, the issue stays open, update the board fields and the comment count (S-103) | evidence-moved.md:569, :581-583, :2010, :2084, :2104, :2113 |
| 689 | state | "The one scheduled thing near them is the contract text of #755 and #790, which are not the skill." | the contract text of #755 is merged at pin 2 (rows above: lines :86 to :95 and :97 to :99 by PR #977, line :96 by PR #988, the bullet at :348 by PR #968); #790's text is not in the lines read here and is unchanged by Part 2; the "not the skill" part still holds | changed: for #755 the contract text is `built`, not only scheduled. Later task: gap-4 `state`: say the Run rule of #755 is in the contract at pin 2 (lines :86 to :95 and :97 to :99 by PR #977, line :96 by PR #988, the bullet at :348 by PR #968) and is still not the skill | evidence-moved.md:569, :581-583, :2104 |
| 704 | story mapping | "#786, #787, #792, #790 and #755 (`does not cover`: each assumes the skill or writes contract text; none builds or starts it)" | at pin 2 #755's contract text is merged (rows above); no merged file builds or starts a coordinator skill (R2.7, R2.8), so `does not cover` stands | unchanged (verdict holds) | evidence-moved.md:569; R2.7, R2.8 |

#### gap-5

| draft line | claim or field | the draft's assertion (quoted, at most 200 characters) | fact at pin 2 (path:line at pin 2, or the GitHub read with its time) | verdict | evidence-file line |
|---|---|---|---|---|---|
| 748, 756 | G5.c1 | "no list verb among the 11 verbs, the sweep does not read `dispatch.json`). At the pin the same holds: 13 verbs, none lists claims" | at pin 2 the claim at levels `worktree`, `full` and `full-submit` writes a handoff record (`superclaude issue-pipeline handoff-create`, `src/superclaude/cli/issue_pipeline/cli.py:166`; `src/superclaude/skills/sc-issue-protocol/refs/claim.md:133`; `src/superclaude/commands/issue.md:97`) and the contract's Handoff duty has the coordinator start the agent "at each wake, for each issue whose handoff is not `settled`" (`src/superclaude/core/WORKER-CONTRACT.md:334`), with step H1 Discover running `handoff-show` (`cli.py:263`) over `.dev/issues/*/handoff/` (`:335`); the CLI has 16 verbs (R2.6); level `none` still adopts from the `claimed` entry (`WORKER-CONTRACT.md:329`); all of it is PR #968 (merge `54c4440c3ca0e366cc80448e38c91cb04aae0d74`, 2026-12-01T07:18:11Z); #949 (line 756) is OPEN, `updated_at` 2026-12-01T07:23:53Z, 3 comments, the third a closeout of PR #968 with `verdict=not_done` ("the claim hands over to the coordinator, which creates its own agent (delivered in part by PR #968)"), board Status Backlog, no Iteration (read 2026-12-01T08:33:51Z) | changed: for three levels there is now a record, a list verb and a wake step; level `none` and the claim-time message are as before. Later task: gap-5 `premise` (first bullet), `claims` G5.c1, the table row of G5.c1, `coverage`, `state`: mark `premise stale in part` at pin 2 for levels worktree, full and full-submit, name `handoff-create` (`cli.py:166`), `handoff-show` (`cli.py:263`) and `WORKER-CONTRACT.md:334` to `:346`, give the #949 state as built in part by PR #968 and recompute the roll-up by the rule | evidence-moved.md:380, :389, :589-590, :641-642, :473, :993, :2102, :2110, :2028 |
| 749, 757 | G5.c2 | "At the pin the contract says the same of the new `stage.md` (`src/superclaude/core/WORKER-CONTRACT.md:322`), and the sweep still names neither file (premise, S-253)." | `src/superclaude/core/WORKER-CONTRACT.md:356` ("found through the `/sc:sweep` report it already reads") same text; R2.10: `git grep -n -E 'result\.md\|stage\.md'` over `src/superclaude/cli/sweep` and `src/superclaude/skills/sc-sweep-protocol` prints nothing at pin 2 | unchanged | evidence-moved.md:568-574; R2.10 |
| 750, 758 | G5.c3 (stale part) | "`premise stale` in part: six issues carry a result comment (the table above), so the completion step has run on real issues; this part leaves the roll-up." | neither line cites a moved path, a changed source or #774 | unchanged (no such citation) | none: no citation |
| 750, 759 | G5.c3b | "no recorded run ties cron tick, claim, adoption, worker run and `complete` for one issue" | neither line cites a moved path, a changed source or #774 | unchanged (no such citation) | none: no citation |
| 730 | premise | "At the pin (S-253, reads 2026-12-01T06:19:16Z to 06:19:41Z) the same reads give the same answer: ... `src/superclaude/cli/issue_pipeline/cli.py` has 13 verbs, none of which lists claims." | R2.10 at pin 2: `launch.py` pattern prints nothing; the sweep pattern prints only `src/superclaude/cli/sweep/ledger.py:212`; `src/superclaude/cli/issue_pipeline/cli.py` has 16 verbs (R2.6) with `handoff-show` (`:263`, prints a list of the handoff records of an issue folder, `WORKER-CONTRACT.md:335`); the wake order is `WORKER-CONTRACT.md:355` ("At each wake, for each issue, in this order: (1) read `claim-status`"), and the duty text "that this coordinator now owns" is `:327`, adoption from `dispatch.json` is `:329`; `claim-status` is `cli.py:751` and takes one issue number (`:752`); the Handoff duty `:334` to `:346` is new (PR #968, evidence-moved.md:589) | changed: the count (13) and the sentence "none lists claims" do not hold at pin 2 for levels worktree, full and full-submit. Later task: gap-5 `premise`, first bullet, the pin sentence: give 16 verbs and name `handoff-create` (:166), `handoff-show` (:263), `handoff-mark` (:276) and the Handoff duty, keep the pin 1 reads | evidence-moved.md:380, :389, :589-590, :641-642; R2.6, R2.10 |
| 731 | premise | "`git grep -n -E 'result\.md'` over all of `src/superclaude/cli` prints nothing (2026-12-01T06:19:41Z and 06:23:33Z)" and "At the pin (S-253) the contract says it twice: ... `:319` ... `:322`" | R2.10 at pin 2: the pattern `result\.md` over `src/superclaude/cli` prints one line, `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:35` ("Report: when its result step is done, send worker_done with --report-path .dev/issues/{N}/result.md.", PR #968, a text template and not code); over `src` it finds 9 files at pin 2 (8 at pin 1: the baseline 7 plus `refs/claim.md`; the ninth is `worker-brief.txt`); the sweep directories still print nothing for `result.md` and `stage.md`; the line also quotes a comment of #755 (S-103) about an "Interim workaround", a dated quotation with no state claimed; the two contract statements are `src/superclaude/core/WORKER-CONTRACT.md:353` and `:356` (same text), the design line is `docs/designs/issue-watcher-status-pipelines.md:76`, same | changed: the pin 1 result "prints nothing" over `src/superclaude/cli` is false at pin 2 (one text-template line), "no Python code reads the file" still holds. Later task: gap-5 `premise`, second bullet, the pin sentence: state the one hit and keep that the sweep never reads the file | evidence-moved.md:427, :434, :455; R2.10 |
| 744 | premise | "a coordinator verb: line 302, "A worker and a launched agent never run this verb."" | `src/superclaude/core/WORKER-CONTRACT.md:353` ("Completion") ends "A worker and a launched agent never run this verb." | unchanged (line moved to :353) | evidence-moved.md:568-574 |
| 745 | premise | "(the three-line shape of `result.md` is fixed in `launch-prompt.md:54-60`, so that caution is partly out of date" | `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:69` to `:75` at pin 2 (baseline :54 to :60), same text; the line also quotes #755 ("The real blocker is not our code: reading another Run's messages is refused for an unbound session."), a quotation with no state claimed | unchanged (lines moved to :69 to :75) | evidence-moved.md:1289 |
| 752 | coverage | "Nothing is `built` for any sub-claim. #949 (S-247), filed after the baseline, is a second cover item for G5.c1 at the levels worktree and full only (see the claim table), so G5.c1 stays `partly`" | PR #968 (merged 2026-12-01T07:18:11Z) delivers the handoff for worktree and full in part; #949's closeout comment says so (comment 7304006570, 2026-12-01T07:23:52Z) and the issue stays open | changed: "Nothing is built for any sub-claim" no longer holds for G5.c1 at levels worktree, full, full-submit. Later task: gap-5 `coverage`: recompute G5.c1 by the rule (cover built in part by PR #968, #949 open) and say so | evidence-moved.md:2028, :2102, :2110 |
| 764 | search | "Read in full now: #770, #757, #790, #792, #788, #918, #766, #590, #755" | a dated list of reads | unchanged (no state claimed) | evidence-moved.md:2084 |
| 766 | search | "a story file exists for #790 (S-32), #792, #766, #590 and #755" | a dated read of the baseline tree | unchanged | none: no moved path |
| 774 | cover items | "OPEN, assignee ironbelly, label bug; project 2 Status Backlog, no Iteration, no size (board read 2026-11-30T23:23:15Z, S-247); updatedAt 2026-11-30T19:03:53Z, 2 comments" (the row's last cell: State `planned-unscheduled`) | #949 open, `updated_at` 2026-12-01T07:23:53Z (row: 2026-11-30T19:03:53Z), 3 comments (row: 2), board Status Backlog, no Iteration, no size (as recorded); PR #968 is merged and the closeout of 2026-12-01T07:23:52Z lists three items "delivered in part by PR #968" and one "(no pull request yet)" | changed: the state word and the comment count differ. Later task: gap-5 `cover items`, the #949 row (and S-247): update `updatedAt` and comments, state `built` in part by PR #968 with `path:line` (`cli.py:166`, `WORKER-CONTRACT.md:334`), issue still open | evidence-moved.md:2082, :2102, :2110 |
| 779 | cover items | "Same file as #772 and #774: "Same file, merge risk"." (the #918 row) | a quotation of #918; no state of #772 or #774 stated | unchanged (quotation) | evidence-moved.md:2072-2073 |
| 781 | cover items | the #755 row, role neighbour: "Iteration 3, Backlog, size M, assignee ironbelly; OPEN" and "body and 3 comments 04:39Z" | #755 open, `updated_at` 2026-12-01T07:23:45Z, 7 comments (row: 3), board Status Debug, Iteration 3, Pipeline Full Submit, size M; PR #977 put the Run rule in `src/superclaude/core/WORKER-CONTRACT.md:86` to `:95` and `:97` to `:99`, PR #988 put its line `:96`, and PR #968 put its bullet at `:348`; role (neighbour, does not cover) stands | changed: board Status, comment count and the contract state differ. Later task: gap-5 `cover items`, the #755 row (and S-103): update the board fields and comments and add the Run rule (PR #977 at `WORKER-CONTRACT.md:86` to `:95` and `:97` to `:99`, PR #988 at `:96`, PR #968 at `:348`) | evidence-moved.md:2010, :2084, :2104, :569, :581-583 |
| 784 | cover items | "at the pin the duties are `src/superclaude/core/WORKER-CONTRACT.md:311` to `:325` and the statements to align are three" | at pin 2 the duties are `:327` to `:359` (18 lines of Handoff duty inserted at `:333` to `:350`); the three statements are `:353`, `:356` and `docs/designs/issue-watcher-status-pipelines.md:76`, same text | unchanged (line numbers moved; the three statements stand) | evidence-moved.md:574, :141 |
| 786 | state | "At the pin still none (S-253): PR #944 ... added two verbs that list no claims and a wake order for owned issues only ... #949 (S-247) is `planned-unscheduled`" | PR #968 added `handoff-create`, `handoff-show`, `handoff-mark` and the Handoff duty (R2.6, row 748); #949 is built in part (closeout of PR #968) | changed: "Nothing in G5.c1 ... is built" is false for G5.c1 at pin 2. Later task: gap-5 `state`: state G5.c1 `built` in part for levels worktree, full, full-submit by PR #968 with `path:line`, keep the others `planned-unscheduled` | evidence-moved.md:2028, :2102, :2110, :589-590 |
| 790 | remaining | "the wake order that PR #944 (S-243) added at `src/superclaude/core/WORKER-CONTRACT.md:321` runs only for issues the coordinator already owns (S-253)" and "none of the 11 verbs lists claims, and none of the 13 at the pin" | at pin 2 the wake order is `:355`, still for issues already owned; `handoff-show` (`cli.py:263`) lists handoff records and the Handoff duty (`WORKER-CONTRACT.md:334` to `:346`) is a wake-time step after the `claim-status` read (PR #968) | changed: a list verb and a wake step now exist for the three governed levels. Later task: gap-5 `remaining`, the bullet on how the coordinator learns of a claim: name `handoff-show` and the Handoff duty, keep level `none` as open | evidence-moved.md:589-590, :641-642 |
| 791 | remaining | "At the pin the same is needed for `stage.md`, and the lines to correct are `src/superclaude/core/WORKER-CONTRACT.md:319` and `:322` and `docs/designs/issue-watcher-status-pipelines.md:76` (S-253)" | the lines are `WORKER-CONTRACT.md:353` and `:356` at pin 2; `issue-watcher-status-pipelines.md:76` same | unchanged (line numbers moved) | evidence-moved.md:574, :141 |
| 794 | remaining | "The shared-file order for `WORKER-CONTRACT.md` (see `conflicts`)." | an order-of-work statement, no claim about a line; the file has 7 hunks from 5 pull requests between the pins (#965, #966, #968, #977, #988) | unchanged | evidence-moved.md:568-574 |
| 801 | story mapping | "#792, #788, #918, #766, #590, #755, #799 (all `does not cover`)" | #755's verdict `does not cover` stands (its Run rule is not a claim notice) | unchanged | evidence-moved.md:569 |
| 805 | conflicts | "At the pin both edits apply to the duties PR #944 (S-243) rewrote (`src/superclaude/core/WORKER-CONTRACT.md:313` and `:319` to `:325`, S-253)" | the same duties are `:329` and `:353` to `:359` at pin 2, with the Handoff duty `:334` to `:346` added by PR #968; "#770 plans a wake-time step near lines 290-302; #918 ... names Same file, merge risk: #772, #774" are quotations | unchanged (line numbers moved; order-of-work remark) | evidence-moved.md:574, :587-598 |
| 808 | owner decision | "(At the pin the statements are `src/superclaude/core/WORKER-CONTRACT.md:319`, `src/superclaude/core/WORKER-CONTRACT.md:322`, which adds `stage.md`," | `WORKER-CONTRACT.md:353` and `:356`, `issue-watcher-status-pipelines.md:76`, same text | unchanged (line numbers moved) | evidence-moved.md:574, :141 |
| 813 | owner decision | "the list verb and the wake-time step of (c) can run on the coordinator's existing 5-minute pass of WC-16 (line 290) without #757" | WC-16's sentence is in `src/superclaude/core/WORKER-CONTRACT.md:323` at pin 2 (PR #965 added a `cap_reached` sentence to the same line), "at most once every 5 minutes" unchanged | unchanged (line moved to :323) | evidence-moved.md:572, :586 |
| 814 | owner decision | "whether #949 (S-247), which asks the claim worker to tell the primary coordinator at the levels worktree and full only, is taken as the hand-off message of option (b)" | PR #968 built a hand-off for those levels as a handoff record the coordinator reads at each wake (`handoff-create`, `WORKER-CONTRACT.md:334`); no claim-worker message was built; #949 open | changed: the question whether #949 is "taken as the hand-off" is partly overtaken by built code. Later task: gap-5 `owner decision`, the "Also for Clay" line on #949: say what PR #968 built for worktree and full and what #770 still decides (level none, a message) | evidence-moved.md:2028, :2110, :589-590 |
| 817 | re-check when | "a match for `result.md` appears in `src/superclaude/cli/sweep/`, `src/superclaude/skills/sc-sweep-protocol/` or any file under `src/superclaude/cli/`" and "no `result.md` match under `src/superclaude/cli/` or `src/superclaude/skills/sc-sweep-protocol/`" (the "Did not fire" sentence) | fired at pin 2: `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:35` (PR #968); the sweep directories still have no match; "a claim-list verb is added to `issue_pipeline/cli.py`": `handoff-show` (`cli.py:263`) is a list verb of handoff records (PR #968); "#949 gets ... a pull request": PR #968 merged; `docs/designs/issue-watcher-status-pipelines.md:76` keeps the text of line 75 | changed: the "Did not fire" sentence is false for the `src/superclaude/cli` trigger and three triggers fired. Later task: gap-5 `re-check when`, "Fired after the baseline" and "Did not fire": add PR #968 for `worker-brief.txt:35`, `handoff-show`, and the #949 pull request; keep the sweep result unchanged | evidence-moved.md:434, :455, :389, :2102; R2.10 |

#### gap-6

| draft line | claim or field | the draft's assertion (quoted, at most 200 characters) | fact at pin 2 (path:line at pin 2, or the GitHub read with its time) | verdict | evidence-file line |
|---|---|---|---|---|---|
| 833, 840 | G6.c1 | "Evidence above (observer is read-only and local-host only; contract line 294; no contact-agent code)." | contract line 294 is `src/superclaude/core/WORKER-CONTRACT.md:327` at pin 2 ("Each project (repository) has one coordinator, and that coordinator owns every watcher-claimed issue of its project"), same text; R2.11: `contact agent` pattern over `src` finds nothing | unchanged | evidence-moved.md:568-574; R2.11 |
| 834, 841 | G6.c2 | "no sender in the four packages, the hooks or the contract; #808 says none exists" | R2.11 at pin 2: the `unread` and `clickup` patterns over the four packages give 6 lines, each the word "unread" in a docstring or comment (`repos.py:98`, `probes.py:115`, `:721`, `:1105`, `:1236`, `report.py:203`), no sender; over `src/superclaude/hooks` nothing (the hook file `hooks.json` and `launch-level-guard.sh` changed, still no sender); over the contract one line, `src/superclaude/core/WORKER-CONTRACT.md:88` ("... a terminal reads only the inbox of the Run it is bound to ... sat unread ..."), not a sender | unchanged (the assertion holds; the literal counts of the baseline read differ, see line 829) | evidence-moved.md:656, :688-689, :569; R2.11 |
| 827 | premise | "the contract (S-04, line 294, re-read now) says "Each project (repository) has one coordinator, and that coordinator owns every watcher-claimed issue of its project;" | `src/superclaude/core/WORKER-CONTRACT.md:327` at pin 2, same text | unchanged (line moved to :327) | evidence-moved.md:568-574 |
| 829 | premise | "`\bunread\b\|clickup` over `src/superclaude/core/WORKER-CONTRACT.md` returned `No matches found`" and "over `src/superclaude/hooks` returned `No matches found`" | R2.11 at pin 2: over the contract the pattern `\bunread\b\|clickup` prints one line, `WORKER-CONTRACT.md:88` (the Run rule's sentence about an Orca inbox, PR #977); over `src/superclaude/hooks` it prints nothing; over the four packages 6 docstring lines (baseline 4); `src/superclaude/cli/audit/escalation.py:137` `def escalate(` is the same line; none of these sends a notice | unchanged (dated at the baseline; the conclusion "none sends a notice" holds; the literal "No matches found" for the contract is dated and now one prose line) | evidence-moved.md:569, :581-583; R2.11 |
| 846 | search | "Read in full now: #781, #727, #409, #706, #808, #816, #725, #794." | a dated list of reads, #816 named without state | unchanged | evidence-moved.md:2069 |
| 849 | search | "story files exist for #409, #706, #725 and #816 (names only, the files are not read here)" | a dated read of the baseline tree | unchanged | none: no moved path |
| 852 | search | "#816 (a ClickUp sender for a different event), none named by the story for gap 6" | #816's role (a ClickUp sender for a different event) is unchanged by Part 2: the new claim comment's summary starts "Make `issue-watch status` read the audit log and exit non-zero after three cycle..." | unchanged | evidence-moved.md:2099 |
| 862 | cover items | "Iteration 3, Backlog, no size, assignee ironbelly, milestone rel-7.0.0; OPEN; updatedAt 2026-11-28T16:33:23Z; story file exists" and "body and 2 comments 04:49Z" (the #816 row, role "neighbour of G6.c2") | Part 2 (read 2026-12-01T08:34:24Z): #816 open, `updated_at` 2026-12-01T05:28:00Z, 4 comments (2 new by ironbelly: an accuracy check with verdict out_of_date, checked at `2eba2d81fabbfcc8e437470500e4b21cbb446237`, and a claim comment), board Status Spec, Iteration 3, Pipeline Full, no size | changed: board Status, Pipeline, `updatedAt` and comment count differ; the role (neighbour, builds a sender for a different event) and `planned-scheduled` stand. Later task: gap-6 `cover items`, the #816 row (and S-125): update those fields, and note the accuracy check says out_of_date (what part is out of date is not read: UNVERIFIED) | evidence-moved.md:2069, :2099 |
| 867 | cover items | what exists at the baseline, one coordinator per project: "`WORKER-CONTRACT.md` line 294 (S-04)" | `src/superclaude/core/WORKER-CONTRACT.md:327` same text | unchanged (line moved to :327) | evidence-moved.md:568-574 |
| 869 | state | "#706, #409, #725 and #816 are `planned-scheduled` (Iteration 3) and none builds a contact point or a notice for a person" | #816 is still on Iteration 3 (Status Spec, Pipeline Full); nothing in Part 2 says it builds a sender | unchanged | evidence-moved.md:2069, :2099 |
| 874 | remaining | "the destination (#816 decides a ClickUp message for the watcher alert only)" | #816's decided destination is unchanged by Part 2 (no change of body read; new comments are an accuracy check and a claim) | unchanged | evidence-moved.md:2099 |
| 881 | story mapping | "#816 (`does not cover`: another event)" | role unchanged | unchanged | evidence-moved.md:2099 |
| 895 | owner decision | "whether #816's ClickUp message may be the first sender that #808 reuses (INFERRED)" | no sender is built for #816 at pin 2 (no merged pull request names #816, `moved-cited-paths.md` lines 80 to 101) | unchanged | evidence-moved.md:2069 |
| 898 | re-check when | "`WORKER-CONTRACT.md` line 294 changes; ... #816 builds a sender" | `WORKER-CONTRACT.md:327` same text (so line 294 did not change); no pull request for #816 between the pins | unchanged (neither trigger fired) | evidence-moved.md:568-574, :2069 |

#### New sources without a register row

Read from Part 2 of `evidence-moved.md` (read 2026-12-01T08:34:03Z to 08:34:15Z, B2 and B3); none has a register row (the register has rows up to S-254); the gap-1 to gap-6 corrections above need them for the clauses that credit a change to a pull request, one pull request per clause.

| kind | repo | number | state at read (merge SHA, merged at, `updated_at`) | why a later task will cite it | evidence-file line |
|---|---|---|---|---|---|
| pull request | IronbellyOrg/IronClaude | #968 | closed, merged; `54c4440c3ca0e366cc80448e38c91cb04aae0d74`, 2026-12-01T07:18:11Z, `updated_at` 2026-12-01T07:18:15Z | credit for the Handoff duty, the `handoff-*` verbs, `worker-brief.txt` lines 1 to 9 and 33 to 35, `issue.md:97`/`:102`, the Full Submit limit, the `re-check when` of gap-1, gap-2, gap-3, gap-5 | evidence-moved.md:2028 |
| pull request | IronbellyOrg/IronClaude | #977 | closed, merged; `ded6fe01fd5de5428050bfabcfb63471c6a0cf88`, 2026-12-01T06:47:31Z, `updated_at` 2026-12-01T06:47:39Z | credit for the Run rule at `WORKER-CONTRACT.md:86` to `:95`, `:97` to `:99` (gap-4 and gap-5 rows on #755) | evidence-moved.md:2031 |
| pull request | IronbellyOrg/IronClaude | #988 | closed, merged; `a84c7af6f6fe8a329fb7b73c002e93ccd903abe4`, 2026-12-01T07:18:47Z, `updated_at` 2026-12-01T07:18:52Z | credit for `WORKER-CONTRACT.md:96` (exact closeout Task title in the Run rule) | evidence-moved.md:2032 |
| pull request | IronbellyOrg/IronClaude | #967 | closed, merged; `7581984374cfdb926e0b6578f1f0a51a95da2150`, 2026-12-01T06:42:41Z, `updated_at` 2026-12-01T06:42:46Z | credit for `issue.md:99` and `refs/labels.md` lines 56 to 65 (gap-1 `re-check when`) | evidence-moved.md:2039 |
| pull request | IronbellyOrg/IronClaude | #990 | closed, merged; `6cc2e8291258e25d6fce531a72137ee8a7b0002e`, 2026-12-01T08:17:03Z, `updated_at` 2026-12-01T08:17:11Z | credit for `refs/claim.md:66`, `:67`, `:83`, `:168` (gap-1 `re-check when`) | evidence-moved.md:2045 |
| pull request | IronbellyOrg/IronClaude | #966 | closed, merged; `2eba2d81fabbfcc8e437470500e4b21cbb446237`, 2026-12-01T04:01:56Z, `updated_at` 2026-12-01T04:01:59Z | credit for `refs/claim.md:124` to `:128` and `WORKER-CONTRACT.md:333` (gap-1 and gap-3 `re-check when`) | evidence-moved.md:2041 |

#### Reads made by this pass

Every read is a read-only git command at a pin or a script over `git diff`; none touched GitHub, the checked-out files as such, or any file outside the scratch folder `/tmp/d761.pBkVaUOh` (removed at the end of the pass, exactly that folder).

- R1: line maps. Script `map.py` in the scratch folder: for each path and each cited line number, `git diff -U0 <44e877319 or 02076ed80ce47ac078d15bfacec47827b6722953> 6cc2e8291258e25d6fce531a72137ee8a7b0002e -- <path>` gives the old-side hunks; the old line is mapped to its pin 2 line and the text at both is compared (`git show <rev>:<path>`). Paths: `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/cli/issue_pipeline/cli.py`, `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, `src/superclaude/commands/issue.md`, `src/superclaude/skills/sc-issue-protocol/refs/labels.md`, `refs/claim.md`, `templates/launch-prompt.md`, `refs/chains.md`, `tests/issue_pipeline/test_brief.py`, `docs/designs/issue-watcher-status-pipelines.md`, `docs/designs/issue-watcher-setup.md`, `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`. Run 2026-12-01T08:53:23Z to 08:53:24Z (the git reads do not depend on time). Result: the lines not named as in a hunk above carry the same text at the mapped pin 2 line; the lines in a hunk are the ones the rows quote (`WORKER-CONTRACT.md` baseline :246, :290, :296, :297, :302, :303; `worker-brief.txt` :6 and :7; `issue.md` :101; `refs/claim.md` :81 and the pin 1 :139; `issue-watcher-status-pipelines.md` :15; `issue-watcher-setup.md` :181).
- R2: greps at pin 2 (`git grep ... 6cc2e8291258e25d6fce531a72137ee8a7b0002e -- <scope>`, output limited to 40 lines, never reached; patterns are regular expressions, so a match is a substring match unless the pattern has `\b`). Run 2026-12-01T08:47:33Z to 08:47:34Z and, for R2.3, R2.4 and R2.7, 2026-12-01T08:50:37Z.
  - R2.1: `-e '--add-label' -e 'addLabelsToLabelable' -e 'item-edit' -e 'item-add' -e 'addProjectV2ItemById' -e 'updateProjectV2ItemFieldValue'`, scope `src`: count 2, total 2 (`complete.py:148`, `launch-level-guard.sh:75`).
  - R2.2: `--add-assignee`, scope `src`: count 4, total 4 (`refs/claim.md:49`, `SKILL.md:87`, `:100`, `:189`).
  - R2.3: `git ls-tree -r --name-only` over `src/superclaude/skills`, `src/superclaude/commands`, `src/superclaude/agents`, `plugins/superclaude`, then `grep -i approv`: count 0 (exit 1).
  - R2.4: `"approve"|'approve'|def approve|approve-|approve_|\bapprove\b` (the draft's pattern), scope `src/superclaude/cli`: count 4, total 4 (`stage_predicates.py:19`, `cycle.py:389`, `defaults.py:5`, `observe/fixtures/base.json:6`).
  - R2.5: `approve (skill|verb)|sc:approve|sc-approv|/approve` (case-insensitive), scope `src` and `plugins`: count 2, total 2 (`agents/auggie-reviewer.md:122`, `skills/sc-auggie-review-protocol/refs/auggie-prompts.md:160`).
  - R2.6: `@issue_pipeline_group.command` in `src/superclaude/cli/issue_pipeline/cli.py`: count 16 (plan-hash, check-approval, init, adopt-create, adopt-mark, handoff-create, handoff-show, handoff-mark, record-create, record-show, record-mark, release-worker, complete, advance, stage-status, claim-status).
  - R2.7: `git ls-tree -r --name-only` over `src plugins tests docs .claude`, then `grep -i coordinator`: count 2, total 2, both outside `src` and `plugins` (`docs/designs/issue-closeout-coordinator-route.md`, `tests/skills/api_error_coordinator_sim.py`).
  - R2.8: `sc:coordinator|sc-coordinator-protocol`, scope `src plugins docs tests`: count 0 (exit 1).
  - R2.9: `orchestration (guide|skill)|orca skills|Orca.s (own )?(guide|skill)` over the contract: count 0; `orca skills get|skills/orchestration|orchestration guide|orchestration skill` over `src`: count 0; `orchestration guide|orca skills get|orchestration` over `src/superclaude/core/HOW-WE-WORK.md`: count 0; `orca orchestration` over the contract: count 3 (`:91`, `:119`, `:231`).
  - R2.10: `orchestration send|terminal send|\bsend\b|message|wake` over `src/superclaude/cli/issue_watch/launch.py`: count 0; `dispatch\.json|claimed|issue-watch|issue_watch` over `src/superclaude/cli/sweep`: count 1 (`ledger.py:212`); `result\.md|stage\.md` over `src/superclaude/cli/sweep` and `src/superclaude/skills/sc-sweep-protocol`: count 0; `result\.md` over `src/superclaude/cli`: count 1 (`worker-brief.txt:35`); `git grep -l result\.md` over `src`: 9 files at pin 2 and 8 at pin 1.
  - R2.11: `\bunread\b|clickup|\bnotify\b|\bnotif(y|ication)` (case-insensitive) over the `.py` files of `src/superclaude/cli/issue_watch`, `issue_pipeline`, `sweep`, `observe`: count 6, total 6, all the word "unread"; `\bunread\b|clickup|\bnotify\b|PushNotification|osascript|ntfy` over `src/superclaude/hooks`: count 0; `\bunread\b|clickup` over the contract: count 1 (`:88`); `contact[ _-]agent|contact_agent|single place to ask` over `src`: count 0; `AU4a|def escalate|escalation entry` over `src`: count 1 (`audit/escalation.py:137`).
  - R2.12: `git ls-tree --name-only` of `src/superclaude/skills/sc-issue-protocol/scripts/`: 9 files.
- R3: lines of the contract and other files read with `git show 6cc2e8291258e25d6fce531a72137ee8a7b0002e:<path> | sed -n`: `WORKER-CONTRACT.md` :58, :60, :70, :72, :279, :323, :325 to :359 (headings of the bullets at pin 2: :329 Adopt, :330 Status to command, :334 Handoff duty with H1 at :335 and H3 at :337, :348 Run rule, :351 Plan approval, :353 Completion, :355 Wake order, :356 Stage progress, :358 Continuation of Implement, :359 Never), `issue.md` :96 to :105, `refs/chains.md` :29 to :39, `launch-prompt.md` :24, :53 to :60, `worker-brief.txt` :14, :19, :26 to :28. Read 2026-12-01T08:49Z to 08:53Z.

Part 2 of the table (pass C2) covers gap-7 to gap-13; its rows, its changed-row list, its counts and its list of new sources follow unchanged.

# Pass C2: sub-claim table, gaps 7 to 13 (part file of Task 2; pass D assembles the final section)

written: 2026-12-01T09:10:41Z (`date -u`)
draft read: `.dev/issues/761/gap-coverage-761.draft.md` as it stood after Task 1 (the `D1` draft), 2406 lines, sha256 `687b1e91305cf1eaf3799d115579bfcf65f6be1e8ed5ba202995e51e990f6595` (the plan counted 2404 lines; two header lines were added). Every `L<n>` below is a line number of that `D1` draft; in the current draft (2417 lines, after Task 2 added register rows S-255 to S-265) every line after the `register` section is 11 lines later.
pins: baseline `44e877319`; pin 1 `02076ed80ce47ac078d15bfacec47827b6722953`; pin 2 `6cc2e8291258e25d6fce531a72137ee8a7b0002e` (first lines of `moved-cited-paths.md`; `git rev-parse HEAD` printed the same value in this pass).
scope: the sections `gap-7` to `gap-13` between their `<!-- section:gap-N -->` marker lines. A line is listed when it cites one of the 25 moved paths by full path, folder tail or bare file name, by the path's own register ID `S-nn` (whole token), or one of the sources whose state changed (#771 / S-60, #816 / S-125, #772 / S-53, #818 / S-62, #949 / S-247, #950 / S-248, #755 / S-103) or #774 / S-58. The match was run by a script over all seven sections (217 matching lines: gap-7 16, gap-8 16, gap-9 28, gap-10 49, gap-11 38, gap-12 38, gap-13 32); a second script run for bare numbers and keywords found one more line, gap-10 L1186 (a quote of #918 that names issues 772 and 774; it has a row), and no other line that cites a changed source (the hits `950` in gap-7 lines 909 and 971 are line 950 of `issue-watcher.md`, not issue 950; the words `WC-6`, `handoff`, `brief` and `skill` alone were not treated as cites). Where one line holds several cites with different verdicts it has one row per cite.
method: a cite at the baseline was mapped with `git diff -U0 44e877319 6cc2e82... -- <path>`; a cite at pin 1 with `git diff -U0 02076ed80ce47ac078d15bfacec47827b6722953 6cc2e82... -- <path>` (the pin 1 to pin 2 hunk lists are the ones in `evidence-moved.md` Part 1); the pin 2 text was read with `git show 6cc2e82...:<path>` and `git grep -n ... 6cc2e82...`. `unchanged` means the cited line is outside every hunk, or inside a hunk but the quoted words still stand at pin 2 (then the row gives the pin 2 line); a line that only moves keeps its verdict `unchanged` and the row gives the new number. `changed` means the quoted text or the sentence about a state no longer matches pin 2 or Part 2 of `evidence-moved.md`; the last words of its verdict cell, after `Correct:`, say what a later task must correct.
GitHub facts come from Part 2 of `evidence-moved.md` (reads of 2026-12-01T08:33:51Z to 08:36:56Z; #774 in full at 08:35:23Z to 08:35:24Z); register rows named are the ones Part 2 section 2 lists.

#### gap-7

| draft line | claim or field | the draft's assertion (quoted, at most 200 characters) | fact at pin 2 (path:line at pin 2, or the GitHub read with its time) | verdict | evidence-file line |
|---|---|---|---|---|---|
| L924 | claims / G7.c1 (sub-claim) | "- G7.c1: the number of moving pieces may exceed what is needed, and a simpler chain might run better. Opinion. No premise check and no verdict on it. What no source does: decide which pieces..." | no moved path, changed source or #774 cited in the claim or its coverage row | unchanged (no such citation): the claim line and its table row (L931) cite no moved path, no changed source and not #774 | none: no moved path or changed source cited |
| L925 | claims / G7.c2 (sub-claim) | "- G7.c2: a map of the whole watcher and coordinator chain exists, so that the owners can decide what to automate (cover #777). Live: no map exists at the baseline (Grep above), and #777 is t..." | #777 is not a changed source (Part 2: unchanged, S-79) | unchanged (no such citation): the claim line and its table row (L932) cite #777 only | evidence-moved.md:2062 |
| L911 | premise | "...coordinator: `WORKER-CONTRACT.md` (S-04) line 294: "Each project (repository) has one coordinator, and that coordinator owns every watcher-claimed issue of its project"; S-15 line 970 (the `..." | WORKER-CONTRACT.md:327 at pin 2 reads "Each project (repository) has one coordinator, and that coordinator owns every watcher-claimed issue of its project; nothing starts for a project while its coordinator is down." (baseline 294 maps to 327 by `git diff -U0 44e877319 6cc2e82...`; S-15 line 970 is not a moved path) | unchanged: baseline line 294 is outside every hunk | none: outside every hunk (contract hunk list evidence-moved.md:568-574) |
| L912 | premise | "...worker: S-04 line 297: "The coordinator starts a worker only for a `none` claim"." | baseline 297 is in hunk `-296,2 +329,2`; WORKER-CONTRACT.md:330 at pin 2: "By this table the coordinator starts a worker only for a `none` claim ... Claims at the other levels (`worktree`, `full`, `full-submit`) are started by the coordinator through the Handoff duty below, from a handoff record the claim wrote"; :334: "The coordinator then starts the one work agent, at each wake, for each issue whose handoff is not `settled`" (PR #968) | changed: the quoted sentence of baseline line 297 is reworded and the coordinator now also starts the governed work agent Correct: gap-7 premise, bullet 'worker': replace the S-04 line 297 sentence by the pin 2 text (`WORKER-CONTRACT.md:330` and `:334`, PR #968): the coordinator now starts the work agent for worktree, full and full-submit claims as well. | evidence-moved.md:573, :635, :641 |
| L913 | premise | "...two stores: S-04 line 296 "the watcher store's `claimed` entry in `dispatch.json`" and line 298 "Create the adoption row (`adopt-create`) before `worker-start`"." | baseline 296 is in hunk `-296,2 +329,2` but WORKER-CONTRACT.md:329 at pin 2 still holds "the watcher store's `claimed` entry in `dispatch.json` (read-only)"; baseline 298 maps to :331 ("Create the adoption row (`adopt-create`) before `worker-start`", outside every hunk). The JSON handoff record (:334, :350) is a third record at pin 2; this line lists only #777's two | unchanged: quoted words stand (baseline 296 is in a hunk, 298 is not) | evidence-moved.md:573, :635 (hunk h6 and its new text); :568-574 |
| L914 | premise | "...two approvals: S-15 line 962 "The approval is the organization issue field `Approved` set to `Yes`, not a label."; S-04 line 300 "Plan approval." and `worker-brief.txt` (S-13) line 12 "Plan..." | S-04 line 300 maps to WORKER-CONTRACT.md:351 at pin 2 ("**Plan approval.** The worker asks once with the plan path, file list and plan hash."); worker-brief.txt:12 maps to :14 ("Plan approval: after writing the plan, follow rule WC-17 ...") | unchanged: both cites are outside every hunk | none: outside every hunk (evidence-moved.md:426-427, :568-574) |
| L915 | premise | "...grant rows: S-04 line 57 ("a grant row or a pass record, are likewise given by the owner in chat") and line 303 ("post an issue write without that issue's grant row")." | baseline 57 maps to WORKER-CONTRACT.md:58 (outside every hunk); baseline 303 is in hunk `-302,2 +353,7` but "post an issue write without that issue's grant row" stands at :359 (the Never line) | unchanged: quoted words stand (baseline 303 is in a hunk, 57 is not) | evidence-moved.md:574, :568-574 |
| L919 | premise | "...the named pieces are all still there and the chain has more of them, none in a map. PR #944 (S-243; commit `92337992f`, merged 2026-11-30T02:49:42Z, merge commit `ab94754f38be71eda5f80d07b6d..." | the pin 1 cites still hold with new numbers: issue_pipeline/cli.py:287 and :574 are :464 and :751, launch-prompt.md:24 and :57 stay (only hunk at line 16), WORKER-CONTRACT.md:320 and :321 are :354 and :355, same text. New pieces at pin 2: the handoff record and its verbs (issue_pipeline/cli.py:139-312, PR #968), the Handoff duty H1 to H10 (WORKER-CONTRACT.md:334-344), the Run rule (:86-95 and :97-99 by PR #977, :96 by PR #988, :348 by PR #968), the `enforce` subcommand (orca_worktree.py:2087-2096) and the worker-stop hook skeleton (hooks.json:191-199, PR #981); the map grep was not re-run (UNVERIFIED) | changed: the list of pieces added at the pin is incomplete at pin 2 Correct: gap-7 premise, third bullet (the paragraph that starts 'At the pin'): add one sentence 'at pin 2' naming the pieces PR #968, #977, #988 and #981 added; keep the pin 1 sentence as dated. | evidence-moved.md:380, :569, :574, :641, :656, :1154, :1270-1279 |
| L921 | premise | "...The same stale premise is recorded under K-3 for #772 and #891 (it is also in #733, UI-28: "`GOVERNED_LEVELS_ALLOWED = False`"). It does not stale the gap (the gate is still a piece) and doe..." | Part 2: #772 has the same two comments, only issue_field_added (07:52:25Z) and a status change (08:01:42Z) by ironbelly, updated_at 2026-12-01T07:52:23Z; the ship-gate premise of its body is not re-read in this pass (UNVERIFIED by a body read) | unchanged: the sentence is about #772's body; Part 2 shows no body or comment change | evidence-moved.md:2073, :2100 |
| L937 | coverage / search record | "...By title only #777 (and #772, #706, #727 as neighbours of other gaps, see K-3 and gap 6) is about the chain; the rest are unrelated (a build process, an Orca run lifecycle, an eval pipeline,..." | title match of the 2026-11-29 search record; no state, role or comment sentence about #772 | unchanged: #772 appears only as a title in a dated search record | evidence-moved.md:2073 (the #772 row; only a title is cited here) |
| L952 | cover items / #716 (S-100), #774 (S-58), #781 (S-44), #727 (S-45), #706 (S | "...#716 (S-100), #774 (S-58), #781 (S-44), #727 (S-45), #706 (S-124), #734 (S-88) \| neighbours (named in #777 or #773, or found by the title filter) \| not re-read in this task \| rows as in the..." | Part 2 section 2: #774 open, updated_at 2026-12-01T05:19:53Z, equal to S-58; the quoted words are #777's backlog review ("that 774 (docs refresh of stale watcher statements) is open") | unchanged: #774 is still open and S-58's updated_at equals the live value | evidence-moved.md:2072 |
| L973 | simplification / 7c | "...7c, coordinator: `conflicts with R38 (C)`. (C) fixes "One standing coordinator per project". The contract says "Each project (repository) has one coordinator, and that coordinator owns every..." | WORKER-CONTRACT.md:327 at pin 2 has the quoted sentence "Each project (repository) has one coordinator, and that coordinator owns every watcher-claimed issue of its project; nothing starts for a project while its coordinator is down."  | unchanged: baseline line 294 is outside every hunk | none: outside every hunk (contract hunk list evidence-moved.md:568-574) |
| L974 | simplification / 7d | "...7d, worker (the starting table says "to find"): R23 (S-03 line 47), "Owner mapping 2026-11-18, status to the command the worker runs:", and R24 (line 50), "ONLY the coordinator makes these w..." | WORKER-CONTRACT.md:330 at pin 2: "By this table the coordinator starts a worker only for a `none` claim"; :334 (Handoff duty) lets the coordinator start the one work agent for worktree, full and full-submit; :23 defines the "Governed work agent" the coordinator starts with `worker-start` (PR #968) | changed: the quoted S-04 line 297 sentence is reworded and the coordinator now also starts the governed work agent Correct: gap-7 simplification, bullet 7d: quote `WORKER-CONTRACT.md:330` and `:334` instead of S-04 line 297 and say the claim-to-coordinator handoff (PR #968) is text a fold of the worker would touch; the outcome words are re-judged by the later task, not here. | evidence-moved.md:568, :573, :604, :635, :641 |
| L975 | simplification / 7e | "...7e, two stores (#777: "the watcher's claim store, `dispatch.json`, and the coordinator's adoption rows"; S-04 line 296: "the watcher store's `claimed` entry in `dispatch.json` (read-only)";..." | baseline 296 phrase stands at WORKER-CONTRACT.md:329 and baseline 298 maps to :331; R29's `WORKER-CONTRACT.md:298` (a requirements.md quote) is :331; issue-watcher-setup.md line 641 is outside the hunks of that file (181, 360, 710, 715-716) | unchanged: both quoted lines stand; S-16 line 641 is outside every hunk | none: outside every hunk (evidence-moved.md:118, :568-574) |
| L976 | simplification / 7f | "...7f, two approvals (#777: "Two human approvals: the claim approval and the plan approval."): `conflicts with R38 (A)`. The claim approval, "the `Approved` field set by an approver", is a star..." | baseline 59 maps to WORKER-CONTRACT.md:60 (WC-17) and baseline 300 to :351 (Plan approval), same text | unchanged: S-04 lines 59 and 300 are outside every hunk | none: outside every hunk (contract hunk list evidence-moved.md:568-574) |
| L977 | simplification / 7g | "...7g, grant rows (#777: "The per-issue grant: the owner's chat yes that lets the coordinator write to one issue."). The starting reading `none found` did not hold (search I-11). `requirements...." | baseline 303 is in hunk `-302,2 +353,7`; "post an issue write without that issue's grant row" stands at WORKER-CONTRACT.md:359 and "the grant-row rule is the control" at :353; R24's `WORKER-CONTRACT.md:300` quote maps to :351 | unchanged: quoted words stand at the pin 2 lines | evidence-moved.md:574, :568-574 |
| L979 | simplification / 7i | "...At the pin the code's allow-list also holds Implement (`src/superclaude/cli/issue_watch/predicates.py:321`, PR #944, S-243, S-253) while R22's text, unchanged at the pin (S-253), still names..." | Part 2: #772 has the same two comments (no new comment since the S-53 read); the Status table at WORKER-CONTRACT.md:330 still lists Research, Spec, Plan and Debug and adds that Implement at level `none` ends `implement_level_none` | unchanged: #772 question (a) is still unanswered (no new comment) | evidence-moved.md:2100, :635 |
| L985 | conflicts | "...(2) the ship-gate sentence of #777 and #733 is out of date at the baseline; K-3 records the same premise for #772 and #891." | Part 2: no new comment on #772 (evidence-moved.md:2100); the ship-gate sentence is #772's body text | unchanged: K-3 note about #772's premise; no change in #772's text | evidence-moved.md:2100 |

#### gap-8

| draft line | claim or field | the draft's assertion (quoted, at most 200 characters) | fact at pin 2 (path:line at pin 2, or the GitHub read with its time) | verdict | evidence-file line |
|---|---|---|---|---|---|
| L1016 | claims / G8.c1 (sub-claim) | "- G8.c1: a comment on an approved issue, by any login except the watcher's own, made at or after the approval time cancels the approval (the issue is skipped as `edited_after_approval` until..." | L1009 cites cli.py:596/:626-:627 and contract :311/:313, all same text at pin 2 | unchanged: its evidence line (L1009) cites only unchanged lines | none: outside every hunk (evidence-moved.md:377-380, :568-574) |
| L1017 | claims / G8.c2 (sub-claim) | "- G8.c2: the cancel is silent: the only record is a line in the local audit log and no one is told; `issue-watch status` does not read the log and nothing is written to GitHub. Live. Evidenc..." | L1025: #816 role unchanged; no moved path cited in the claim | unchanged: its table row (L1025) names #816 as 'does not cover' and that role is unchanged | evidence-moved.md:2069, :2099 |
| L1018 | claims / G8.c3 (sub-claim) | "- G8.c3: the own-login exemption makes the outcome depend on who comments (the watcher's login is exempt, every other login is not). Live for the mechanism; which person is on which side is..." | L1011: docs/designs/issue-watcher-status-pipelines.md:185 same text at pin 2 | unchanged: its evidence (L1011) cites design line 185, which is unchanged | none: outside every hunk (evidence-moved.md:141) |
| L1009 | premise / G8.c1 | "...counts it among its five gates (`:79`) and exits 1 when a gate fails (`issue_pipeline/cli.py:596` and `:626` to `:627`); it "writes nothing" (`claim_status.py:11` to `:12`), and the coordina..." | pin 1 -> pin 2: issue_pipeline/cli.py:596 -> :773 and :626-:627 -> :803-:804 (same text); WORKER-CONTRACT.md:311 -> :327 ("... that this coordinator now owns") and :313 -> :329; the cli.py hunks are insertions at 9, 11, 27 and 139-312 only | unchanged: pin 1 cites map to same text | none: outside every hunk (evidence-moved.md:377-380, :568-574) |
| L1011 | premise / G8.c3 | "...and the design says "own-login comments do not void an approval (`predicates.unchanged_since`), which is why the marker, not the login, tells a coordinator move from a person's move." (`docs..." | docs/designs/issue-watcher-status-pipelines.md:185 at pin 2 is the pin 1 line 185 (the only hunk of the file is an insertion at 216-217) | unchanged: design line 185 is unchanged at pin 2 | none: outside every hunk (evidence-moved.md:141) |
| L1012 | premise | "...The design accepts the risk: `docs/designs/issue-watcher-setup.md` (S-16, read now) line 635 "The design accepts these." (section 15.1, "Residual risks R10 to R18"); line 646 "\| R17 \| Any co..." | issue-watcher-setup.md lines 567, 635 and 646 keep their numbers at pin 2 (hunks at 181, 360, 710 and 715-716); #816 "does not cover" rests on its W8 body text, and Part 2's two new comments (accuracy check out_of_date, claim) are not read (UNVERIFIED) | unchanged: setup-guide lines 567, 635 and 646 are outside every hunk; #816's role is unchanged | none: outside every hunk (evidence-moved.md:118); evidence-moved.md:2099 |
| L1025 | coverage table / G8.c2 | "...#816 does not cover (S-125) \| `planned-unscheduled` (#775) \| `partly` \| #775 criterion 3 would close it if (b) is chosen: "If (b) is chosen, an approver can see the skip and the recovery ste..." | Part 2: #816 open, updated_at 2026-12-01T05:28:00Z, two new comments by ironbelly (7301798993 "Accuracy check for #816", verdict out_of_date; 7301799417 claim); the W8 sentence quoted by the draft is body text, not shown changed | unchanged: #816's role 'does not cover' is unchanged | evidence-moved.md:2069, :2099 |
| L1031 | coverage / search record | "...Read in full now: #775, #816. Read by matching lines (the lines that match cancel, void, unchanged, edited after, any commenter, R17, re-approv, approve again, 775, own login or silent): #77..." | the sentence lists titles and 'Read in full now: #775, #816' for the 2026-11-29 read; it asserts no state or comment count | unchanged: dated read record, no state sentence | evidence-moved.md:2099 |
| L1034 | coverage / search record | "...a story file exists for #816 (S-33) and #761 (S-02) and none for #775, #789, #776 and #918, as expected." | story-file listing at the baseline; Part 2 does not touch story files | unchanged: dated Glob record | none: no moved path cited |
| L1037 | coverage / search record | "...#816 Iteration 3, Backlog, no size, assignee ironbelly, milestone rel-7.0.0; #776 Backlog, no Iteration, size M; #918 Backlog, no Iteration, no size; #777 Iteration 3, Backlog, size S, assig..." | Part 2 (board read 2026-12-01T08:35:04Z to 08:35:12Z): #816 Status Spec, Iteration 3, Pipeline Full, no size; updated_at 2026-12-01T05:28:00Z (S-125 records 2026-11-28T16:33:23Z, Backlog) | changed: the #816 board fields of 2026-11-29T05:16Z differ from Part 2 Correct: gap-8 'Search before the verdict', bullet 'New cover found' (board fields read 2026-11-29T05:16Z): keep it as dated and add that #816 is Status Spec, Pipeline Full at 2026-12-01T08:35:12Z. | evidence-moved.md:2069, :2099 |
| L1045 | cover items / `issue-watcher-setup.md` lines 567, 635 and 646 (S-16) | "...`issue-watcher-setup.md` lines 567, 635 and 646 (S-16) \| design and runbook text: accepted risk R17 \| tracked at baseline; last change `95d4c010c` \| read 05:16Z \| "The design accepts these."..." | issue-watcher-setup.md:567, :635 and :646 at pin 2 have the same numbers and text; the file changed elsewhere (181, 360, 710, 715-716), so 'last change 95d4c010c' is a baseline-dated fact | unchanged: lines 567, 635 and 646 are outside every hunk | none: outside every hunk (evidence-moved.md:118) |
| L1047 | cover items / #816 (S-125) | "...#816 (S-125) \| neighbour (does not cover) \| Iteration 3, Backlog, no size, assignee ironbelly, milestone rel-7.0.0; OPEN; updatedAt 2026-11-28T16:33:23Z; story file exists (S-33) \| board 05:..." | Part 2: #816 open; Status Spec, Iteration 3, Pipeline Full, no size; updated_at 2026-12-01T05:28:00Z; 4 comments (2 new, both by ironbelly: 7301798993 accuracy check, verdict out_of_date, and 7301799417 claim comment); the row records Backlog, updatedAt 2026-11-28T16:33:23Z and "2 comments"  | changed: #816's board fields, updatedAt and comment count differ from Part 2 Correct: gap-8 cover items, row '#816 (S-125)': board field and state at read (Status Spec, Pipeline Full), updatedAt 2026-12-01T05:28:00Z and 4 comments; the role 'neighbour (does not cover)' stands unless the accuracy-check comment, not read here, changes the W8 text. | evidence-moved.md:2069, :2099 |
| L1050 | cover items / #722 (S-42), #698 (S-63), #753 (S-61) | "...`issue_pipeline/cli.py:329`) (S-253); no watcher file is in its diff (S-241), so the cancel rule is unchanged by it. #775 on #753: "Check its scope before taking option (d); it is not establ..." | pin 1 issue_pipeline/cli.py:329 is :506 at pin 2 (same text, 'cycle.validate_approvers(config.approvers_file) - co...'); #722, #698 and #753 are unchanged in Part 2 (S-42, S-63, S-61) | unchanged: the cited line moves with the same text | evidence-moved.md:380, :2075, :2077, :2078 |
| L1056 | state | "...#816 is `planned-scheduled` (Iteration 3) and does not touch this skip; #789 is `planned-unscheduled` and acts after the claim. Nothing is `built` that makes the skip visible or changes who..." | Part 2: #816 Iteration 3, Status Spec, no pull request listed for it; `planned-scheduled` still describes it | unchanged: #816 is still in Iteration 3 and nothing is built | evidence-moved.md:2069, :2099 |
| L1062 | remaining | "...#816 would give `status` an audit-log reader but counts exit codes 3 to 7 only, so a skip would need its own count or line." | the sentence rests on #816's W8 body text; Part 2 shows no body change | unchanged: role sentence about W8 (exit codes 3 to 7) | evidence-moved.md:2099 |
| L1068 | story mapping | "...#816 (`does not cover`: "exit 3, 4, 5, 6 or 7"), #789 (`does not cover`: a running worker, "after a claim"), #776 (`does not cover`; a route for option (c) only), #918 and #777 (`does not co..." | story-mapping sentence about #816's W8 text; Part 2 shows only two comments added | unchanged: #816 is still 'does not cover' for gap 8 | evidence-moved.md:2099 |
| L1082 | owner decision | "...which #816 (Iteration 3) would add, so it can follow that; (d) would change R37 and is only as precise as the shared login, by #775's own backlog review. A risk to weigh (INFERRED, not from..." | Part 2: #816 Iteration 3 (Status Spec); the sentence asserts only that it would add an audit-log reader | unchanged: #816 is still an Iteration 3 item | evidence-moved.md:2069 |
| L1083 | owner decision | "...`issue-watcher-status-pipelines.md:185`, `predicates.py:363`, S-253), so a change to either would need another way to tell a coordinator's move to Implement from a person's (INFERRED from th..." | docs/designs/issue-watcher-status-pipelines.md:185 at pin 2 is the pin 1 line (only hunk is the insertion at 216-217) | unchanged: pin 1 design line 185 is unchanged | none: outside every hunk (evidence-moved.md:141) |
| L1086 | owner decision | "...#816 gets a pull request or its W8 text counts exit-0 skips; #789 is built or its text names #775; #776 names re-approval; #722 or #753 gives an answer on who may approve, or #698 is reopene..." | Part 2: no pull request for #816 and its W8 text is not shown changed; issue-watcher-setup.md lines 567, 635, 646 are outside every hunk | unchanged: the triggers about #816 and the setup guide did not fire | evidence-moved.md:118, :2099 |

#### gap-9

| draft line | claim or field | the draft's assertion (quoted, at most 200 characters) | fact at pin 2 (path:line at pin 2, or the GitHub read with its time) | verdict | evidence-file line |
|---|---|---|---|---|---|
| L1103 | claims / G9.c1 (sub-claim) | "- G9.c1: the shared head of the level-none worker brief tells Research, Spec (both routes) and Debug workers, as it tells Plan workers, to follow the plan-approval rule WC-17 "after writing..." | claim still live at level none: head line worker-brief.txt:14, builder line brief.py:109, test lines test_brief.py:341-345 (same text); the evidence cites worker-brief.txt:12, brief.py:78 and test_brief.py:281 to :285 (baseline numbers) | changed: its evidence bullet quotes the brief docstring and 'prints nothing' that no longer stand at pin 2 Correct: gap-9 claims, G9.c1: keep the claim; correct its evidence bullet and the premise sentence as in the rows for L1095 and L1097. | evidence-moved.md:295, :319-323, :426-427, :1352-1354 |
| L1104 | claims / G9.c2 (sub-claim) | "- G9.c2: the approval record and predicates are keyed to the plan stage (`STAGE = "plan"`), and no text or test says what a report-writing worker does at that line, so the outcome is undefin..." | claim still live (STAGE = "plan" at stage_predicates.py:46, key line :297, cli.py:533); its evidence cites cli.py:301 and WORKER-CONTRACT.md:59, :297, :300 (baseline numbers, same text at :533, :60, :330, :351) | changed: its premise bullet's STAGE grep count differs at pin 2 Correct: gap-9 claims, G9.c2: keep the claim; correct the premise bullet's grep count as in the row for L1098. | evidence-moved.md:297, :333-337, :573 |
| L1095 | premise | "...`git diff --stat 44e877319 02076ed80ce47ac078d15bfacec47827b6722953 --` over `worker-brief.txt`, `brief.py`, `test_brief.py`, `approval_line.py`, `plan_hash.py` and `approval_record.py` of `..." | pin 2: brief.py has 7 hunks (LEVELS, `_governed`, `level` argument, docstring 4-7; PR #968), worker-brief.txt 2 (comment lines 1-9, a `[launch]` row at 33-35), test_brief.py 3 (level-argument test, governed tests at 240-301); the `Plan approval:` line stands at worker-brief.txt:14, the head-into-every-row line at brief.py:109, WC-17 at WORKER-CONTRACT.md:60 and the duty at :351 (same text), so G9.c1 still holds at level none | changed: the three files changed at pin 2, so 'prints nothing' no longer holds Correct: gap-9 premise, last sentence ('prints nothing ... G9.c1 holds at the pin as written'): add a pin 2 read that the three files changed (PR #968), the cited lines moved to worker-brief.txt:14, brief.py:109 and test_brief.py:341-345 with the same text, and WC-17 and the duty are :60 and :351. | evidence-moved.md:295-301, :426-427, :1352-1354, :568-574 |
| L1096 | premise | "...Re-read result: the file lines are `confirmed`, with one `changed` (the pin assertion is at line 285, the loop starts at 282); the #891 clause is `changed` (it is text of the `volatile` plan..." | worker-brief.txt:12 -> :14 and test_brief.py:281-285 -> :341-345 at pin 2 (same text; the loop that starts at 282 starts at :342) | unchanged: the lead's file lines map to the same text | none: outside every hunk (evidence-moved.md:426-427, :1352-1354) |
| L1097 | premise / G9.c1 | "...The module docstring, lines 4 and 5: "layout of ``src/superclaude/core/WORKER-CONTRACT.md`` section 5. It is used only at launch" and "level ``none``." So the gap is about briefs at launch l..." | baseline 4-5 are in hunk `-4,2 +4,4`; brief.py:4-7 at pin 2: "At launch level ``none`` it holds the Command: rows below. At a governed level (worktree, full, full-submit) it holds the head, the launch marker and the ``launch`` row, which points the worker at the rendered ``launch-prompt.md`` and has no Command: line."  | changed: the docstring quote 'used only at launch level none' no longer stands at brief.py lines 4-5 Correct: gap-9 premise, bullet G9.c1: replace the docstring quote by the pin 2 docstring (`brief.py:4-7`); the gap stays about the level none rows because the `Plan approval:` line of the head (worker-brief.txt:14) is unchanged. | evidence-moved.md:295, :319-323 |
| L1097 | premise / G9.c1 | "...`src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` (S-13, `44e877319`, read in full now, 30 lines): line 8 `[head]`; line 12 `Plan approval: after writing the plan, follow rule..." | baseline worker-brief.txt lines 8, 12, 14, 20, 22, 24, 27, 29 -> :10, :14, :16, :22, :24, :26, :29, :31; brief.py lines 78, 79, 19 -> :109, :110, :21 (outside every hunk, same text); "30 lines" is baseline-dated (the file has 35 lines at pin 2) | unchanged: cited template and builder lines move with the same text | none: outside every hunk (evidence-moved.md:426-427, :295-301) |
| L1097 | premise / G9.c1 | "...The contract names the same table, `src/superclaude/core/WORKER-CONTRACT.md` (S-04, `44e877319`, line 297, read now): "the brief it passes to `worker-start --spec` is built by `superclaude.c..." | WORKER-CONTRACT.md:330 at pin 2: "the brief it passes to `worker-start --spec` is built by `superclaude.cli.issue_pipeline.brief` with one row per Status: Research runs `/sc:research`;" and "Debug runs `/sc:troubleshoot` without `--fix`."  | unchanged: baseline 297 is in a hunk but the quoted words stand | evidence-moved.md:573, :635 |
| L1097 | premise / G9.c1 | "...The test pins it for every row, `tests/issue_pipeline/test_brief.py` (S-92, `44e877319`, lines 281 to 285, read now): ` assert "**WC-17. Plan approval is the reply to the worker's own ask..." | test_brief.py baseline 281-285 -> :341-345 (same text; the insertion at 240-301 comes before them); ROWS at baseline 34-56 is before the first hunk (-228) | unchanged: test lines move with the same text | none: outside every hunk (evidence-moved.md:1352-1354) |
| L1098 | premise / G9.c2 | "...`src/superclaude/cli/issue_pipeline/cli.py` (S-93, `44e877319`, read now): line 301 `approvals_dir, issue, stage_predicates.STAGE` (the adoption read), and `Grep` for `\bSTAGE\b\|stage_predic..." | baseline issue_pipeline/cli.py:301 -> :533 and lines 62-66 -> :66-:70; status-pipelines.md line 69 -> :70 ("It is not the plan-hash approval row" stands at :70); WORKER-CONTRACT.md:59 -> :60 and :300 -> :351 | unchanged: cli.py and design cites move with the same text | none: outside every hunk (evidence-moved.md:377-380, :141, :568-574) |
| L1098 | premise / G9.c2 | "...At the pin (S-253) the constant is still `STAGE = "plan"` (`stage_predicates.py:46`) with the same key line (`:297`) and adoption read (`cli.py:356`), and PR #938 (merge `ec31480aba1b87c169a..." | `git grep -n -w STAGE 6cc2e82... -- src/superclaude/cli/issue_pipeline` prints nine lines: the eight of pin 1 at new numbers (brief.py:110, cli.py:533, stage_predicates.py:46 and :297, worker-brief.txt:4 and :16, release.py:25 and :54) plus brief.py:68 (the same replace line inside `_governed`, PR #968); `STAGE = "plan"` is unchanged | changed: the STAGE grep prints nine lines at pin 2, one more than at pin 1 Correct: gap-9 premise, bullet G9.c2 (the pin paragraph): the STAGE grep count is nine lines at pin 2 (a second brief.py hit at :68); the plan-stage keying is unchanged. | evidence-moved.md:297, :333-337 |
| L1099 | premise | "...R29, line 55, status `built`: "The plan-hash approval row (`approval_record.py:132-153`) is created only when the worker's `ask` carries the plan hash (`WORKER-CONTRACT.md:298`) and never fr..." | R29's `WORKER-CONTRACT.md:298` maps to :331 ('Reserve before starting', outside every hunk); R34 item 5 is a quote of requirements.md (not a moved path); at pin 2 the brief builder takes a `level` argument (see the L1097 docstring row) | unchanged: quoted contract line moves with the same text; R34 is requirements.md text | none: outside every hunk (evidence-moved.md:568-574) |
| L1103 | claims / G9.c1 | "...the shared head of the level-none worker brief tells Research, Spec (both routes) and Debug workers, as it tells Plan workers, to follow the plan-approval rule WC-17 "after writing the plan"..." | worker-brief.txt:12 -> :14, brief.py:78 -> :109, test_brief.py:281-285 -> :341-345 (same text); the level-none rows and head are unchanged, the diff adds comment lines and a `[launch]` row only | unchanged: evidence numbers move, text and claim hold at level none | none: outside every hunk (evidence-moved.md:426-427, :295-301, :1352-1354) |
| L1104 | claims / G9.c2 | "...no text or test says what a report-writing worker does at that line, so the outcome is undefined. Live as a gap in the text; the runtime behavior is UNVERIFIED. Evidence above (`stage_predic..." | issue_pipeline/cli.py:301 -> :533; WORKER-CONTRACT.md:59 -> :60, :297 -> :330 (in a hunk, quoted words stand), :300 -> :351 | unchanged: cited contract and cli lines hold | evidence-moved.md:573, :568-574 |
| L1113 | coverage / decided cover | "...with the small test change at `test_brief.py:279`), run the transcript check, and build the plan half of the skill; hold the claim half until #722 is recorded." (`XLINK-02.md:156`), as does..." | test_brief.py:279 -> :339 ('def test_brief_points_at_the_plan_approval_rule_of_the_contract'), outside every hunk | unchanged: quote of the plan file; the test line maps to the same text | none: outside every hunk (evidence-moved.md:1352-1354) |
| L1116 | coverage / search record | "...Fetched in full and read by matching lines (Grep for `Research, Spec`, `report stage`, `report-writing`, `stage other than`, `worker-brief`, `brief.py`, `STAGE = `, `plan-hash`, `Spec and De..." | the sentence lists #698, #772, #733, #774 as read for the 2026-11-29 run; Part 2: #774's comment 7301654958 answers four questions on restart, change set, docs and backlog record and has no report-stage approval rule; #772 has no new comment | unchanged: dated read record; #774's new comment does not touch report-stage approval | evidence-moved.md:2100, :2145-2153 |
| L1119 | coverage / search record | "...I-08 re-checked with `Glob` for `.dev/iterations/iteration-3/stories/{776,891,772,698,733,761}.md` at the baseline: a story file exists for #698 (S-36), #733 (S-94), #772 (S-29) and #761 (S-..." | story-file listing at the baseline; no state sentence | unchanged: dated Glob record | evidence-moved.md:2073 |
| L1120 | coverage / search record | "...A title filter (approv, stage, report, Research, Spec, Debug) over the 65 matched 13: #776, #775, #698, #772, #722, #446, #918, #720, #603, #674 (open) and #765, #346, #354 (closed); only #7..." | titles only; #772 is a title match | unchanged: dated title filter | evidence-moved.md:2073 |
| L1121 | coverage / search record | "...Keyword search 2, same form with `research debug approval`: IronClaude limit 50, count 7, total 7: #776, #891, #761, #773, #772, #918 (all open) and #574 (closed, "Install and evaluate fast-..." | #772 is listed as a keyword hit with the others; no state sentence | unchanged: dated search result | evidence-moved.md:2073 |
| L1122 | coverage / search record | "...#772 Backlog, Iteration 3, size M, assignee ironbelly, no Pipeline; #698 Status Spec, Iteration 3, size M, assignee ironbelly, Pipeline Worktree." | Part 2 (board 2026-12-01T08:35:04Z to 08:35:12Z): #772 Status Spec, Iteration 3, Pipeline Full Submit, size M (S-53 records Backlog, Pipeline empty); updated_at 2026-12-01T07:52:23Z; events issue_field_added 07:52:25Z and status change 08:01:42Z by ironbelly; no new comment | changed: #772's board fields of 2026-11-29T05:26Z differ from Part 2 Correct: gap-9 'Search before the verdict', bullet 'New cover found' (board fields read 2026-11-29T05:26Z): keep as dated and add #772 Status Spec, Pipeline Full Submit at 2026-12-01T08:35:12Z. | evidence-moved.md:2073, :2100 |
| L1128 | cover items / #776 (S-39) | "...all line numbers in its text hold at the baseline (lines 12, 45, 279 to 288) \|" | the baseline claim stands; at pin 2 the numbers 12 and 279-288 are worker-brief.txt:14 and test_brief.py:339-348 (same text); stage_predicates.py:45 is not a moved path | unchanged: the #776 text's line numbers hold at the baseline (dated claim) | none: outside every hunk (evidence-moved.md:426-427, :1352-1354) |
| L1129 | cover items / #891 (S-43) | "...The coordinator's documented plan-approval flow mirrors the label and Status after approval (`src/superclaude/core/WORKER-CONTRACT.md:300`)" and "Preserve existing approval, assignment and l..." | the quoted `WORKER-CONTRACT.md:300` is :351 at pin 2 ('Plan approval.'); the sentence is #891's own text | unchanged: a quote of #891's body; the quoted contract line maps to the same text | none: outside every hunk (contract hunk list evidence-moved.md:568-574) |
| L1130 | cover items / #772 (S-53) | "...Status Backlog, Iteration 3, size M, assignee ironbelly \| board 05:26Z; fetched in full and read by matching lines 05:25Z \| The matching lines are about the relaunch sentence and tests (`wor..." | Part 2: #772 Status Spec, Iteration 3, Pipeline Full Submit, size M; updated_at 2026-12-01T07:52:23Z (S-53 records Backlog and no Pipeline) | changed: #772's board fields of 2026-11-29T05:26Z differ from Part 2 Correct: gap-9 cover items, row '#772 (S-53)': board field and state at read (Status Spec, Pipeline Full Submit at 2026-12-01T08:35:12Z); role 'neighbour (K-3; does not cover)' unchanged. | evidence-moved.md:2073, :2100 |
| L1130 | cover items / #772 (S-53) | "...`worker-brief.txt:17`, `test_brief.py:242`), not about the approval line at report stages. Its question (a) "Should the Status chain Research to Spec to Plan through the watcher" decides whe..." | worker-brief.txt:17 -> :19 ('Relaunch: In review fails the project check ...') and test_brief.py:242 -> :302 ('def test_the_brief_says_a_relaunch_needs_the_status_moved_back'), outside every hunk | unchanged: the two line cites move with the same text | none: outside every hunk (evidence-moved.md:426-427, :1352-1354) |
| L1132 | cover items / #698 (S-63), #722 (S-42) | "...`approval_excluded_ids` subtracted, `cli.py:329`; the release check, `release.py:48` to `:62`) and its commit `c739bc035` adds no line that names a report stage (`git show --format= c739bc03..." | issue_pipeline/cli.py:329 (pin 1) -> :506 at pin 2; the release check lines are not moved paths | unchanged: pin 1 cli.py:329 maps to the same text | none: outside every hunk (evidence-moved.md:377-380) |
| L1133 | cover items / #957 (S-251) | "...paths of another checkout whose lines are the same lines at the pin (`worker-brief.txt:12`, `test_brief.py:279` to `:288`, S-253). Deciding sentence, which leaves the report stages to #776:..." | worker-brief.txt:12 -> :14 and test_brief.py:279-288 -> :339-348 at pin 2 (same text); #957 is unchanged in Part 2 (S-251, updated_at 2026-11-30T21:09:22Z) | unchanged: the pin 1 numbers move with the same text | none: outside every hunk (evidence-moved.md:426-427, :1352-1354); evidence-moved.md:2080 |
| L1134 | cover items / `WORKER-CONTRACT.md` lines 59, 297 and 300 (S-04), `issue-wa | "...`WORKER-CONTRACT.md` lines 59, 297 and 300 (S-04), `issue-watcher-status-pipelines.md:69` (S-17), R29 and R34 (S-03 lines 55 and 60) \| tracked rule text, a neighbour and not a cover item (R2..." | WORKER-CONTRACT.md:59 -> :60, :297 -> :330 (in a hunk, words stand), :300 -> :351; issue-watcher-status-pipelines.md:69 -> :70 (same text) | unchanged: baseline cites map to the same text | evidence-moved.md:573, :141, :568-574 |
| L1137 | state | "...at the pin the same holds, the brief, its builder and its test being unchanged (premise, S-253). #891 was `planned-unscheduled` at the read of 2026-11-29 (a partial claim run, no pull reques..." | pin 2: the three files changed (PR #968); the line still goes into every row at brief.py:109 and test_brief.py:341-345 pins it; baseline `brief.py:78` and `test_brief.py:285` are :109 and :345 | changed: brief.py, worker-brief.txt and test_brief.py are no longer unchanged at pin 2 Correct: gap-9 state: replace 'the brief, its builder and its test being unchanged (premise, S-253)' by the pin 2 reading (files changed by PR #968, line and pin test still present). | evidence-moved.md:295-301, :426-427, :1352-1354 |
| L1141 | remaining | "...the brief, contract (`WORKER-CONTRACT.md:59`), design note and tests have to agree with it (#776 criterion 4); the choice also decides whether `stage_predicates.py`, `cli.py` and `approval_l..." | WORKER-CONTRACT.md:59 -> :60 (WC-17), outside every hunk; cli.py here is issue_pipeline/cli.py | unchanged: baseline cite maps to the same text | none: outside every hunk (contract hunk list evidence-moved.md:568-574) |
| L1142 | remaining | "...#957 (S-251) would change the same `Plan approval:` line of the shared head (`worker-brief.txt:12`), WC-17 and the test that pins the line for every row (`test_brief.py:279` to `:288`, the s..." | worker-brief.txt:12 -> :14 and test_brief.py:279-288 -> :339-348 at pin 2 (same text) | unchanged: the pin 1 numbers move with the same text | none: outside every hunk (evidence-moved.md:426-427, :1352-1354) |
| L1144 | remaining | "...If the chain of #891 or #772 (a) is built, the same answer is needed for a Spec worker that is followed by a Plan stage (the `volatile` plan names it; K-3 carries the stage-flow conflict). A..." | level-none rows (worker-brief.txt:22-32) and head unchanged in text; refs/claim.md:83 -> :85 ('--pipeline full ignores the line') and refs/chains.md:34-35 -> :36-37 (same text); #772 (a) still unanswered (no new comment, Part 2) | unchanged: the level-none brief and the cited chain lines hold | none: outside every hunk (evidence-moved.md:426-427, :934-935, :966-980); evidence-moved.md:2100 |
| L1150 | story mapping | "...Read, not named by the story for gap 9: #772 (`does not cover`: stage flow, K-3), #733 (`does not cover`: its own brief row), #698 and #722 (`does not cover`: who may approve), #957 (S-251,..." | Part 2: #772 has no new comment; its role sentence rests on its body | unchanged: #772 'does not cover' role is unchanged | evidence-moved.md:2100 |
| L1154 | conflicts | "**conflicts**: K-3 (stage flow, gaps 3, 9 and 10) names gap 9 by link: its sides are #772 question (a) against the chain of #891, and the launch prompt (gap 10); none of them is about the ap..." | refs/chains.md:34-35 -> :36-37 and refs/claim.md:83 -> :85 (same text, outside every hunk); Part 2: #772 has no new comment | unchanged: K-3 cites hold; #772 (a) still unanswered | none: outside every hunk (evidence-moved.md:934-935, :966-980); evidence-moved.md:2100 |
| L1157 | owner decision | "...`worker-brief.txt:12`, unchanged at the pin, S-253): is a plan approved once for the whole plan stage, at its first hash ("One approval covers the plan stage as a whole"), or again for each..." | worker-brief.txt:12 -> :14 and WORKER-CONTRACT.md:59 -> :60 at pin 2 (same text) | unchanged: the line is unchanged in text, only its number moves | none: outside every hunk (evidence-moved.md:426-427, :568-574) |
| L1159 | owner decision | "...(A) The `Plan approval:` line appears only in the Plan row of the brief: "move the `Plan approval:` line from `[head]` into the plan row only (small change to `worker-brief.txt` and the test..." | the sentence quotes #776's backlog review (`worker-brief.txt` and `test_brief.py:279`); at pin 2 test_brief.py:279 is :339 | unchanged: a quote of #776's own text | none: outside every hunk (evidence-moved.md:1352-1354) |
| L1167 | owner decision | "...Did not fire (S-253): `worker-brief.txt` line 12, `brief.py` line 78 and `test_brief.py:281` to `:285` are unchanged (the `git diff --stat` of the premise prints nothing); `STAGE = "plan"` (..." | pin 2: worker-brief.txt line 12 is :14 (the `[head]` is now :10), brief.py line 78 is :109, test_brief.py:281-285 is :341-345, all same text, so the triggers fire in line position only; the `git diff --stat` of the premise prints the three files; `cli.py:301` is :533, the duty at line 300 is :351, WC-17 is :60 | changed: three of the 'did not fire' lines moved and the diff stat is not empty at pin 2 Correct: gap-9 re-check when, closing sentence ('Did not fire (S-253)'): rewrite for pin 2: the three lines moved (14, 109, 341-345) with the same text, and the diff stat of the premise is not empty (PR #968). | evidence-moved.md:295-301, :426-427, :1352-1354 |

#### gap-10

| draft line | claim or field | the draft's assertion (quoted, at most 200 characters) | fact at pin 2 (path:line at pin 2, or the GitHub read with its time) | verdict | evidence-file line |
|---|---|---|---|---|---|
| L1193 | claims / G10.c1 (sub-claim) | "- G10.c1: no path runs `/sc:implement` through the watcher. Live at the baseline. At the pin `premise stale: an Implement claim at level full runs /sc:implement (launch.py:36 and :44, predic..." | claim stands (an Implement claim at level full runs /sc:implement; launch-prompt.md:59-60 unchanged); WORKER-CONTRACT.md:330 and worker-brief.txt:7-9 differ from the quotes; the agent is started by the coordinator (:334) | changed: the claim's premise-stale evidence quotes S-04 line 297 and S-13 line 7, which are reworded at pin 2 Correct: gap-10 claims, G10.c1 and its premise bullet: apply the corrections of the L1177 rows (S-04 297 quote, S-13 line 7 quote, 'launched agent', the diff-stat sentence). | evidence-moved.md:573, :635, :426, :440-448 |
| L1194 | claims / G10.c2 (sub-claim) | "- G10.c2: at Full the instruction "only run the stage command" is not checked by code. `premise stale in part` (gate open and a guard that checks commit, push, pull request and merge at Full..." | claim stands (no code holds a Full claim to its chain; the guard has no stage input at pin 2); hooks.json has a Stop block (PR #981) and the guard changed by PR #968 | changed: the premise paragraph says hooks.json is unchanged and the guard changed only by PR #944 Correct: gap-10 claims, G10.c2 and its premise bullet: apply the corrections of the L1178 rows ('hooks.json is unchanged', the guard history). | evidence-moved.md:656, :688-689, :702-709 |
| L1195 | claims / G10.c3 (sub-claim) | "- G10.c3: the Worktree level plan block says both "wait for a person to type /sc:implement" and "never run /sc:implement for this stage" (lines 25 and 45). Live at the baseline and at the pi..." | launch-prompt.md:29 and :51 same text at pin 2 (hunk only at :16); the line 16 edit (PR #990) is recorded in the L1179 row | unchanged: the two lines are unchanged at pin 2 | none: outside every hunk (evidence-moved.md:1289) |
| L1177 | premise / G10.c1 | "...The stage command never builds: S-81 line 81 (the sentence ends the Wave 5 item that writes `next-steps.md`; #772 and #891 give line 80, one line off at the baseline): "The stage command nev..." | baseline refs/claim.md:81 is in hunk `-81 +83` (PR #990); "The stage command never runs" is gone since pin 1 (the draft says so in the same line) and the replacement "Only the implement stage, and the chains that reach it at level `full` or `full submit`, run `/sc:implement`; no other chain runs `/sc:implement` or `/task`." stands at refs/claim.md:83 at pin 2 | unchanged: baseline-dated; the sentence was already replaced at pin 1 and the replacement stands at pin 2 | evidence-moved.md:967, :1018 |
| L1177 | premise / G10.c1 | "...S-04 line 297 (Grep now): "Claims at the other levels (`worktree`, `full`, `full submit`) launch their own agent, which runs the stage command from its launch prompt; the coordinator starts..." | baseline 297 is in hunk `-296,2 +329,2`; WORKER-CONTRACT.md:330 at pin 2: "Claims at the other levels (`worktree`, `full`, `full-submit`) are started by the coordinator through the Handoff duty below, from a handoff record the claim wrote; that agent runs the stage command from its launch prompt, and the brief for it is built with a `level` slot (the `launch` row), not with the table above."; tests/skills/test_worker_contract.py:3925 asserts `"no brief has a level slot" not in duties` (PR #968) | changed: the quoted S-04 line 297 sentence is gone at pin 2 Correct: gap-10 premise, bullet G10.c1: replace the S-04 line 297 quote ('launch their own agent ... the coordinator starts no worker for them and no brief has a level slot') by the pin 2 sentence at `WORKER-CONTRACT.md:330`; the coordinator now starts the work agent from the claim's handoff record. | evidence-moved.md:573, :635, :1725 |
| L1177 | premise / G10.c1 | "...At level `none` the worker brief has no implement row either: S-13 line 7 "runs /sc:implement, /task, a commit or a push. The debug row has no --fix." and the `Command:` lines (21, 23, 25, 2..." | baseline lines 1-7 are in hunk `-1,7 +1,9`; worker-brief.txt:7-9 at pin 2: "made. The four level none rows run no /sc:implement, /task, a commit or a push, and the debug row has no --fix. The launch row (governed levels) runs the chain of the rendered launch prompt, which can include /sc:implement and, at level full-submit, a commit and a push."; the `[launch]` row is at :33-35; the Command lines map to :23, :25, :27, :28, :30, :32 (same text) | changed: the quoted worker-brief.txt line 7 is reworded and the brief now has a launch row that can run /sc:implement Correct: gap-10 premise, bullet G10.c1: replace the S-13 line 7 quote by worker-brief.txt:7-9 and say that the brief now has a `launch` row (:33-35) whose chain can include /sc:implement; the four level none rows still have no implement row. | evidence-moved.md:426-427, :440-448, :453-455 |
| L1177 | premise / G10.c1 | "...S-135 line 9 (Grep now): "The rows stop before ``/sc:implement`` and ``/task``". The `/sc:workflow` command hands off only on request: S-151 line 43, `--handoff` default `none`. Three routes..." | baseline brief.py line 9 -> :11 at pin 2 ('The rows stop before ``/sc:implement`` and ``/task``'), outside every hunk (docstring hunk is lines 4-5) | unchanged: cited builder line moves with the same text | none: outside every hunk (evidence-moved.md:295-301) |
| L1177 | premise / G10.c1 | "...A manual claim at Full without `--stage` does run it: S-145 line 5, "The agent ran the default chain by itself: `/sc:workflow` (quick, no handoff) then `/sc:implement`." (the default chains..." | baseline refs/claim.md:82 -> :84 ("`full` for a bug (every bug, including a complex one)", outside every hunk); refs/chains.md rows 11-16 at pin 2: rows 12-13 are in hunk but all six rows still end in `/sc:implement` (chains.md:11-16) | unchanged: default-level cites hold | evidence-moved.md:934-935, :949-950; none: claim.md:82 outside every hunk (:966-980) |
| L1177 | premise / G10.c1 | "...At level `full` the launched agent runs `/sc:implement` on the issue's one tasklist (`launch-prompt.md:59` to `:60`, block `implementfull`), and a Spec or Plan claim at level `full` or `full..." | refs/claim.md:131 at pin 2: "Runs only when `--pipeline` is not `none`. It never starts an agent: the claim runs no `launch`, no Orca agent start and no `pending`."; WORKER-CONTRACT.md:334: "A claim at one of these levels starts no agent ... The coordinator then starts the one work agent"; the block `implementfull` (launch-prompt.md:59-60) is unchanged | changed: the launched-agent wording no longer describes how the agent starts Correct: gap-10 premise, bullet G10.c1: say 'the work agent the coordinator starts from the claim's handoff record' where it says 'the launched agent' (PR #968); the line numbers launch-prompt.md:59-60 stay. | evidence-moved.md:970, :1036-1038, :574, :641 |
| L1177 | premise / G10.c1 | "...in place of the sentence of S-81 line 81, `refs/claim.md:81` now reads "Only the implement stage, and the chains that reach it at level `full` or `full submit`, run `/sc:implement`; no other..." | launch-prompt.md:53-54, :56-57, :59-60 unchanged (hunk only at line 16); refs/chains.md:34-35 -> :36-37 (same text); WORKER-CONTRACT.md:324 -> :358 (same text 'Continuation of Implement'); WORKER-CONTRACT.md:314 maps into hunk 314+1 -> 330+1 and 'no brief row exists for it' stands at :330 | unchanged: the other pin 1 cites hold | none: outside every hunk (evidence-moved.md:1289); evidence-moved.md:573 |
| L1177 | premise / G10.c1 | "...`git diff --stat 44e877319` over `worker-brief.txt` and `brief.py` prints nothing). #891 is CLOSED `completed` 2026-11-30T19:28:33Z with project 2 Status Done (S-43)." | worker-brief.txt (2 hunks) and brief.py (7 hunks) differ between 44e877319 and pin 2 (PR #968); the level-none brief has no implement row at pin 2 (WORKER-CONTRACT.md:330: 'no brief row exists for it') | changed: the 'git diff --stat ... prints nothing' sentence is false at pin 2 Correct: gap-10 premise, bullet G10.c1: the clause '`git diff --stat 44e877319` over `worker-brief.txt` and `brief.py` prints nothing' is a pin 1 read; add the pin 2 read (both files changed by PR #968; the level none rows still have no implement row). | evidence-moved.md:295-301, :426-427, :573 |
| L1178 | premise / G10.c2 | "...All three facts hold at the baseline: S-142 line 12 is "2. `<command with its flags, using the path printed by step 1>`" and line 6 carries the `--stage` lines; S-143 has no text `next-steps..." | orca_worktree.py render_prompt baseline 789-791 -> :884-886; test_issue_protocol.py baseline 343 -> :348, 383-385 -> :388-390, 543 -> :548, 553 -> :558, 886-887 -> :904-905, 898-901 -> :917-920 (same text); next-steps.md template is not a moved path; `git grep -n -c next-steps` over the scripts folder at pin 2 prints nothing | unchanged: template, script and test cites move with the same text | none: outside every hunk (evidence-moved.md:1142-1154, :1458-1481) |
| L1178 | premise / G10.c2 | "...The guard (S-140) is registered on both events (S-141 lines 67 and 120) and holds the level grid of S-139 lines 94 and 95: "\| IMPL, TURN \| B \| A \| A \| A \|" and "\| SUBMIT, COMMIT, PUSH, SKILL..." | hooks.json:67 and :120 keep their numbers and text; launch-level-guard.sh baseline 805, 808 -> :812, :815 (same text 'IMPL:WA \| IMPL:F \| ...'); launch-prompt.md baseline 28 -> :34 | unchanged: registration and grid lines hold | none: outside every hunk (evidence-moved.md:656, :688-689, :1289) |
| L1178 | premise / G10.c2 | "...and `hooks.json` is unchanged; PR #944 (S-243) changed the guard only by four comment lines and a pattern line that now also names `issue-pipeline advance` (`launch-level-guard.sh:454` to `:..." | hooks.json:190-200 at pin 2 add a `Stop` block with command `~/.claude/hooks/worker-stop-guard.sh` (timeout 5; PR #981); the launch-level-guard registrations at :67 and :120 are unchanged | changed: hooks.json is not unchanged at pin 2 Correct: gap-10 premise, bullet G10.c2 (the pin paragraph): 'hooks.json is unchanged' is wrong at pin 2: PR #981 added a Stop block (hooks.json:190-200); the registrations at :67 and :120 are unchanged. | evidence-moved.md:656, :668-678 |
| L1178 | premise / G10.c2 | "...PR #944 (S-243) changed the guard only by four comment lines and a pattern line that now also names `issue-pipeline advance` (`launch-level-guard.sh:454` to `:459`), and a case-insensitive `..." | pin 1 line 459 is in hunk `-459 +462`: launch-level-guard.sh:458-460 at pin 2 add three comment lines on `handoff-create` and `handoff-mark`, and :462 adds `*issue-pipeline*handoff-mark* \| *issue-pipeline*handoff-create*` to the pattern, which still names `advance`; `git grep -n -i stage` over the script at pin 2 prints only :456 | changed: the guard changed again at pin 2 (PR #968); the no-stage-input statement still holds Correct: gap-10 premise, bullet G10.c2 (pin paragraph): add that PR #968 changed the guard again (three comment lines at :458-:460 and the pattern at :462); the 'guard has no stage input' statement still holds. | evidence-moved.md:688-689, :702-709 |
| L1178 | premise / G10.c2 | "...The guard's grid keeps its text at `launch-level-guard.sh:809` (`IMPL:WA \| IMPL:F \| IMPL:FS \| TURN:WA \| TURN:F \| TURN:FS) ;;`) and `:812`, its approval check at `:351` to `:355`, and `hooks...." | launch-level-guard.sh pin 1 :809 and :812 -> :812 and :815, :351-:355 unchanged; orca_worktree.py pin 1 :759-:763, :792-:794, :795-:797 -> :848-:852, :881-:883, :884-:886; tests/skills/test_issue_protocol.py:1214 -> :1237 (same text) | unchanged: grid, approval check and prompt-script cites hold | none: outside every hunk (evidence-moved.md:688-689, :1142-1154, :1458-1481) |
| L1178 | premise / G10.c2 | "...The instruction changed: at level `full` the chain of a Spec or Plan claim runs on to `/sc:implement` by design (`refs/claim.md:81`, `refs/chains.md:34` and `:35`), so "only the stage comman..." | refs/claim.md pin 1 :81 is in hunk `-81 +83` and the sentence 'Only the implement stage, and the chains that reach it ...' stands at :83; refs/chains.md:34 and :35 -> :36 and :37 (same text) | unchanged: the sentence about the chain stands at the pin 2 lines | evidence-moved.md:967, :1018; none for chains (outside every hunk, :934-935) |
| L1179 | premise / G10.c3 | "...The rendered prompt for `--pipeline worktree --stage plan` is `common`, `worktree`, `plan` and `result` (S-143 lines 789 to 791), so it holds S-14 line 23 "Do not run `/sc:implement`, `/task..." | orca_worktree.py baseline 789-791 -> :884-886; launch-prompt.md baseline 23, 25, 45 -> :27, :29, :51 (outside every hunk, same text); the draft's own pin 1 numbers :27, :29, :51 are the pin 2 numbers | unchanged: render_prompt and prompt-block cites hold | none: outside every hunk (evidence-moved.md:1289) |
| L1179 | premise / G10.c3 | "...Nothing edited the file since the gap was written: S-14 last change `2ea524514` (2026-11-20), and PR #851 does not list `launch-prompt.md` among its 48 files (S-50). The two lines can be rea..." | pin 2: one hunk at launch-prompt.md:16 (PR #990, commits 96f9ae63a, 773658fe4, b92a98f24): "Run each step of `next-steps.md`, in order. A step that is a slash command is run by invoking its command through the Skill tool in this session. Never read a command file and carry it out by hand, and never run a step inside a subagent. The one shell step you may run is the criteria `append` of a design chain, and only in this exact form ..."; lines 27, 29, 31, 34, 51 are unchanged | changed: launch-prompt.md was edited again at pin 2 (line 16) Correct: gap-10 premise, bullet G10.c3 (the pin paragraph): add 'at pin 2 launch-prompt.md changed at line 16 only (PR #990); lines 27, 29, 31 and 51 are unchanged'. | evidence-moved.md:1289, :1301 |
| L1179 | premise / G10.c3 | "...At the pin (S-253) the conflict is narrowed, not removed: baseline lines 23, 25 and 45 keep their text at `launch-prompt.md:27`, `:29` and `:51`, and both blocks still render for `--pipeline..." | launch-prompt.md:27, :29, :31, :51 same text (hunk only at :16); orca_worktree.py:760 -> :849 ('"plan": {"worktree": "plan", "full": "planfull"}'); issue-watcher-status-pipelines.md:197 unchanged | unchanged: the conflict lines and the new paragraph are unchanged at pin 2 | none: outside every hunk (evidence-moved.md:1289) |
| L1179 | premise / G10.c3 | "...The test still exempts the plan stage (`tests/skills/test_issue_protocol.py:386` to `:388`, `or (stage == "plan")`) and the new paragraph is checked by two other tests at the pin (`tests/ski..." | tests/skills/test_issue_protocol.py pin 1 :386-:388 -> :388-:390 (`or (` / `stage == "plan"` / `)`); tests/skills/test_issue_orca_worktree.py:1277-1280 -> :1300-1303; tests/skills/test_worker_contract.py:3992-3997 -> :4209-4214; baseline 383-385 -> :388-:390 | unchanged: the test cites move with the same text | none: outside every hunk (evidence-moved.md:1398-1400, :1458-1481, :1702-1726) |
| L1184 | premise / #772 (S-53, body re-read now) | "...#772 (S-53, body re-read now) \| Problem 2: "Every level above None is switched off today: `GOVERNED_LEVELS_ALLOWED = False` (`src/superclaude/cli/issue_watch/launch.py:48`), and such an issu..." | Part 2: #772 has no new comment; the ship-gate sentence is its body text and is not shown changed | unchanged: the row quotes #772's body | evidence-moved.md:2073, :2100 |
| L1185 | premise / #772 | "...S-139 line 631: "The owner decided (2026-11-24 and 25) that the watcher's gate is one boolean for all levels"; Step 5 is still satisfiable because nothing needs to change \|" | docs/designs/sc-issue-launch-level-hook.md:631 at pin 2 is the baseline line (the only hunk is the insertion at 654-655); #772's Out of Scope text is body text | unchanged: S-139 line 631 is outside every hunk | none: outside every hunk (evidence-moved.md:272) |
| L1186 | premise / #891 (S-43, body and 3 comments re-read now) | "...Issues 772 and 774 repeat the old "closed" text." \|" | Part 2: #772 has no new comment and only field and status events (updated_at 2026-12-01T07:52:23Z); #774 is unchanged except comment 7301654958, which answers the contract-line and docs questions (not the gate); the quoted sentence is #918's text | unchanged: a quote of #918 about #772 and #774 repeating the old gate text; their bodies are not shown changed | evidence-moved.md:2072, :2073, :2100, :2145-2153 |
| L1188 | premise | "...The first half is true at the baseline (S-140 line 805), the second is out of date. `premise stale: launch.py:48 is True at the baseline (PR #851)`." | launch-level-guard.sh:812 at pin 2 is 'IMPL:WA \| IMPL:F \| IMPL:FS \| TURN:WA \| TURN:F \| TURN:FS) ;;' (baseline 805) | unchanged: baseline line 805 maps to the same text | none: outside every hunk (evidence-moved.md:688-689) |
| L1189 | premise | "...which is the third description of Full that #772 Problem 2 lists as UNVERIFIED (the board itself is not re-read, UNVERIFIED)." | Part 2: #772 has no new comment; the sentence concerns its body | unchanged: sentence about #772 Problem 2 (the three descriptions of Full) | evidence-moved.md:2100 |
| L1190 | premise | "...Confirmed: `launch-prompt.md:25` against `:45` still contradict; #733 B8 keeps an implement row out of the brief; #442 and PR #851 passed the guard observations and opened the gate; both shi..." | launch-prompt.md:29 and :51 at pin 2 (baseline 25, 45), same text, outside every hunk | unchanged: baseline lines 25 and 45 map to the same text | none: outside every hunk (evidence-moved.md:1289) |
| L1193 | claims / G10.c1 | "...At the pin `premise stale: an Implement claim at level full runs /sc:implement (launch.py:36 and :44, predicates.py:321, launch-prompt.md:59 to :60, S-253), PR #944 (S-243)`; it leaves the r..." | launch-prompt.md:59 and :60 (block `implementfull`) unchanged at pin 2; launch.py and predicates.py are not moved paths | unchanged: cited prompt lines are unchanged | none: outside every hunk (evidence-moved.md:1289) |
| L1194 | claims / G10.c2 | "...the gate and the guard grid read as at the baseline (`launch.py:49`, `launch-level-guard.sh:809` and `:812`, S-253), the instruction is now the stage's chain for the level (`refs/claim.md:81..." | launch-level-guard.sh:809, :812 (pin 1) -> :812, :815 (same text); refs/claim.md pin 1 :81 -> :83 (in hunk, sentence stands) | unchanged: grid lines and the chain sentence hold | none: outside every hunk (evidence-moved.md:688-689); evidence-moved.md:967, :1018 |
| L1195 | claims / G10.c3 | "...Live at the baseline and at the pin (`launch-prompt.md:29` and `:51`, narrowed by `:31`, S-253). Evidence above; the quoted words are not verbatim." | launch-prompt.md:29, :31, :51 same text at pin 2 | unchanged: lines 29, 31 and 51 are unchanged | none: outside every hunk (evidence-moved.md:1289) |
| L1197 | coverage | "...K-3 caps the build-step and wording rows (#772 questions (b) and (d) are open and #891 specifies the opposite for the build step, equal rank); at the pin that build step is in code in part (..." | Part 2: #772 has the same two comments (no answer to (b) or (d)); state `planned-scheduled` still describes it (Iteration 3) | unchanged: #772 (b) and (d) are still open | evidence-moved.md:2073, :2100 |
| L1201 | coverage table / G10.c1 | "...#891 CLOSED `completed` 2026-11-30T19:28:33Z (S-43): `built` for the parts PR #944 (merge `ab94754f38be71eda5f80d07b6d4ecdfb76d8f44`, 2026-11-30T02:49:42Z, S-243) and PR #946 (merge `aa48fb1..." | launch-prompt.md:59-60 unchanged; WORKER-CONTRACT.md:324 -> :358 (same text); #772 Iteration 3, Status Spec at pin 2 (still `planned-scheduled`) | unchanged: cited prompt and contract lines hold; #772 state matches | none: outside every hunk (evidence-moved.md:1289, :568-574); evidence-moved.md:2073 |
| L1202 | coverage table / G10.c2 | "...G10.c2 \| yes (in part) \| #772 (c) and acceptance 5 (S-53) \| #772 `planned-scheduled` \| `partly` \| (c) is the claim as a question: "(c) Can a code check make sure a stage claim holds only the..." | Part 2: #772 has no new comment (acceptance 5 and (c) still unanswered); #818 has two new comments (accuracy check out_of_date, claim) and its role sentence (permission mode of launched sessions) is body text, not shown changed | unchanged: #772 and #818 role sentences are unchanged | evidence-moved.md:2073, :2076, :2100, :2101 |
| L1203 | coverage table / G10.c3 | "...G10.c3 \| yes \| #772 Problem 3, acceptance 4 and Step 3 (S-53); #891 Step 2 pulls the other way (CLOSED `completed`, S-43; built in part by PR #944, S-243) \| #772 `planned-scheduled` \| `partl..." | launch-prompt.md:29, :31, :51, :53-54, :56-60 unchanged; the #891 Step 2 quote (`commands/issue.md`, `refs/claim.md`) is issue text; #772 still unanswered | unchanged: cited prompt lines and quoted issue text hold | none: outside every hunk (evidence-moved.md:1289) |
| L1205 | coverage / decided cover | "...At the pin the Plan row's level `full` cell reads "as above, then continues with the implement step of the chain (section 14.4)" (`issue-watcher-status-pipelines.md:21`, S-253)." | docs/designs/issue-watcher-status-pipelines.md:21 at pin 2 is the pin 1 line 21 ('as above, then continues with the implement step of the chain (section 14.4)'); baseline line 21 is in a base->pin 2 hunk already recorded by the draft; #772 state unchanged | unchanged: pin 1 design lines are unchanged at pin 2 | none: outside every hunk (evidence-moved.md:141) |
| L1208 | coverage / search record | "...matched 36 titles. By title only #891 and #772 are about a build step or the stage command; #733 and #734 (unattended modes), #918, #442, #678, #825 (launch-level guard), #818 (permissions o..." | titles only; #771, #772 and #818 appear as title matches; no state sentence | unchanged: dated title filter | evidence-moved.md:2064, :2073, :2076 |
| L1211 | coverage / search record | "...I-08, re-checked with Glob: a story file exists for #772 (S-29), #733 (S-94), #442 (S-138), #825 and #818 (S-34); none for #891, #918, #678, #734, #689, #832." | story-file listing at the baseline; no state sentence | unchanged: dated Glob record | evidence-moved.md:2073, :2076 |
| L1212 | coverage / search record | "...#394 (closed, the guard feature, whose design is S-139) and #841, #596, #643, #593 (closed observation targets); none is cover. Coder limit 50, count 2, total 2 (#432 open and #202 closed; t..." | docs/designs/sc-issue-launch-level-hook.md is not changed except the insertion at 654-655 | unchanged: neighbour sentence about S-139 (the guard's design) | none: outside every hunk (evidence-moved.md:272) |
| L1213 | coverage / search record | "...#772 Iteration 3, Backlog, size M, assignee ironbelly; #818 Iteration 3, Backlog, no size, assignee ironbelly; #825 Iteration 3, Backlog, size S, assignee ironbelly; #891 Iteration 3, Status..." | Part 2 (board 2026-12-01T08:35:04Z to 08:35:12Z): #772 Status Spec, Iteration 3, Pipeline Full Submit, size M; #818 Status Spec, Iteration 3, Pipeline Full Submit, no size (updated_at 2026-12-01T08:19:13Z) | changed: the #772 and #818 board fields of 2026-11-29T05:39Z differ from Part 2 Correct: gap-10 'Search before the verdict', bullet 'Board fields read 2026-11-29T05:39Z': keep as dated and add #772 and #818 at 2026-12-01T08:35:12Z (Status Spec, Pipeline Full Submit). | evidence-moved.md:2073, :2076, :2100, :2101 |
| L1219 | cover items / #772 (S-53; story S-29, `E1-ryan.md:361-374` in S-27) | "...Iteration 3, Status Backlog, size M, assignee ironbelly; OPEN; updatedAt 2026-11-26T18:26:44Z; story 19 of epic E1, lane E1-L15, "Start when: now." (`772.md:14`) \| board 2026-11-29T05:39Z; b..." | Part 2: #772 open, Status Spec, Iteration 3, Pipeline Full Submit, size M; updated_at 2026-12-01T07:52:23Z; still two comments; the row records Status Backlog and updatedAt 2026-11-26T18:26:44Z | changed: #772's board fields and updatedAt differ from Part 2 Correct: gap-10 cover items, row '#772 (S-53; story S-29 ...)': board field and state at read (Status Spec, Pipeline Full Submit) and updatedAt 2026-12-01T07:52:23Z; comments still two and no answer to (a) to (d). | evidence-moved.md:2073, :2100 |
| L1219 | cover items / #772 (S-53; story S-29, `E1-ryan.md:361-374` in S-27) | "...Problem 3's two lines are `launch-prompt.md:29` and `:51`, unchanged (`remaining`, S-253); #772 still holds no answer to (a) to (d) (S-53, re-read 2026-12-01T02:07:20Z: OPEN, `updatedAt` 202..." | launch-prompt.md:29 and :51 unchanged at pin 2 | unchanged: the prompt lines named in the row are unchanged | none: outside every hunk (evidence-moved.md:1289) |
| L1222 | cover items / #918 (S-95) | "...edits the same contract file as #772 but asks for a source of level and stage, not a build step. State `none` as cover \|" | the row quotes #918 and #772's contract edit; no moved path or changed state | unchanged: neighbour row about #918 | evidence-moved.md:2073 |
| L1224 | cover items / PR #851 (S-50) | "...`built`: the gate is open and the guard grid exists at the baseline (`launch.py:48`, `launch-level-guard.sh:802-809`) and at the pin with the same text (`launch.py:49`, `launch-level-guard.s..." | launch-level-guard.sh baseline 802-809 -> :809-:816 and pin 1 806-813 -> :809-:816 (same text) | unchanged: guard grid lines map to the same text | none: outside every hunk (evidence-moved.md:688-689) |
| L1225 | cover items / launch-level guard (S-139, S-140, S-141) | "...launch-level guard (S-139, S-140, S-141) \| neighbour; evidence for G10.c2, not cover \| tracked at baseline; registered at `hooks.json:67` and `:120` \| design lines 1 to 135, 187 to 196, 614..." | hooks.json:67 and :120 unchanged; launch-level-guard.sh baseline 340-369 and 796-815: lines 340-369 unchanged, 796-815 -> :803-:822 (same text) | unchanged: registration lines and script ranges hold | none: outside every hunk (evidence-moved.md:656, :688-689) |
| L1225 | cover items / launch-level guard (S-139, S-140, S-141) | "...After the baseline PR #944 (S-243) changed it by four comment lines and a pattern line that now also names `issue-pipeline advance` (`launch-level-guard.sh:454` to `:459`), and a case-insens..." | launch-level-guard.sh:458-460 (three comment lines) and :462 (pattern with handoff-create and handoff-mark) at pin 2 (PR #968); `git grep -n -i stage` still prints only :456 | changed: the guard's change history stops at PR #944; PR #968 changed it again Correct: gap-10 cover items, row 'launch-level guard (S-139, S-140, S-141)': add PR #968's three comment lines and pattern edit after the PR #944 clause. | evidence-moved.md:688-689, :702-709 |
| L1227 | cover items / #924 (S-72) and Coder#554 (S-75) | "...a Full Submit claim at Spec or Plan runs on to `/sc:implement` and then commits, pushes and runs `/sc:pr-submit` (`refs/chains.md:34` and `:35`, `launch-prompt.md:37` to `:42`, S-253; PR #94..." | refs/chains.md:34-35 -> :36-37 and launch-prompt.md:37-42 unchanged | unchanged: the chain and prompt lines hold | none: outside every hunk (evidence-moved.md:934-935, :1289) |
| L1228 | cover items / #825 (S-147), #678 (S-148), Coder#544 (S-149), #818 (S-62),  | "...#818 Iteration 3, Backlog; #832 CLOSED \| bodies read 05:39Z (#832 title only) \| guard branch protection (#825, Coder#544), a bare `claude <prompt>` turn outside the limits (#678), permission..." | Part 2: #818 open, Status Spec, Iteration 3, Pipeline Full Submit, no size; updated_at 2026-12-01T08:19:13Z; two new comments by ironbelly (7305161621 accuracy check, verdict out_of_date, checked at 488b1dda8; 7305162098 claim) | changed: #818's board fields of 2026-11-29T05:39Z differ from Part 2 Correct: gap-10 cover items, row '#825 (S-147), #678 (S-148), Coder#544 (S-149), #818 (S-62), #832 (S-150)': board field of #818 (Status Spec, Pipeline Full Submit at 2026-12-01T08:35:12Z); role 'neighbour' unchanged. | evidence-moved.md:2076, :2101 |
| L1230 | cover items / Iteration 4 plan (S-22, `volatile`) | "...it holds no row for #772 or #891 as a story of its own. Support only; the state does not rest on it \|" | the row says the Iteration 4 plan has no row for #772 or #891; Part 2 does not touch it | unchanged: plan-text row | evidence-moved.md:2073 |
| L1232 | state | "...`planned-scheduled` for the decision (#772: Iteration 3, E1 story 19, "Start when: now", answers (b) to (d) not given; still none at the re-read of 2026-12-01T02:07:20Z, S-53) and, at the ba..." | launch-prompt.md:59-60 unchanged; WORKER-CONTRACT.md:324 -> :358 (same text); refs/chains.md:34-35 -> :36-37; Part 2: #772 has no new comment (still no answer to (b) to (d)) | unchanged: cited lines hold; no new answer on #772 | none: outside every hunk (evidence-moved.md:1289, :934-935); evidence-moved.md:2100 |
| L1235 | remaining | "...#772 (b) still has no answer (S-53), and #891 specified a trigger that #772 (b) may remove (K-3), so the answer to (b) now decides whether that code stays. Not in code: a build at Pipeline N..." | WORKER-CONTRACT.md:324 -> :358 (same text); Part 2: no new comment on #772 | unchanged: #772 (b) still has no answer; contract line maps to the same text | evidence-moved.md:2100, :568-574 |
| L1236 | remaining | "...At the pin the same holds for the chain of a Full claim (`refs/claim.md:81`): the prompt script still reads no `next-steps.md` and the guard still has no stage input (S-253)." | refs/claim.md pin 1 :81 -> :83 (sentence stands); `git grep -n -c next-steps` over the scripts folder at pin 2 prints nothing; #772 Step 4 is body text | unchanged: no code reads next-steps.md; the cited claim line stands | evidence-moved.md:967, :1018 |
| L1237 | remaining | "...At the pin the two lines are `launch-prompt.md:29` and `:51`, unchanged and narrowed by the paragraph at `:31` (S-253); PR #944 (S-243) edited the same prompt toward `/sc:implement` for the..." | launch-prompt.md:29, :31, :51, :53-:60 same text at pin 2 | unchanged: the prompt lines are unchanged | none: outside every hunk (evidence-moved.md:1289) |
| L1238 | remaining | "...`commands/issue.md:16` and `SKILL.md:17` say "`full` also implements without a commit or a push"; the design table gives level `full` "as `worktree` plus one local commit of the report on th..." | commands/issue.md:16 and SKILL.md:17 are in hunks h2 (PR #968/#967) and both still hold 'also implements without a commit or a push' (issue.md:16, SKILL.md:17); status-pipelines.md:19 unchanged; launch-prompt.md:34 unchanged; chains.md:34-36 -> :36-38 and :33, :37 -> :35, :39 (same text) | unchanged: both quoted sentences stand in the lines that changed | evidence-moved.md:466, :720, :506, :794; none for the others (outside every hunk) |
| L1239 | remaining | "...The gate premise in #772, #891, #733 and #442 is out of date and none of the four issue bodies is corrected; #891's accuracy comment is wrong at the commit it names. A reader who trusts them..." | Part 2: #772 body not shown changed (no new comment) | unchanged: the sentence is about the issue bodies' gate premise | evidence-moved.md:2100 |
| L1240 | remaining | "...Open for the owner and not in #772 or #891: the Pipeline trust boundary. R37 (S-03 line 63) lets a Pipeline raised after approval launch higher without a new approval, and PR #851's inline t..." | refs/chains.md:34-35 -> :36-37 (same text); R37 and PR #851 quotes are not moved paths | unchanged: the chain lines hold | none: outside every hunk (evidence-moved.md:934-935) |
| L1244 | story mapping | "...After the baseline #891 is CLOSED `completed` (S-43) and PR #944 (S-243) and PR #946 (S-245) put its Implement trigger in code in part; it is cited now for what made G10.c1 stale, and it is..." | Part 2: #772 has no new comment, so 'still decides whether that code stays' holds | unchanged: story-mapping sentence | evidence-moved.md:2100 |
| L1245 | story mapping | "...#772 (761.md:34): `partly`. Limiting sentences: "Each problem is a question for the owner, not a verdict." and "Do not treat this issue as permission to add chaining or a build step without..." | quotes of #772's body; no new comment | unchanged: role sentence for #772 | evidence-moved.md:2100 |
| L1246 | story mapping | "...#825, #678, Coder#544, #818 and #832 (`does not cover`)." | Part 2: #818 new comments are an accuracy check and a claim comment; the 'does not cover' role rests on its body | unchanged: role sentence for #818 ('does not cover') | evidence-moved.md:2101 |
| L1250 | conflicts | "**conflicts**: K-3 (stage flow, gaps 3, 9, 10; the conflict register holds it, not restated here): its second conflict is this gap's sub-claim G10.c3 (`launch-prompt.md:25` against `:45`, bo..." | launch-prompt.md:29, :31, :51 unchanged; baseline 25 and 45 -> :29 and :51; #772 (b) and (d) still unanswered (Part 2: no new comment) | unchanged: K-3 cites hold | none: outside every hunk (evidence-moved.md:1289); evidence-moved.md:2100 |
| L1251 | conflicts | "...(1) #772's Out of Scope sentence that the ship gate "depends on issue #442 ..., issue #678 ... and issue #722 ..." against the code and S-139 line 631: the gate was opened by a reviewed comm..." | docs/designs/sc-issue-launch-level-hook.md:631 unchanged at pin 2 | unchanged: S-139 line 631 is outside every hunk | none: outside every hunk (evidence-moved.md:272) |
| L1252 | conflicts | "...(2) `launch-prompt.md:25` "A human approves only by running the printed implement command in this session" against S-139 line 17 and PR #851's B2 text: "A prompt whose first line is `/sc:imp..." | launch-prompt.md baseline 25 -> :29; launch-level-guard.sh:351-:355 unchanged; S-139 line 17 outside every hunk; the PR #851 history sentence is baseline-dated | unchanged: baseline lines hold | none: outside every hunk (evidence-moved.md:272, :688-689, :1289) |
| L1255 | owner decision | "...Question: #891 is CLOSED `completed` 2026-11-30T19:28:33Z (S-43) and no longer stands as an owner; PR #944 (S-243) and PR #946 (S-245) put a build step through the watcher in code in part (s..." | the question cites PR #944 and the open #772 questions (b) to (d); Part 2: no answer on #772 | unchanged: owner-decision question text | evidence-moved.md:2100 |
| L1256 | owner decision | "...Options, from #772's own list:" | 'Options, from #772's own list'; #772 body unchanged | unchanged: list heading | evidence-moved.md:2100 |
| L1257 | owner decision | "...(b) yes: a build step through the watcher exists, as #891's Implement Status trigger or as a Full claim that runs on to `/sc:implement`; `launch-prompt.md:45` must allow implement on that ro..." | refs/chains.md:34 to :36 -> :36 to :38; launch-prompt.md:45 -> :51 and :51 unchanged | unchanged: chain and prompt lines hold | none: outside every hunk (evidence-moved.md:934-935, :1289) |
| L1258 | owner decision | "...(b) no: no build step through the watcher; the brief keeps its four rows; the person-typed route of `launch-prompt.md:25` (pin line 29) is removed for the Plan stage (#772 acceptance 4). At..." | launch-prompt.md:29 unchanged at pin 2 | unchanged: pin line 29 holds | none: outside every hunk (evidence-moved.md:1289) |
| L1259 | owner decision | "...(c) yes: a test fails when a stage claim's `next-steps.md` holds more than its stage command (#772 Step 4 and acceptance 5), at the pin more than its stage's chain for the level (`refs/claim..." | refs/claim.md pin 1 :81 -> :83 (in hunk h2; 'Only the implement stage ...' stands at :83) | unchanged: the claim.md line moves with its sentence | evidence-moved.md:967, :1018 |
| L1260 | owner decision | "...(d) fix lines 25 and 45 in text, "without adding permission to implement during a Plan stage" (#772 Step 3), and say which description of Full is meant (gap 18 carries the Full wording, K-6)..." | launch-prompt.md:25 and :45 baseline -> :29 and :51; #772 (d) still unanswered | unchanged: option (d) wording | none: outside every hunk (evidence-moved.md:1289) |
| L1261 | owner decision | "...at the pin a raised Pipeline at a Spec or Plan stage reaches `/sc:implement` (`refs/chains.md:34` and `:35`). Dropped, because they no longer hold at the pin: "answer (b) no until (c) is bui..." | refs/chains.md:34 and :35 -> :36 and :37, same text | unchanged: the chain lines hold | none: outside every hunk (evidence-moved.md:934-935) |
| L1262 | owner decision | "...Also for Clay: who may edit the Project Pipeline field (the open point of PR #851's thread), or whether R37 is reversed; who refreshes the out-of-date gate sentences of #772, #891, #733 and..." | Part 2: #772 body not shown changed | unchanged: 'who refreshes the gate sentences of #772 ...' | evidence-moved.md:2100 |
| L1265 | owner decision | "...at the pin, `launch-prompt.md` lines 27 to 60, `refs/claim.md` line 81, `refs/chains.md` lines 29 to 39, `next-steps.md` line 12 or `orca_worktree.py` lines 757 to 797 change; `launch-level-..." | pin 1 line 81 is in hunk `-81 +83` (PR #990 rewrote that item, sentence kept at :83); the other pin 1 triggers did not fire in text: launch-prompt.md 27-60 unchanged, refs/chains.md 29-39 -> 31-41 same text, orca_worktree.py 757-797 -> 846-886 same text, guard 351-355 same and 806-813 -> 809-816 same | changed: the trigger 'refs/claim.md line 81 changes' fired at pin 2 Correct: gap-10 re-check when: record that 'refs/claim.md line 81 changes' fired at pin 2 (now :83, text kept, PR #990) and that the others did not. | evidence-moved.md:967, :1018, :1289, :934-935 |
| L1265 | owner decision | "...`hooks.json` and `next-steps.md` line 12 are unchanged (`git diff -U0 44e877319`, S-253)." | hooks.json at pin 2 has a new Stop block at :190-:200 (PR #981); lines 67 and 120 (the guard registrations) are unchanged | changed: 'hooks.json ... unchanged' is wrong at pin 2 Correct: gap-10 re-check when, closing sentence: hooks.json is not unchanged at pin 2 (Stop block :190-:200, PR #981); lines 67 and 120 are. | evidence-moved.md:656, :668-678 |

#### gap-11

| draft line | claim or field | the draft's assertion (quoted, at most 200 characters) | fact at pin 2 (path:line at pin 2, or the GitHub read with its time) | verdict | evidence-file line |
|---|---|---|---|---|---|
| L1282 | claims / G11.c1 (sub-claim) | "- G11.c1: after a pull request opens at Full Submit, nothing drives it to merge. Live in its second half only: nothing watches the pull request until it is merged or closed; "drives it to me..." | second half still live in code (no merged-PR signal in the sweep or the contract duties); design PRs #978 and #987 name the trigger | changed: its table row (L1290) rests on 'the trigger is not chosen', which predates PRs #978 and #987 Correct: gap-11 claims and coverage row G11.c1: re-read #771's comments (7301775446, 7301775856, 7304005301) and the bodies of PRs #978 and #987 before the verdict, state and 'open question' wording of this entry are kept. | evidence-moved.md:2114, :2033, :2044 |
| L1283 | claims / G11.c2 (sub-claim) | "- G11.c2: `/sc:closeout` and `/sc:worktrees` are not wired in. Live. Both `built, not wired`; evidence and Grep record above." | no post-merge duty or trigger found at pin 2; the contract names closeout at :24, :93, :96, :349 | changed: its Grep record counts one contract line; pin 2 has four, one of them a Closeout duty Correct: gap-11 claims and premise bullet G11.c2: see the L1276 rows. | evidence-moved.md:569, :645 |
| L1284 | claims / G11.c3 (sub-claim) | "- G11.c3: a "not done" result of closeout has nobody to hand back to. Live; `premise stale in part` (closeout names "the orchestrator" and a `/sc:issue --plan` route that is not built; no co..." | no `--plan` flag at pin 2 (cli.py:57, :671, :677, :680 are --plan-hash/-dir/-file); the recipient question may be answered by PR #987 | changed: its row (L1292) says question 2 is open Correct: gap-11 claims and coverage row G11.c3: re-read #771's comments (7301775446, 7301775856, 7304005301) and the bodies of PRs #978 and #987 before the verdict, state and 'open question' wording of this entry are kept. | evidence-moved.md:2044, :2114 |
| L1274 | premise | "...the rewritten "Issue pipeline duties" (`WORKER-CONTRACT.md:309` to `:325`) name no merge: a case-insensitive `git grep -n -i -E 'merge'` over the whole contract at the pin prints no line fro..." | pin 1 lines 309-325 are WORKER-CONTRACT.md:325-359 at pin 2; `git grep -n -i merge` at pin 2 prints no line from :325 to :359 (merge hits are at :42, :119, :124, :126, :269-:271, :279, :280, :299, :317, :319, :323) | unchanged: no merge line in the duties at pin 2 | evidence-moved.md:568-574; none: no merge word in the added lines :334-:350 (evidence-moved.md:641-646) |
| L1274 | premise | "...prints one line, `WORKER-CONTRACT.md:23`, and outside the closeout skill folder `closeout` is still in the same four files of `src/superclaude`. `git diff --stat 44e877319 02076ed80ce47ac078..." | `git grep -n -i -E 'closeout\|sc:worktrees'` over the contract at pin 2 prints :24 (Never-as-worker list), :93 (Run rule, PR #977), :96 (Run rule, PR #988) and :349 (Closeout bullet of the duties, PR #968); outside the closeout skill folder `closeout` is still in the same four files (commands/closeout.md, commands/worktrees.md, core/HOW-WE-WORK.md, core/WORKER-CONTRACT.md) | changed: the closeout grep prints four lines at pin 2, not one Correct: gap-11 premise, pin paragraph: 'prints one line, WORKER-CONTRACT.md:23' is a pin 1 read; add that at pin 2 it prints :24, :93, :96 and :349, and that the four-file statement holds. | evidence-moved.md:569, :574, :609-616, :645 |
| L1274 | premise | "...The hand-back: `git grep -n -i -E 'handback\|hand-back'` over the contract prints lines 286 and 290, the `/sc:implement` freeze (baseline 269 and 273); `commands/issue.md` changed only to add..." | pin 1 :286 and :290 -> :302 and :306 at pin 2 ('Lifting the freeze' and the E-ARCHIVE-BLOCKED sentence); `git grep -n -i -E 'handback\|hand-back'` prints :302 and :306 only | unchanged: hand-back lines map to the same text | none: outside every hunk (evidence-moved.md:568-574) |
| L1274 | premise | "...`commands/issue.md` changed only to add `implement` to its `--stage` values, and `git grep` for `--plan` over `commands/issue.md`, `skills/sc-issue-protocol`, `cli/issue_pipeline` and `cli/i..." | commands/issue.md has 12 hunks between the pins (lines 4, 16-17, 19, 43, 45, 84-85, 87, 95, 97, 99, 102, 122; PRs #967 and #968); `git grep -n -e '--plan'` over commands/issue.md, skills/sc-issue-protocol, cli/issue_pipeline and cli/issue_watch at pin 2 still finds only `--plan-hash`, `--plan-dir`, `--plan-file` (issue_pipeline/cli.py:57, :671, :677, :680) | changed: commands/issue.md changed in 12 places, not only to add implement Correct: gap-11 premise, pin paragraph: 'commands/issue.md changed only to add implement' is a pin 1 read; add that at pin 2 it changed in 12 places (PRs #967, #968) and the --plan grep still finds no flag (cli.py lines :57, :671, :677, :680). | evidence-moved.md:465-476 |
| L1274 | premise | "...#771 (S-60), #799 (S-117), PR #683 (S-158) and PR #711 (S-159) have the state and revision their rows record (re-compared in this run)." | Part 2: #771 open, updated_at 2026-12-01T07:23:49Z (S-60 records 2026-11-26T18:27:00Z), 5 comments (3 new by ironbelly: accuracy check out_of_date 7301775446, claim 7301775856, closeout for PR #978 verdict not_done 7304005301), board Status Spec, Iteration 3, Pipeline Full Submit, size M | changed: #771's state is not the one its row records Correct: gap-11 premise, last sentence of the pin paragraph: '#771 (S-60) ... have the state and revision their rows record' is false for #771 at pin 2 (three new comments, updated_at 2026-12-01T07:23:49Z, Status Spec); #799, PR #683 and PR #711 are not re-compared here. | evidence-moved.md:2064, :2098, :2114 |
| L1275 | premise / G11.c1 | "...S-04 line 246 (read now): the Full Submit go "never covers a merge, a force push, a push to the default or a protected branch, a branch deletion or any other push" and "The go ends when that..." | baseline 246 -> :279 (hunk `-246 +279`, PR #968 extended the sentence); at pin 2 :279 holds "never covers a merge, a force push" and "The go ends when that run ends"  | unchanged: baseline 246 is in a hunk but both quoted fragments stand | evidence-moved.md:571, :625 |
| L1275 | premise / G11.c1 | "...S-14 line 18 (read now): "Never merge anything, and never push to `master` or `main`." and line 36: "Run `/sc:pr-submit --monitor 3 --head <branch> --title "..." --body "..."` through the Sk..." | launch-prompt.md baseline 18 -> :20 ('Never merge anything, and never push to `master` or `main`.') and 36 -> :42 ('Never merge.'), outside the hunk at 14 -> 16 | unchanged: launch-prompt lines map to the same text | none: outside every hunk (evidence-moved.md:1289) |
| L1275 | premise / G11.c1 | "...S-04 line 297 says "Ready, Backlog, In progress, In review and Done start nothing."; line 302 (Completion) makes `issue-pipeline complete` post one result comment and move the Status to In r..." | baseline 297 is in a hunk; WORKER-CONTRACT.md:330 at pin 2 still reads "Ready, Backlog, In progress, In review and Done start nothing."; Completion is :353 and still says "It posts one result comment per run; only `succeeded` moves the Status, to In review" ; no merge word follows it in :354-:359 | unchanged: the quoted contract lines stand | evidence-moved.md:573, :635 |
| L1276 | premise / G11.c2 | "...`src/superclaude/core/WORKER-CONTRACT.md` 1 line, line 23 (S-04): "**Never-as-worker list**: `/sc:agent`, `/sc:closeout`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:sweep`, `/sc:swar..." | WORKER-CONTRACT.md at pin 2: :24 Never-as-worker list; :93 "that `/sc:closeout` and the observer handle more than one Run"; :96 "`/sc:closeout` matches a Task by that exact title"; :349 "The Dispatch id the coordinator records ... is the id it passes to `/sc:closeout --dispatch`"; folders issue_watch, issue_pipeline, skills/sc-issue-protocol and docs/designs/issue-watcher*.md still print 0 matches for `closeout\|sc:worktrees`; whether the contract says who runs closeout after a merge: no (UNVERIFIED reading of :349) | changed: the contract carries four closeout lines at pin 2 Correct: gap-11 premise, bullet G11.c2 (Grep record): the contract grep has four lines at pin 2 (:24, :93, :96, :349) and the other folders still 0; keep 'built, not wired' only if the later task reads :349 as no post-merge trigger. | evidence-moved.md:569, :574, :609-616, :645 |
| L1276 | premise / G11.c2 | "...The "Issue pipeline duties" (S-04 lines 292 to 303) end at `complete` (line 302) and "**Never:**" (line 303); neither names closeout, worktrees or a merge. What exists is a manual route: S-1..." | pin 2 duties :325-:359: after Completion (:353) come Run note (:354), Wake order (:355), Stage progress (:356), two continuation bullets (:357-:358) and Never (:359); the Handoff duty (:334-:350) holds the Closeout bullet (:349); none names a merge | changed: the duties no longer end at complete and Never, and one names closeout Correct: gap-11 premise, bullet G11.c2: the sentence 'neither names closeout, worktrees or a merge' is false for closeout at pin 2 (WORKER-CONTRACT.md:349); merge and worktrees are still absent. | evidence-moved.md:572-574, :641-646 |
| L1276 | premise / G11.c2 | "...A different cleanup path is wired: S-04 line 237, the coordinator merges an admitted child worktree's branch into the feature branch, "then removes the child with `orca worktree rm` and dele..." | baseline 237 -> WORKER-CONTRACT.md:270 at pin 2 ('After a child's result is admitted, the coordinator merges the child branch ... then removes the child with `orca worktree rm`'), outside every hunk | unchanged: baseline 237 maps to the same text | none: outside every hunk (contract hunk list evidence-moved.md:568-574) |
| L1276 | premise / G11.c2 | "...its sentence "In the coordinator's rules, closeout appears only in the never-as-worker list (`src/superclaude/core/WORKER-CONTRACT.md:23`)" holds at the baseline (the Grep above)." | pin 2: closeout also at WORKER-CONTRACT.md:93, :96 and :349 besides :24 | changed: 'closeout appears only in the never-as-worker list' no longer holds at pin 2 Correct: gap-11 premise, bullet G11.c2 (the sentence about #771's text 'holds at the baseline'): keep it as baseline-dated and add that it does not hold at pin 2. | evidence-moved.md:609-616, :645 |
| L1277 | premise / G11.c3 | "...(i) no coordinator rule reads the hand-back: a Grep of S-04 for `handback` and `hand-back` finds lines 269 and 273 only, which are the `/sc:implement` freeze hand-back, not closeout; #771 sa..." | baseline 269 and 273 -> WORKER-CONTRACT.md:302 and :306 (same text); at pin 2 no `--plan` flag exists (only `--plan-hash`, `--plan-dir`, `--plan-file`, cli.py:57, :671, :677, :680); the quoted argument-hint of commands/issue.md line 9 now reads `[--stage research\|spec\|plan\|implement\|debug]` (a pin 1 change, line 9 is not in a pin 1 to pin 2 hunk) | unchanged: hand-back lines and flag absence hold | none: outside every hunk (evidence-moved.md:568-574); evidence-moved.md:465-476 |
| L1279 | premise | "...`WORKER-CONTRACT.md:23` is the only mention in the coordinator's rules; #771 is Iteration 3 with the Decided text quoted; risk 5 (R38 (D) against #771's reading, "a story decision, not a cha..." | pin 2: :24 (moved from :23), :93, :96 and :349 | changed: WORKER-CONTRACT.md:23 is not the only closeout mention at pin 2 Correct: gap-11 premise, the 'Enrichment leads re-read' bullet: the 'only mention' is a baseline reading; add that the contract has four closeout lines at pin 2. | evidence-moved.md:568-574, :609-616, :645 |
| L1286 | coverage | "...#771 asks its three questions and has no answer in its two comments. O-2 default: no built cover is needed for `fully`; none is `built` as cover anyway (#683 and #711 are `built, not wired`)..." | Part 2: #771 has 5 comments (3 new: 7301775446 accuracy check out_of_date, 7301775856 claim, 7304005301 closeout for PR #978, verdict not_done); PR #978 (design: coordinator route for closeout, unfinished work and cleanup, merged 2026-12-01T06:44:47Z) and PR #987 ('apply the owner's answers on closeout, unfinished work and cleanup (issue 771)', merged 2026-12-01T08:15:47Z); where the owner's answers are written is not in the Part 2 reads (UNVERIFIED) | changed: #771 now has five comments and design pull requests Correct: gap-11 coverage paragraph: 'no answer in its two comments' no longer matches; re-read #771's comments (7301775446, 7301775856, 7304005301) and the bodies of PRs #978 and #987 before the verdict, state and 'open question' wording of this entry are kept. | evidence-moved.md:2033, :2044, :2098, :2114 |
| L1290 | coverage table / G11.c1 | "...G11.c1 \| yes (second half) \| #771 (S-60) question 3 and acceptance 2 \| `planned-scheduled` \| `partly` \| acceptance 2 would close the trigger if done as written: "The agreed trigger distingui..." | closeout comment 7304005301 lists 'the trigger tells a merged pull request from one closed without merging (delivered in part by PR #978)' and 'the agreed post merge route is written in Issue pipeline duties (no pull request yet)'; state `planned-scheduled` still fits (contract rule and tests not built) | changed: G11.c1's 'trigger is not chosen' and #771's open-question wording predate PRs #978 and #987 Correct: gap-11 coverage table, row G11.c1 ('why'): re-read #771's comments (7301775446, 7301775856, 7304005301) and the bodies of PRs #978 and #987 before the verdict, state and 'open question' wording of this entry are kept. | evidence-moved.md:2114, :2033, :2044 |
| L1291 | coverage table / G11.c2 | "...G11.c2 \| yes \| #771 acceptance 1 and 4 (S-60); the routing guide describes the manual route (S-168) \| #771 `planned-scheduled`; #683 and #711 `built, not wired` (count as none) \| `partly` \|..." | same Part 2 reads as the G11.c1 row; the #954 neighbour sentence (S-250, unchanged in Part 2) holds | changed: G11.c2's 'the route is open (question 1)' predates PRs #978 and #987 Correct: gap-11 coverage table, row G11.c2 ('why'): re-read #771's comments (7301775446, 7301775856, 7304005301) and the bodies of PRs #978 and #987 before the verdict, state and 'open question' wording of this entry are kept. | evidence-moved.md:2114, :2033, :2044, :2081 |
| L1292 | coverage table / G11.c3 | "...G11.c3 \| yes (the route is unbuilt) \| #771 question 2 and acceptance 3 (S-60); #799 (C18, S-117) starts the work after a hand-back \| #771 `planned-scheduled`; #799 `planned-unscheduled` \| `p..." | closeout comment 7304005301: 'a not done result has a named recipient and a next step (delivered in part by PR #978)'; #799 (S-117) is not a changed source | changed: G11.c3's 'question 2 is open' predates PRs #978 and #987 Correct: gap-11 coverage table, row G11.c3 ('why'): re-read #771's comments (7301775446, 7301775856, 7304005301) and the bodies of PRs #978 and #987 before the verdict, state and 'open question' wording of this entry are kept. | evidence-moved.md:2114, :2033, :2044 |
| L1294 | coverage / decided cover | "decided cover: #771 (761.md:43, "IronClaude#771 (outside this planning set; read its current status): Gap 11: Iteration 3 #771"), evidence verdict `partly`, differs: "These are questions and..." | Part 2: #771 is still open and on Iteration 3 (board Status Spec), story file S-28 unchanged; the verdict word `partly` is not re-graded in this pass | unchanged: the quotes are #771's body and the story text; its state sentence still holds | evidence-moved.md:2064, :2098 |
| L1297 | coverage / search record | "...matched 22 titles: #925, #890, #881, #857, #807, #800, #799, #797, #792, #790, #788, #771, #757, #719, #706, #674, #590, #549, #540, #534, #339 and #322. By title, #771, #674, #857 and #881..." | titles only; #771 is a title match | unchanged: dated title filter | evidence-moved.md:2064 |
| L1300 | coverage / search record | "...I-08, re-checked with Glob: a story file exists for #771 (S-28) and #702 (S-163); none for #716, #796, #797, #798, #799, #800, #674, #857, #339, #881, #687 and #668." | story-file listing at the baseline; no state sentence | unchanged: dated Glob record | evidence-moved.md:2064 |
| L1301 | coverage / search record | "...so the 25 are all read by title: #771, #674, #687, #716, #564, #339, #702, #611, #761, #895, #921, #289, #780, #326, #566, #568, #676, #597, #703, #758, #599, #769, #290, #571 and #354; apar..." | titles only; #771 is a hit | unchanged: dated keyword-search record | evidence-moved.md:2064 |
| L1302 | coverage / search record | "...#771 Iteration 3 (start 2026-11-23), Backlog, size M, assignee ironbelly, milestone rel-7.0.0, label issue-watch:trigger; #716 Backlog, no Iteration, size XL, no assignee; #797, #799 and #80..." | Part 2: #771 Status Spec, Iteration 3, Pipeline Full Submit, size M; updated_at 2026-12-01T07:23:49Z (S-60 records Backlog) | changed: #771's board fields of 2026-11-29T05:52Z differ from Part 2 Correct: gap-11 'Search before the verdict', bullet 'Board fields read 2026-11-29T05:52Z': keep as dated and add #771 Status Spec, Pipeline Full Submit at 2026-12-01T08:35:12Z. | evidence-moved.md:2064, :2098 |
| L1303 | coverage / search record | "...#771 has no row of its own there (it is an Iteration 3 story). Support only: no state below rests on it." | the sentence says the Iteration 4 plan has no row of its own for #771; Part 2 does not touch the plan | unchanged: plan-text sentence | evidence-moved.md:2064 |
| L1309 | cover items / #771 (S-60; story S-28, `E1-ryan.md:212-225` in S-27) | "...#771 (S-60; story S-28, `E1-ryan.md:212-225` in S-27) \| owner of all three sub-claims (post-merge duty, trigger, hand-back recipient) \| Iteration 3, Status Backlog, size M, assignee ironbell..." | Part 2: #771 Status Spec, Iteration 3, Pipeline Full Submit, size M; updated_at 2026-12-01T07:23:49Z; 5 comments; PRs #978 and #987 name issue 771 (design documents; the closeout comment says 'Only the design document is merged. The rule in the worker contract and its tests are not built') | changed: #771's board fields, updatedAt, comments and 'no pull request' differ from Part 2 Correct: gap-11 cover items, row '#771 (S-60 ...)': board field (Status Spec, Pipeline Full Submit), updatedAt 2026-12-01T07:23:49Z, comments 5, 'no pull request' replaced by PRs #978 and #987 (design only); re-read #771's comments (7301775446, 7301775856, 7304005301) and the bodies of PRs #978 and #987 before the verdict, state and 'open question' wording of this entry are kept. | evidence-moved.md:2064, :2098, :2114, :2033, :2044 |
| L1309 | cover items / #771 (S-60; story S-28, `E1-ryan.md:212-225` in S-27) | "...It edits `WORKER-CONTRACT.md`, which seven other Iteration 3 stories also edit (`E1-ryan.md:219`: #790, #755, #725, #772, #774, #446, #699), so its start waits on that list \|" | the list (#790, #755, #725, #772, #774, #446, #699) is E1-ryan.md:219; at pin 2 #755's contract change is merged (WORKER-CONTRACT.md:86-95 and :97-99 by PR #977, :96 by PR #988, :348 by PR #968) and #774's is not (no pull request for it); #774's four answers (comment 7301654958, 2026-12-01T05:19:42Z: YES to 'the design stays under R38'; 'Allow a restart of an exited worker on Orca's positive stall proof'; 'Yes' to part A as one docs-only change set after part B is confirmed; 'Kept, with a one-line note that later changes replaced rows R9, R17, R19 and R25') leave #774 in the list | unchanged: the story's list of stories that edit the contract is a quote | evidence-moved.md:569, :2084, :2104, :2145-2153 |
| L1313 | cover items / #674 (S-156) | "...#771 excludes it: "The 70 open review findings on the closeout design, tracked in issue #674." State `none` as cover \|" | the sentence quotes #771's exclusion of #674; no state sentence | unchanged: neighbour row quoting #771's text | evidence-moved.md:2064 |
| L1317 | cover items / #954 (S-250), filed after the baseline | "...In the contract the one `orca worktree rm` step is the coordinator's removal of an admitted child (`WORKER-CONTRACT.md:254`, baseline line 237; `git grep -n -F 'orca worktree rm'` over the c..." | WORKER-CONTRACT.md:254 (pin 1) -> :270 at pin 2 (baseline 237 -> :270); `git grep -n -F 'orca worktree rm'` over the contract at pin 2 prints :270 only | unchanged: the contract line maps to the same text | none: outside every hunk (contract hunk list evidence-moved.md:568-574) |
| L1319 | cover items / `E1-ryan.md:223` (S-27) | "...`E1-ryan.md:223` (S-27) \| decided text of the story of #771 \| tracked at baseline \| read 05:55Z \| quoted above; `decided`; fixes the owner issue, not the verdict, and does not amend R38 \|" | E1-ryan.md:223 is not a moved path; the sentence concerns the story's decided text for #771 | unchanged: story text | evidence-moved.md:2064 |
| L1320 | cover items / `HOW-WE-WORK.md:297` and `:365` (S-168), `WORKER-CONTRACT.md | "...`WORKER-CONTRACT.md:23` (S-04), `closeout.md:23` (S-165), `worktrees.md:17` and `:21` (S-166) \| ruling (rule text of the manual route) \| tracked at baseline \| read 05:54Z to 05:55Z \| a perso..." | WORKER-CONTRACT.md:24 at pin 2 is the Never-as-worker list (baseline :23, a new definition line was inserted at :23); `/sc:closeout` and `/sc:worktrees` still listed | unchanged: baseline line 23 maps to the same text | evidence-moved.md:568, :604 |
| L1321 | cover items / Iteration 4 plan (S-22, `volatile`) | "...no row for #771. Support only; no state rests on it \|" | no row for #771 in the Iteration 4 plan; Part 2 does not touch it | unchanged: plan-text sentence | evidence-moved.md:2064 |
| L1323 | state | "**state**: `planned-scheduled` for the post-merge duty, the trigger and the hand-back recipient (#771: Iteration 3, E1 story 9, "Start when: now", Backlog, no answer to its three questions),..." | Part 2: #771 Status Spec (board 2026-12-01T08:35:12Z); PR #987 applies 'the owner's answers' to the design; the answers' location is UNVERIFIED | changed: the state sentence says #771 is Backlog with no answer to its three questions Correct: gap-11 state: replace 'Backlog, no answer to its three questions' by the pin 2 reading (Status Spec; owner's answers applied by PR #987, text not read); re-read #771's comments (7301775446, 7301775856, 7304005301) and the bodies of PRs #978 and #987 before the verdict, state and 'open question' wording of this entry are kept. | evidence-moved.md:2064, :2044, :2098 |
| L1326 | remaining | "...Whether the duty goes on the coordinator's next wake or is a line in the result comment is question 1 of #771." | PR #987 title: 'docs(design): apply the owner's answers on closeout, unfinished work and cleanup (issue 771)'; its body says it follows PR #978 'merged before the owner's answers were applied' | changed: question 1 of #771 may be answered by PR #987 Correct: gap-11 remaining, first bullet: say whether question 1 is answered after reading PR #987 and #771's new comments; until then mark the sentence UNVERIFIED at pin 2. | evidence-moved.md:2044, :2114 |
| L1327 | remaining | "...Whether another source reports it is #771's own UNVERIFIED point and was not settled here." | no code adds a merged-PR signal at pin 2 for this entry (PR #978 is design only per the closeout comment); the point is not settled in this pass either | unchanged: the sweep statement and the UNVERIFIED point stand | evidence-moved.md:2114 |
| L1328 | remaining | "...Question 2 of #771 and acceptance 3 own it; #799 starts the next worker only after that decision." | closeout comment 7304005301 lists 'a not done result has a named recipient and a next step (delivered in part by PR #978)'; PR #987 applies the owner's answers | changed: question 2 of #771 may be answered by PR #987 Correct: gap-11 remaining, third bullet: say whether question 2 is answered after reading PR #987 and the new comments; keep 'flag is not built' (no --plan flag at pin 2). | evidence-moved.md:2044, :2114 |
| L1329 | remaining | "...Who may close a finished issue (K-5): R38 (D) says "closes" without an object. This is the point where #771's route stops or goes on, and it is not decided by any source of rank one or two." | PR #987 applies the owner's answers on closeout, unfinished work and cleanup; whether they rule on 'closes' in R38 (D) is not in the Part 2 reads (UNVERIFIED) | changed: the K-5 reading may be settled by the owner's answers applied in PR #987 Correct: gap-11 remaining, fourth bullet (K-5): read PR #987's design text before keeping 'not decided by any source of rank one or two'. | evidence-moved.md:2044 |
| L1332 | remaining | "...No owner decision in #771's or #716's comments answers question 1, 2 or 3. #716's own text parks them behind a "reconcile with the R38 owner baseline" step." | Part 2: #771 has 3 new comments (accuracy check, claim, closeout verdict not_done); none is an owner answer by its quoted start, but PR #987 says the owner's answers were applied elsewhere (UNVERIFIED where) | changed: 'No owner decision in #771's or #716's comments' does not match #771's five comments Correct: gap-11 remaining: re-read #771's comments and PR #987 and say where the owner's answers are written; re-read #771's comments (7301775446, 7301775856, 7304005301) and the bodies of PRs #978 and #987 before the verdict, state and 'open question' wording of this entry are kept. | evidence-moved.md:2098, :2044 |
| L1336 | story mapping | "...#771 (761.md:43): `partly`. Limiting sentences: "These are questions and options, not decisions about how Ryan's work should change." and, under Open questions, "Who receives a `not_done` re..." | limiting sentences are body text; Part 2 does not show a body change | unchanged: story-mapping sentence quotes #771's body | evidence-moved.md:2064 |
| L1337 | story mapping | "...#954 (S-250, filed after the baseline; `does not cover`: a check before `orca worktree rm`, and it points at #771 for the post-merge route)." | #954 (S-250) is unchanged in Part 2 | unchanged: neighbour sentence about #954 and #771 | evidence-moved.md:2081 |
| L1341 | conflicts | "...#771's acceptance 2 works under the narrow reading only. Answer owner: R38, an owner ruling, until Clay rules (O-6); slot S11 carries it. Two points that K-5 does not hold, named here and no..." | the 'narrow reading only' remark is about #771's acceptance text; no Part 2 change shown | unchanged: the K-5 sentence cites #771's acceptance 2 | evidence-moved.md:2064 |
| L1342 | conflicts | "...with #771's own text "The current worktrees command is person-only and requires the person to type `--apply` for removal", against `E1-ryan.md:223` "(the coordinator runs closeout and cleanu..." | quotes of #771's own text (person-only worktrees command); not shown changed | unchanged: quotes of #771's body | evidence-moved.md:2064 |
| L1343 | conflicts | "...#771 says "The 2026-11-24 review there asks to reconcile C16 and C17 with the later R38 owner baseline before building." So #797 and #799 count at most as neighbour and dependant, never as o..." | quote of #771's body; not shown changed | unchanged: quote of #771's text about #716 | evidence-moved.md:2064 |
| L1346 | owner decision | "...Reading 1 (narrow, the Iteration 3 text and #771): "closes" means a pull request; "R38 covers merging only, closeout may close a finished issue" (`E1-ryan.md:223`), so the coordinator may ru..." | the question asks Clay for R38 (D) and Ryan for #771's questions; it asserts no state | unchanged: slot question text | evidence-moved.md:2064 |
| L1347 | owner decision | "...Options, from #771's own list:" | 'Options, from #771's own list'; body text | unchanged: list heading | evidence-moved.md:2064 |
| L1352 | owner decision | "...Merge into #716, offered by #771: "this issue can be merged into #716, or #716 can point here for the post-merge part."" | quote of #771's body | unchanged: quote of #771's offer | evidence-moved.md:2064 |
| L1353 | owner decision | "...and the story text of #771 ("the coordinator runs closeout and cleanup") must be changed to "tells the person"; if Clay confirms reading 1 instead, `E1-ryan.md:223` stands and the R38 row of..." | no state sentence | unchanged: the recommendation cites the story text of #771 | evidence-moved.md:2064 |
| L1354 | owner decision | "...whether #771 stays ahead of the other six stories that edit `WORKER-CONTRACT.md`; whether #716 C16 and C18 are kept after the R38 reconcile step." | list of stories is a story quote; #755's contract part is merged at pin 2 (Run rule :86-95 and :97-99 by PR #977, :96 by PR #988, :348 by PR #968), see the L1309 row; #774's answers of 2026-12-01 (comment 7301654958) do not edit the contract, so it still edits WORKER-CONTRACT.md later (restart rule, :174-:179 and :359) | unchanged: question about the other stories that edit the contract | evidence-moved.md:569, :2084, :2145-2153 |
| L1357 | owner decision | "...#771 gets an answer to question 1, 2 or 3, a pull request or a story change; Clay or Ryan rules on R38 (D) or the `requirements.md` row 64 text changes; `WORKER-CONTRACT.md` "Issue pipeline..." | pull requests #978 and #987 name issue 771; WORKER-CONTRACT.md duties are :325-:359 (rewritten again by PR #968) and line 23 is :24 with a new :23 | changed: the triggers 'an answer, a pull request or a story change' and 'duties or line 23 changes' fired at pin 2 Correct: gap-11 re-check when: record that the #771 triggers (pull requests #978, #987; owner's answers applied) and the contract-duties trigger fired at pin 2. | evidence-moved.md:568, :574, :2033, :2044 |
| L1357 | owner decision | "...Fired after the baseline: the "Issue pipeline duties" were rewritten by PR #944 (S-243; pin lines 309 to 325), `commands/issue.md` changed and the sweep changed (#937, #945, #948); none of t..." | at pin 2 PR #968 rewrote the duties again (Handoff duty :334-:350, Closeout bullet :349) and PR #977 added the Run rule at :86-:95 and :97-:99, PR #988 added its line :96, and PR #968 added its bullet at :348; none adds a merged-pull-request signal or a --plan flag (checked by grep at pin 2), but :349 names `/sc:closeout --dispatch` | changed: the closing sentence lists only PR #944 as having rewritten the duties Correct: gap-11 re-check when, closing sentence: add the pin 2 rewrites (PR #968, #977, #988) and that the Closeout bullet (:349) names /sc:closeout without a post-merge trigger. | evidence-moved.md:569, :574, :641-646 |
| L1357 | owner decision | "...`launch-prompt.md` gains a closeout or merge line; #716 C16, C18 or C19 (#797, #799, #800) gets a story, an Iteration or a pull request, or #716's reconcile step with R38 is done; #857 or #6..." | launch-prompt.md changed only at line 16 (no closeout or merge word); commands/issue.md has no `--plan` flag at pin 2 | unchanged: launch-prompt and issue.md triggers did not fire | evidence-moved.md:1289, :465-476 |

#### gap-12

| draft line | claim or field | the draft's assertion (quoted, at most 200 characters) | fact at pin 2 (path:line at pin 2, or the GitHub read with its time) | verdict | evidence-file line |
|---|---|---|---|---|---|
| L1374 | claims / G12.c1 (sub-claim) | "- G12.c1: the coordinator may not restart a dead worker on its own (WC-6), a person must decide each time. Live in part, `premise stale in part`: true by line 303 for a watcher-claimed issue..." | claim 'person must decide each time' is true by :359 and contradicted by :174-:179 at pin 2 (text unchanged); #774's answer picks the restart-on-proof side | changed: its evidence says the answer is missing; #774 has Ryan's answer in part Correct: gap-12 claims G12.c1 and its coverage row: read the answer of comment 7301654958 into this entry (restart of an exited worker on Orca's positive stall proof allowed; budget and the wording of line 303 not stated). | evidence-moved.md:2072, :2145-2153, :2155, :2159, :2161 |
| L1375 | claims / G12.c2 (sub-claim) | "- G12.c2: the contract contradicts itself: restart on Orca's `exited` proof within 1 per rolling 60 minutes and 2 per lineage (lines 155, 158, 160) against "relaunch a dead worker by itself"..." | the contradiction persists in the contract text at pin 2 (:174, :177, :179 against :359); the owner's answer chooses a side without an edit | changed: its closing words 'both passages stand' predate the owner's answer Correct: gap-12 claims G12.c2 and its coverage row: read the answer of comment 7301654958 into this entry (restart of an exited worker on Orca's positive stall proof allowed; budget and the wording of line 303 not stated); K-1 text stays. | evidence-moved.md:2072, :2145-2153, :2155, :2159, :2161 |
| L1366 | premise | "...`git log -1` for `WORKER-CONTRACT.md` prints `303bea45e`). Defaults O-1 to O-8 stand: the Decided block of `.dev/issues/761/issue-summary.md` (lines 41 to 48, re-read now) holds Clay's instr..." | the sentence names the baseline last commit of the contract (`303bea45e`); it is a baseline read, not a pin 2 claim | unchanged: baseline-dated git log fact | none: no moved-path line cited |
| L1367 | premise / G12.c1 | "...The "no" side, line 303, the last line of "Issue pipeline duties" (heading line 292; line 294: "These duties apply only to an issue that the issue watcher claimed with `/sc:issue --claim <N>..." | baseline 155, 158, 160 -> :174, :177, :179 (same text); 71, 73, 75 -> :72, :74, :76; 294 -> :327; baseline 303 is in hunk `-302,2 +353,7` and :359 at pin 2 still reads "relaunch a dead worker by itself (WC-6 and the person decide)" (it also says "move a Status backward", a pin 1 change); the K-1 contradiction between :174-:179 and :359 stands at pin 2 | unchanged: all quoted contract lines stand at their pin 2 numbers | none: outside every hunk (evidence-moved.md:568-574); evidence-moved.md:574 |
| L1368 | premise / G12.c2 | "...#774 part B (S-58, read now): "`src/superclaude/core/WORKER-CONTRACT.md:155` and `src/superclaude/core/WORKER-CONTRACT.md:158` let the coordinator restart a worker at rung L4 of the liveness..." | #774 body is not shown changed (Part 2: updated_at 2026-12-01T05:19:53Z equals S-58); the lines it names (:155, :158, :303) are :174, :177, :359 at pin 2 with the same text; the contract still does not say which rule governs (no edit yet) | unchanged: quote of #774's body; the contract text it quotes is unchanged | evidence-moved.md:2072, :2133 |
| L1369 | premise | "...At the pin (`git blame -l -s` and `git log 44e877319..<pin>` over `src/superclaude/core/WORKER-CONTRACT.md`, read 2026-12-01T04:54:49Z to 05:01:26Z, S-253), PR #933 (S-174; commit `c48c786af..." | pin 1 -> pin 2: PR #933 lines :83, :124, :133, :157, :171-:183 are :84, :139, :148, :173, :187-:199; the L4 row (:158), stall-proof sentence (:161) and restart budget (:163) are :174, :177, :179; the Never line :325 is :359 (all same text) | unchanged: pin 1 numbers map to the same text | none: outside every hunk (evidence-moved.md:568-574) |
| L1370 | premise | "...What the baseline confirms: no sleeping class exists (a Grep for `sleep` and `hibernat` in `WORKER-CONTRACT.md`, `src/superclaude/cli/sweep/*.py` and `src/superclaude/cli/observe/*.py` finds..." | `git grep -n -i -E 'sleep\|hibernat'` over the contract at pin 2 prints :191 only (pin 1 :175, 'Exited or unknown liveness while sleeping is not permission to poke or restart.') | unchanged: the sleep grep still prints one contract line | none: outside every hunk (evidence-moved.md:568-574) |
| L1371 | premise | "...Confirmed: the contradiction between lines 155 and 158 and line 303; #901 "is not a restart rule"; #774 part B as the single owner and #788, #793, #869 as dependants; #339's review sentence;..." | contract lines map to :174, :177, :359 (same text); #774 is still the owner issue (Part 2: open, Iteration 3) | unchanged: lead about lines 155, 158 and 303 and #774 part B as owner | evidence-moved.md:2072 |
| L1378 | coverage | "...The owner issue would close both sub-claims if done as written, but nothing is done: #774's story text still waits for Ryan's answer. O-2 default: no built cover is needed for `fully`; none..." | Part 2: comment 7301654958 (ironbelly, 2026-12-01T05:19:42Z): "Is it right that your merged watcher and coordinator design stays as it is under owner ruling R38 ...? YES"; "Which contract line should govern a worker started for a watcher-claimed issue? Allow a restart of an exited worker on Orca's positive stall proof"; "Could part A go in as one docs-only change set after you confirm part B? Yes"; "Would you like the documents under .dev/releases/backlog/issue-watcher-zero-setup/ updated, or kept ...? Kept, with a one-line note that later changes replaced rows R9, R17, R19 and R25" ; the contract text still carries both sides (:174-:179 and :359; no pull request for #774 in Part 2); the comment says nothing on the small budget (1 per 60 minutes, 2 per lineage), on rewording line 303, or on a stalled but live worker waiting for the person | changed: 'still waits for Ryan's answer' no longer matches #774 Correct: gap-12 coverage paragraph: '#774's story text still waits for Ryan's answer' is stale (answer of 2026-12-01T05:19:42Z, in part); re-judge the K-1 cap with that answer and keep 'nothing is done' (no pull request). | evidence-moved.md:2072, :2145-2153, :2155, :2159, :2161 |
| L1382 | coverage table / G12.c1 | "...G12.c1 \| yes (in part) \| #774 part B (S-58; story S-30; `E1-ryan.md:377-391`, S-27) \| `planned-scheduled` \| `partly` \| acceptance 6 of #774 would settle which rule governs, if done as writte..." | Part 2: #774 comment 7301654958 answers question 2 ('Allow a restart of an exited worker on Orca's positive stall proof'); #772 is still open (Status Spec, Part 2) so 'the story starts only after #772 is closed' holds; K-1 stays in the contract text at pin 2 (:174-:179 against :359) | changed: the G12.c1 row says the question is open Correct: gap-12 coverage table, row G12.c1 ('why'): replace 'the question is open' by the 2026-12-01 answer (restart on Orca's positive stall proof; budget and line 303 wording not stated); keep 'not done'. | evidence-moved.md:2072, :2145-2153, :2155, :2159, :2161, :2073 |
| L1383 | coverage table / G12.c2 | "...G12.c2 \| yes \| #774 part B (same) \| `planned-scheduled` \| `partly` \| the same acceptance 6 closes the contradiction once the rule is chosen and all three lines are made to agree; until then..." | Part 2: the owner chose the rule in part (comment 7301654958, question 2); the three contract lines are still not made to agree at pin 2 (:174, :177, :179 and :359) | changed: the G12.c2 row says 'once the rule is chosen' Correct: gap-12 coverage table, row G12.c2 ('why'): say the rule is now chosen in part (2026-12-01) and the contract lines are not yet edited. | evidence-moved.md:2072, :2145-2153, :2155, :2159, :2161 |
| L1385 | coverage / decided cover | "decided cover: #793 (761.md:44, "IronClaude#793 (Clay, Iteration 4): Gap 12: #716 C12 (#793), #901 and Iteration 3 #774 part B (restart rule)"), verified role: dependant (a playbook that app..." | Part 2 shows no change to #793; the rule is chosen in part but not written, so 'needs the rule from #774' holds | unchanged: #793 is still a dependant of the restart rule | evidence-moved.md:2072, :2145-2153, :2155, :2159, :2161 |
| L1387 | coverage / decided cover | "decided cover: #774 (761.md:46, "IronClaude#774 (outside this planning set; read its current status): Gap 12: #716 C12 (#793), #901 and Iteration 3 #774 part B (restart rule) \| Gap 18: Itera..." | Part 2: comment 7301654958 question 2 answer 'Allow a restart of an exited worker on Orca's positive stall proof' matches the story's 'Yes, on Orca's proof that the worker exited' (E1-ryan.md:388); the budget words ('at most once an hour' against '1 restart per rolling 60 minutes and 2 in total', contract :179) are not addressed; #774 open, Iteration 3, Status Plan | changed: the story's proposed answer now has the owner's answer beside it Correct: gap-12 coverage, 'decided cover: #774': say that Ryan's answer of 2026-12-01 backs the story's proposed answer (restart on Orca's proof of exit) and leaves the budget open; the verdict word stays the later task's. | evidence-moved.md:2072, :2145-2153, :2155, :2159, :2161 |
| L1390 | coverage / search record | "...Read in full for this entry: #774, #793, #901, #788, #869, #465, #791, IronOrca#13, Coder#533 and IronOrca#10; also read in full for this entry, found through the story or the keyword search..." | 'Read in full for this entry: #774' is the 2026-11-29 read; no state sentence | unchanged: dated read record | evidence-moved.md:2072 |
| L1392 | coverage / search record | "...a story file exists for #774 (S-30) and #901 (S-37), and also for #534, #465 and #819 (not read); none for #793, #788, #869, #716, #339, #672 and #791." | story-file listing at the baseline | unchanged: dated Glob record | evidence-moved.md:2072 |
| L1394 | coverage / search record | "...#774 Iteration 3 (start 2026-11-23), Backlog, size M, assignee ironbelly, milestone rel-7.0.0, labels enhancement and issue-watch:trigger; #901 Iteration 3 (start 2026-11-23), Backlog, no si..." | Part 2 (board 2026-12-01T08:35:04Z to 08:35:12Z): #774 Status Plan, Iteration 3, Pipeline Full Submit, size M, assignee ironbelly, milestone rel-7.0.0; updated_at 2026-12-01T05:19:53Z | changed: #774's board fields of 2026-11-29T06:03Z differ from Part 2 Correct: gap-12 'Search before the verdict', bullet 'Board fields read 2026-11-29T06:03Z': keep as dated and add #774 Status Plan, Pipeline Full Submit at 2026-12-01T08:35:12Z. | evidence-moved.md:2159, :2072 |
| L1395 | coverage / search record | "...Iteration 3 #774 (not closed yet))", line 16 lists #788 "after #786 (the story before it in its lane) and Iteration 3 #790 (not closed yet)" and line 296 lists #869 "after #20013 (the story..." | the plan line lists #774 as 'not closed yet'; #774 is still open (Part 2) | unchanged: plan-text sentence | evidence-moved.md:2072 |
| L1401 | cover items / #774 part B (S-58; story S-30; `E1-ryan.md:377-391`, S-27) | "...#774 part B (S-58; story S-30; `E1-ryan.md:377-391`, S-27) \| owner of the restart rule (both sub-claims) \| Iteration 3 (start 2026-11-23), Status Backlog, size M, assignee ironbelly, milesto..." | Part 2: #774 Status Plan, Iteration 3, Pipeline Full Submit, size M; updated_at 2026-12-01T05:19:53Z; 3 comments, the third is the owner's answers (comment 7301654958 (ironbelly, 2026-12-01T05:19:42Z): "Is it right that your merged watcher and coordinator design stays as it is under owner ruling R38 ...? YES"; "Which contract line should govern a worker started for a watcher-claimed issue? Allow a restart of an exited worker on Orca's positive stall proof"; "Could part A go in as one docs-only change set after you confirm part B? Yes"; "Would you like the documents under .dev/releases/backlog/issue-watcher-zero-setup/ updated, or kept ...? Kept, with a one-line note that later changes replaced rows R9, R17, R19 and R25" ); no pull request for #774 in Part 2 (the 'no pull request' sentence holds) | changed: #774's board fields, updatedAt, comment count and 'No answer in either comment' differ from Part 2 Correct: gap-12 cover items, row '#774 part B (S-58 ...)': board field (Status Plan, Pipeline Full Submit), updatedAt 2026-12-01T05:19:53Z, 3 comments, and replace 'No answer in either comment' by the answers of comment 7301654958; state stays `planned-scheduled` (nothing built). | evidence-moved.md:2072, :2145-2153, :2155, :2159, :2161 |
| L1401 | cover items / #774 part B (S-58; story S-30; `E1-ryan.md:377-391`, S-27) | "...It edits `WORKER-CONTRACT.md`, which seven other Iteration 3 stories also edit (`E1-ryan.md:384`: #790, #771, #755, #725, #772, #446, #699) \|" | E1-ryan.md:384 list (#790, #771, #755, #725, #772, #446, #699); at pin 2 #755's contract part is merged (WORKER-CONTRACT.md:86-95 and :97-99 by PR #977, :96 by PR #988, :348 by PR #968) and #771's design PRs are merged; the quote itself stands | unchanged: the story's list of stories that edit the contract is a quote | evidence-moved.md:569, :2084, :2104 |
| L1402 | cover items / `E1-ryan.md:388` (S-27) | "...`E1-ryan.md:388` (S-27) \| decided text of the story of #774 (a proposed answer, not Ryan's answer) \| tracked at baseline \| re-read 06:02Z \| quoted in the `decided cover` display above: "Yes,..." | Part 2: comment 7301654958 question 2: 'Allow a restart of an exited worker on Orca's positive stall proof' (same direction as E1-ryan.md:388 'Yes, on Orca's proof that the worker exited'); the comment says nothing on the small budget (1 per 60 minutes, 2 per lineage), on rewording line 303, or on a stalled but live worker waiting for the person | changed: the story's proposed answer is now matched by the owner's answer Correct: gap-12 cover items, row 'E1-ryan.md:388 (S-27)': say the owner has answered question 2 in the same direction (2026-12-01); the later task decides whether that makes the row `decided`. | evidence-moved.md:2072, :2145-2153, :2155, :2159, :2161 |
| L1403 | cover items / #793 (S-67), item C12 of #716 | "...puts it after #774; the board gives no Iteration) \|" | 'puts it after #774' is plan text; #793 is not a changed source | unchanged: #793 row | evidence-moved.md:2072 |
| L1405 | cover items / #869 (S-68) | "..."Applicable guidance is in HOW-WE-WORK, the skills and WORKER-CONTRACT.md."; its text names no restart. State `planned-unscheduled` \|" | the quoted sentence names WORKER-CONTRACT.md as a document, not a line; #869 is not a changed source | unchanged: #869 row quotes its own text | none: no moved-path line cited |
| L1407 | cover items / #950 (S-248), filed after the baseline | "...#950 (S-248), filed after the baseline \| neighbour (a Stop hook for workers; it restarts nothing) \| OPEN, assignee ironbelly, label enhancement; project 2 Status Backlog, no Iteration, no si..." | Part 2: #950 open, updated_at 2026-12-01T07:23:56Z, 5 comments (1 new: 7304007708, closeout for PR #981 verdict not_done); board Status Backlog, no Iteration, no size (as recorded); PR #965 (merged 2026-12-01T04:01:14Z) changes WORKER-CONTRACT.md at :149 (the S13 row) and at :323 (the sweep sentence on a `cap_reached` row) and tests/skills/test_worker_contract.py at :223-235 and :1286-1413 (141 added lines; blame map evidence-moved.md:1732-1747), not the L4 row (:174) or the Never line (:359); PR #981 adds a log-only Stop-hook skeleton (hooks.json:190-200) | changed: #950's comment count and updatedAt differ; PR #965 is now read Correct: gap-12 cover items, row '#950 (S-248)': 5 comments, updatedAt 2026-12-01T07:23:56Z, PR #981 merged, and replace 'whether it touches the L4 row or the Never line is UNVERIFIED' by the PR #965 read (the S13 row at :149 and the sweep sentence at :323, and its tests; not the L4 row or the Never line). | evidence-moved.md:2009, :2083, :2103, :2111-2112, :2029, :2030, :570, :586, :620, :630, :1732-1747 |
| L1408 | cover items / #716 (S-100), umbrella of C12 | "...WORKER-CONTRACT.md lines 155 and 158 allow a restart in one case, while line 303 says the coordinator never relaunches a dead worker by itself. We would suggest the coordinator may restart a..." | the comment quotes baseline contract lines 155, 158 and 303 (now :174, :177, :359, same text); not a state sentence about a changed source | unchanged: quote of Clay's comment on #716 | none: outside every hunk (contract hunk list evidence-moved.md:568-574) |
| L1412 | cover items / `WORKER-CONTRACT.md` lines 155, 158, 160 and 303 (S-04) | "...`WORKER-CONTRACT.md` lines 155, 158, 160 and 303 (S-04) \| ruling (rule text; the two sides of K-1) \| tracked at baseline; last change `303bea45e` \| read 06:02Z \| quoted in the premise. Neith..." | baseline 155, 158, 160 -> :174, :177, :179 (outside every hunk); 303 is in hunk `-302,2 +353,7` and its quoted words stand at :359; 'last change 303bea45e' is baseline-dated | unchanged: baseline lines map to the same text | none: outside every hunk (evidence-moved.md:568-574); evidence-moved.md:574 |
| L1417 | state | "...no answer from Ryan, start waits for #772) and `planned-unscheduled` for the dependants #793, #788 and #869 (board: no Iteration; the Iteration 4 plan, `volatile`, places them after Iteratio..." | Part 2: #774 Status Plan; answers of comment 7301654958 (the comment says nothing on the small budget (1 per 60 minutes, 2 per lineage), on rewording line 303, or on a stalled but live worker waiting for the person); #772 still open (Status Spec) | changed: the state sentence says #774 is Backlog with no answer from Ryan Correct: gap-12 state: replace 'Backlog, no answer from Ryan' by 'Status Plan, answered in part on 2026-12-01 (restart on Orca's positive stall proof)'; keep 'start waits for #772'. | evidence-moved.md:2072, :2145-2153, :2155, :2159, :2161, :2073 |
| L1417 | state | "...Two pull requests changed the contract after the baseline and neither grants a restart (`git log 44e877319..<pin>` over `src/superclaude/core/WORKER-CONTRACT.md` prints `92337992f` and `c48c..." | at pin 2 the contract was changed by PRs #965 (:149, :323), #966 (:333, worker settings), #968 (:23, :279, :330, :334-:350), #977 and #988 (:86-:99) as well; none of the added text grants a worker restart (Run rule :86-:99 and :348 concern the coordinator's Run; Handoff duty :334-:346 starts a work agent once and 'a handoff whose outcome is failed or blocked is reported and starts nothing') | changed: the sentence 'two pull requests changed the contract after the baseline' is a pin 1 count Correct: gap-12 state, last sentences: add that pin 2 adds PRs #965, #966, #968, #977, #988 to the contract's change list and that none of their text grants a restart. | evidence-moved.md:563-574, :604-646 |
| L1420 | remaining | "...Nothing in the repository or in any open issue settles it; #774 part B owns it and waits for Ryan." | Part 2: Ryan's answer (comment 7301654958, 2026-12-01T05:19:42Z) picks the restart-on-proof side; the contract text still holds both sides | changed: 'waits for Ryan' no longer matches #774 Correct: gap-12 remaining, first bullet: say #774's owner answered on 2026-12-01 and the contract is not yet edited. | evidence-moved.md:2072, :2145-2153, :2155, :2159, :2161 |
| L1423 | remaining | "...The backlog-record choice of #774 (its question 4) is open: "Would you like the documents under `.dev/releases/backlog/issue-watcher-zero-setup/` updated, or kept as the record of decisions..." | Part 2: question 4 answer 'Kept, with a one-line note that later changes replaced rows R9, R17, R19 and R25' (comment 7301654958) | changed: question 4 of #774 is answered Correct: gap-12 remaining, fourth bullet: replace 'is open' by the 2026-12-01 answer (kept, with a one-line note on rows R9, R17, R19, R25). | evidence-moved.md:2152, :2155 |
| L1425 | remaining | "...wrote `src/superclaude/core/WORKER-CONTRACT.md:171`, "This is the single contract-owned errored-state response for the in-session coordinator; a playbook points here rather than copying its..." | WORKER-CONTRACT.md:171 (pin 1) -> :187 at pin 2 ('API-error continuation. This is the single contract-owned errored-state response ...') | unchanged: pin 1 line 171 maps to the same text | none: outside every hunk (contract hunk list evidence-moved.md:568-574) |
| L1426 | remaining | "...the fourth question of #774 beyond the first sentence of its text (read in full, no answer exists); whether PR #965, merged on 2026-12-01 after the pin and named in #950's comment of 2026-12..." | Part 2: question 4 answered in comment 7301654958 (see L1423) | changed: the 'fourth question of #774 ... no answer exists' point is answered Correct: gap-12 remaining, UNVERIFIED bullet: drop the fourth-question item (answered 2026-12-01). | evidence-moved.md:2152, :2155 |
| L1426 | remaining | "...whether PR #965, merged on 2026-12-01 after the pin and named in #950's comment of 2026-12-01T04:46:09Z (S-248), changes the L4 row or the "Never" line (not read). Read since the first read:..." | PR #965's contract hunks `-133,0 +149` (adds the S13 row at WORKER-CONTRACT.md:149) and `-307 +323` (the sweep sentence at :323) and its test hunks (tests/skills/test_worker_contract.py:223-235 and :1286-1413); the L4 row is :174 and the Never line :359 at pin 2, outside both contract hunks | changed: PR #965 is now read; it does not touch the L4 row or the Never line Correct: gap-12 remaining, UNVERIFIED bullet: replace the PR #965 item by the read (the S13 row at :149, the sweep sentence at :323 and the tests at :223-235 and :1286-1413; not the L4 row or the Never line); the same fix applies to the 're-check when' item and the #950 row. | evidence-moved.md:570, :586, :620, :630, :1702, :1732-1747, :2029 |
| L1426 | remaining | "...Read since the first read: outside `.dev/tasks/` PR #933 changes only `src/superclaude/core/WORKER-CONTRACT.md` and `tests/skills/test_worker_contract.py` (S-174, its file list read 2026-12-..." | 'PR #933 changes only the contract and tests/skills/test_worker_contract.py' is history of that pull request; the test file has more hunks at pin 2 from later pull requests (evidence-moved.md:1702-1726) | unchanged: PR #933's file list statement is a pin 1 read | evidence-moved.md:1695-1726 |
| L1431 | story mapping | "...#774 (761.md:46 and 761.md:35): `partly`. Limiting sentences: "Which rule and budget, if any, should apply?" and "This is a question, not an agreed rule." (#774 body), "This part needs Ryan'..." | Part 2: comment 7301654958 answers 'Which rule and budget, if any, should apply?' in part (restart on Orca's positive stall proof); 'This is a question, not an agreed rule.' is #774's body text, still there | changed: the limiting sentences about #774 predate Ryan's answer Correct: gap-12 story mapping, #774 bullet: add that Ryan answered question 2 on 2026-12-01 and that 'This part needs Ryan's answer at the start of the story' is now answered in part; the verdict word is re-judged later. | evidence-moved.md:2072, :2145-2153, :2155, :2159, :2161 |
| L1432 | story mapping | "...#950 (S-248, filed after the baseline; `does not cover`: "Do not depend on the hook for recovery. Preserve S6 handoff and the coordinator's bounded liveness ladder and stall-proof rules.")." | #950 role sentence rests on its body risk row and Out of Scope; Part 2 shows only a new closeout comment (7304007708) | unchanged: #950 role 'does not cover' | evidence-moved.md:2103, :2112 |
| L1436 | conflicts | "...K-1 (restart; the conflict register holds it, not restated here): lines 155, 158 and 160 against line 303 of `WORKER-CONTRACT.md`, with #774 part B as answer owner and the budget words of `E..." | Part 2: the answer owner answered question 2 (comment 7301654958); the contract still holds both sides at pin 2 (:174-:179 against :359), so the conflict text is unchanged | changed: K-1 names #774 as answer owner and treats the answer as missing Correct: gap-12 conflicts: add the 2026-12-01 answer of the answer owner; the cap statement stays until the contract text is edited, and the later task decides the rank effect. | evidence-moved.md:2072, :2145-2153, :2155, :2159, :2161 |
| L1441 | owner decision | "...#774 part B asks it: "Which rule and budget, if any, should apply?" Who answers: Ryan, owner of #774 ("This part needs Ryan's answer at the start of the story", `E1-ryan.md:388`); Clay's que..." | Part 2: Ryan's answer to question 2 picks 'Allow a restart of an exited worker on Orca's positive stall proof'; the budget is not stated | changed: slot S12's question is answered in part Correct: gap-12 owner decision S12, question paragraph: add that Ryan answered on 2026-12-01 (rule), leaving the budget and the line 303 wording; slot S12's 'Answer: none' line is for the later task to re-judge (it is written after G2). | evidence-moved.md:2072, :2145-2153, :2155, :2159, :2161 |
| L1442 | owner decision | "...Options, from #774's own list:" | 'Options, from #774's own list'; the options are body text | unchanged: list heading | evidence-moved.md:2133 |
| L1443 | owner decision | "...Option 1, #774's suggestion (labelled there "a question, not an agreed rule"): "allow a restart of an exited worker on Orca's positive stall proof, with a small budget such as the existing 1..." | body text 'allow a restart of an exited worker on Orca's positive stall proof, with a small budget ...' is unchanged; the owner's answer matches its first clause | unchanged: option 1 is #774's own suggestion | evidence-moved.md:2072, :2145-2153, :2155, :2159, :2161 |
| L1444 | owner decision | "...The words "if any" in #774's question allow it." | Part 2: question 2 answer names the restart-on-proof rule, not 'line 303 governs' | changed: option 2 was not the owner's choice Correct: gap-12 owner decision S12, option 2: mark it as not chosen by the 2026-12-01 answer (kept as an option in the record). | evidence-moved.md:2072, :2145-2153, :2155, :2159, :2161 |
| L1446 | owner decision | "...Backlog record (#774 question 4): update the documents under `.dev/releases/backlog/issue-watcher-zero-setup/`, or keep them as the record of the day with "a one-line note that later changes..." | Part 2: question 4 answer 'Kept, with a one-line note that later changes replaced rows R9, R17, R19 and R25' | changed: the backlog-record option is answered Correct: gap-12 owner decision S12, 'Backlog record' option: record the answer 'kept, with a one-line note' (2026-12-01). | evidence-moved.md:2152 |
| L1447 | owner decision | "...Cost: the restart still waits for Ryan's answer, and #774 starts only after #772 closes." | Part 2: Ryan answered question 2 on 2026-12-01; #774 starts only after #772 closes (story text, unchanged); #772 open (Status Spec) | changed: 'the restart still waits for Ryan's answer' no longer matches Correct: gap-12 owner decision S12, recommendation: replace 'still waits for Ryan's answer' by 'Ryan answered on 2026-12-01; the budget and the line 303 wording are open'. | evidence-moved.md:2072, :2145-2153, :2155, :2159, :2161, :2073 |
| L1447 | owner decision | "...`src/superclaude/core/WORKER-CONTRACT.md:175`, which ends "Exited or unknown liveness while sleeping is not permission to poke or restart." (S-253). The L4 row (`:158`) and the stall-proof s..." | WORKER-CONTRACT.md:175 (pin 1) -> :191 at pin 2; the sleep grep prints that line only | unchanged: the sleep sentence maps to the same text | none: outside every hunk (contract hunk list evidence-moved.md:568-574) |
| L1448 | owner decision | "...whether #793 and #788 stay in Iteration 4 behind #774; whether the API-error rule of PR #933 and the restart rule keep the one shared cap that `stories/901.md:35` asks for ("one cap rule for..." | WORKER-CONTRACT.md:177 and :179 (pin 1) -> :193 and :195 at pin 2 (same text); #793 and #788 are not changed sources | unchanged: pin 1 lines map to the same text | none: outside every hunk (contract hunk list evidence-moved.md:568-574) |
| L1451 | owner decision | "...Ryan or Clay answers #774 part B or #716 item 3, or `E1-ryan.md:388` changes; #772 closes (the start condition of #774); `WORKER-CONTRACT.md` lines 155 to 160 or the "Never" line (303 at the..." | Part 2: comment 7301654958 of 2026-12-01T05:19:42Z answers #774's four questions (part B question 2 included) | changed: the trigger 'Ryan or Clay answers #774 part B' fired Correct: gap-12 re-check when: record that the #774 part B trigger fired on 2026-12-01 (comment 7301654958); #716 item 3 is not shown answered. | evidence-moved.md:2072, :2145-2153, :2155, :2159, :2161 |
| L1451 | owner decision | "...the contract change of PR #965 (merged after the pin, named in #950's comment, S-248) is read. Fired after the baseline and handled in this entry: #901 closed (2026-11-30T23:08:13Z, S-69); P..." | PR #965 changes WORKER-CONTRACT.md at :149 (S13 row) and :323 (sweep sentence) and tests/skills/test_worker_contract.py at :223-235 and :1286-1413; it does not touch :174-:179 or :359 | changed: 'the contract change of PR #965 ... is read' is now done Correct: gap-12 re-check when: drop PR #965 from the trigger list and record the read. | evidence-moved.md:570, :586, :620, :630, :1702, :1732-1747 |
| L1451 | owner decision | "...`WORKER-CONTRACT.md` lines 155 to 160 or the "Never" line (303 at the baseline, 320 on `origin/integration` at the time of the read) change; PR #933 or a later pull request changes the L4 ro..." | WORKER-CONTRACT.md lines 155-160 are :174-:179 and the Never line is :359 at pin 2, same text (moved only) | unchanged: the line-position triggers on the contract did not fire in text | none: outside every hunk (evidence-moved.md:568-574) |
| L1451 | owner decision | "...rewrote the "Never" line, `src/superclaude/core/WORKER-CONTRACT.md:325` at the pin, and kept its restart words (S-253)." | WORKER-CONTRACT.md:325 (pin 1) -> :359 at pin 2, same text ('move a Status backward' and 'relaunch a dead worker by itself (WC-6 and the person decide)') | unchanged: PR #944's Never-line sentence maps to :359 | none: outside every hunk (contract hunk list evidence-moved.md:568-574) |

#### gap-13

| draft line | claim or field | the draft's assertion (quoted, at most 200 characters) | fact at pin 2 (path:line at pin 2, or the GitHub read with its time) | verdict | evidence-file line |
|---|---|---|---|---|---|
| L1469 | claims / G13.c1 (sub-claim) | "- G13.c1: the watcher starts one issue per 5-minute run. `premise stale: the cron entry runs every minute (Coder PR #526, S-51)`; it leaves the roll-up. Evidence above. Change to record: the..." | doc lines issue-watcher-setup.md:192, hand-off design :23 unchanged at pin 2; #774 A.8 role unchanged | unchanged: cadence evidence is Coder and crontab text plus doc lines that are outside every hunk | none: outside every hunk (evidence-moved.md:118, :164) |
| L1471 | claims / G13.c2 (sub-claim) | "- G13.c2: at most 6 launches per repository in a rolling 24 hours. Live. Evidence above. A code change is needed to move it (`issue-watcher-setup.md:234`)." | issue-watcher-setup.md:234 same text at pin 2 | unchanged: its evidence cites issue-watcher-setup.md:234 and code | none: outside every hunk (evidence-moved.md:118) |
| L1472 | claims / G13.c3 (sub-claim) | "- G13.c3: a busy week queues up. Live by the design, not observed (no queue measurement is readable). Evidence above." | issue-watcher-setup.md:366 and :570 same text at pin 2 | unchanged: its evidence cites issue-watcher-setup.md:366 and :570 and code | none: outside every hunk (evidence-moved.md:118) |
| L1470 | claims / G13.c4 (sub-claim) | "- G13.c4: one issue per run across all repos (the second half of the first sentence). Live. Evidence above. Owner ruling R5 and R16; module constant, not a setting." | docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1742 at pin 2 | unchanged: its evidence is code and R5/R16 (S-109 line 1740 maps to :1742, same text) | none: outside every hunk (evidence-moved.md:24-110) |
| L1461 | premise / G13.c1 | "...Text that still says 5 minutes at the baseline: `docs/designs/issue-watcher.md:15` "Every 5 minutes (cadence comes from a cron entry that is a follow-up, FU-2)", `docs/designs/issue-watcher-..." | issue-watcher-setup.md:192, :282, :670 and issue-watcher-zero-setup-coder-handoff.md:23 are outside every hunk at pin 2 (setup hunks at 181, 360, 710, 715-716; hand-off design only 66-67); issue-watcher.md and Coder files are not moved paths | unchanged: the cadence texts keep their numbers | none: outside every hunk (evidence-moved.md:118, :164) |
| L1461 | premise / G13.c1 | "...#774 item A.8 names the first two places only, the hand-off design line 23 and `issue-watcher.md:15` (S-58, read now): "`docs/designs/issue-watcher-zero-setup-coder-handoff.md:23`, with cron..." | Part 2: #774 body unchanged (updated_at equals S-58, 2026-12-01T05:19:53Z); comment 7301654958 does not touch A.8 (its question 3 says part A can go in as one docs-only change set after part B is confirmed) | unchanged: #774 A.8 text and state are unchanged for A.8 | evidence-moved.md:2072, :2133, :2151 |
| L1462 | premise / G13.c4 | "...one line of the technical reference (S-109, line 1740: "`MAX_LAUNCHES_PER_CYCLE` 1 (declared at `:35` and referenced nowhere else in `src`; in practice the candidate loop stops once a candid..." | docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1742 at pin 2 holds the 'Issue watcher constants' row with `MAX_LAUNCHES_PER_CYCLE` 1 (baseline 1740; outside every hunk) | unchanged: S-109 line 1740 maps to the same text | none: outside every hunk (evidence-moved.md:24-110) |
| L1463 | premise / G13.c2 | "...It cannot be changed without code (`issue-watcher-setup.md:234`, S-16): "The timeouts, the day cap of 6 launches in 24 hours, the 60-minute lease and the limit of 10 candidates per cycle are..." | issue-watcher-setup.md:234 at pin 2 is the baseline text ('The timeouts, the day cap of 6 launches in 24 hours ... are fixed in the code') | unchanged: setup-guide line 234 is outside every hunk | none: outside every hunk (evidence-moved.md:118) |
| L1464 | premise / G13.c3 | "...(`audit.py:78` `"day_cap": ("skip", 0),` in S-133; `issue-watcher-setup.md:366`, the reason table: "\| 0 \| decision, skip \| `day_cap` \| 6 launches already count in the last 24 hours \|"), so i..." | issue-watcher-setup.md:366 and :570 keep their text; `cli.py:159` (S-10) is src/superclaude/cli/issue_watch/cli.py, not the moved issue_pipeline/cli.py | unchanged: setup-guide lines 366 and 570 are outside every hunk; cli.py:159 is not a moved path | none: outside every hunk (evidence-moved.md:118) |
| L1466 | premise | "...#816 covers none of the pace (its text has no word on it, below); #820 W12 is the closest owner and is a neighbour; #812 and #817 are "Later" in the Iteration 4 plan (`OVERVIEW-BY-PERSON.md:..." | Part 2: #816 and #774 are open; the new comments do not show a change to the W8 body or to A.8 | unchanged: roles of #816 and #774 A.8 are unchanged | evidence-moved.md:2069, :2072 |
| L1469 | claims / G13.c1 | "...in three IronClaude doc places (`issue-watcher.md:15`, `issue-watcher-setup.md:192`, the hand-off design line 23) and in two Coder places (`startup.sh:159` to `:160`, the Coder#515 note)." | issue-watcher-setup.md:192 and the hand-off design :23 are outside every hunk at pin 2; issue-watcher.md:15 is not a moved path | unchanged: the three doc places keep their lines | none: outside every hunk (evidence-moved.md:118, :164) |
| L1471 | claims / G13.c2 | "...A code change is needed to move it (`issue-watcher-setup.md:234`)." | issue-watcher-setup.md:234 same text at pin 2 | unchanged: line 234 is outside every hunk | none: outside every hunk (evidence-moved.md:118) |
| L1474 | coverage | "...#816 W8 (an alert), #774 A.8 (docs) and Clay's comment on #717 (`raised, not owned`, O-7 default) add no coverage. A `partly` would need one of them to close a sub-claim; none does. No equal..." | Part 2: no pull request for #816 or #774; roles rest on their bodies | unchanged: #816 and #774 stay neighbours | evidence-moved.md:2069, :2072 |
| L1478 | coverage table / G13.c1 | "...the docs side is #774 A.8 (S-58, K-6) \| `built` for the change itself: PR #526, merge commit `ca7c15661be406328a440bb4fff8118b73b22e0a`, merged 2026-11-23T17:46:37Z; present at the Coder pin..." | Part 2: #774 open, no pull request; the docs correction is not done | unchanged: #774 A.8 is still the docs owner | evidence-moved.md:2072 |
| L1480 | coverage table / G13.c2 | "...`issue-watcher-setup.md:234` calls it a proposal "to confirm after the shadow run"; no issue or story schedules the confirmation or a change \|" | issue-watcher-setup.md:234 same text at pin 2 | unchanged: line 234 is outside every hunk | none: outside every hunk (evidence-moved.md:118) |
| L1483 | coverage / decided cover | "decided cover: #816 (761.md:47, "IronClaude#816 (outside this planning set; read its current status): Gap 13 to 15: Iteration 3 #816 (W8) and Clay's comment on #717"), verified role: neighbo..." | Part 2: #816 W8 body not shown changed; two new comments (accuracy check out_of_date, claim) are not read (UNVERIFIED); no pull request | unchanged: #816's role 'neighbour' stands | evidence-moved.md:2069, :2099 |
| L1484 | coverage / decided cover | "decided cover: Clay's comment on #717 (761.md:47 and 761.md:48, "IronClaude#717 (Leandro, Later): Gap 13 to 15: Iteration 3 #816 (W8) and Clay's comment on #717 \| The #761 coverage document..." | #816 appears only as a name inside the story line quote; Part 2 does not touch #717 | unchanged: Clay's comment on #717 is not a changed source | evidence-moved.md:2069 |
| L1487 | coverage / search record | "...Read in part: #717's body (lines 50 to 159, the W4 to W14 text, and matching lines), #816 (the W8 part of the body, lines 1 to 21, a whole-body search and both comments), #817 (the W9 part,..." | the sentence lists #818 (S-62) as title only and #816 and #774 as read on 2026-11-29; Part 2 changes none of those sentences | unchanged: dated read record | evidence-moved.md:2069, :2072, :2076 |
| L1489 | coverage / search record | "...a story file exists for #774 (S-30) and #816 (S-33), and none for #717, #811, #812, #817 and #820." | story-file listing at the baseline | unchanged: dated Glob record | evidence-moved.md:2069, :2072 |
| L1491 | coverage | "...the watcher items among them are #761, #716, #717, #774, #811 to #821 (the W items), none besides the neighbours already named concerns the launch limits. Coder limit 50, count 6, total 7; t..." | titles only | unchanged: dated title list | evidence-moved.md:2072 |
| L1494 | coverage | "...Three of the 55 were created after 2026-11-29T06:00Z, #950 (S-248), #957 (S-251) and #942 (title read: coordinators that read an autocomplete suggestion as unsent user text), and none of the..." | the sentence says #950 (S-248) was created after 2026-11-29T06:00Z; unchanged | unchanged: #950 is named only as a created-after-the-baseline hit | evidence-moved.md:2083 |
| L1495 | coverage / search record | "...#816 Iteration 3, Backlog, no size, assignee ironbelly, milestone rel-7.0.0; #774 Iteration 3, Backlog, size M, assignee ironbelly, milestone rel-7.0.0; #717 Backlog, no Iteration, size XL,..." | Part 2 (board 2026-12-01T08:35:04Z to 08:35:12Z): #816 Status Spec, Iteration 3, Pipeline Full, no size; #774 Status Plan, Iteration 3, Pipeline Full Submit, size M | changed: #816's and #774's board fields of 2026-11-29T06:17Z differ from Part 2 Correct: gap-13 'Search before the verdict', bullet 'Board fields read 2026-11-29T06:17Z': keep as dated and add #816 (Status Spec, Pipeline Full) and #774 (Status Plan, Pipeline Full Submit) at 2026-12-01T08:35:12Z. | evidence-moved.md:2069, :2099, :2159 |
| L1503 | cover items / #811 W3 (S-185) | "...The cadence question is carried in #774 item 8." It makes no ruling on the day cap or the launches per run. State as cover for G13.c2 to c4: `none` \|" | quote of #811's closing comment; #774 item 8 is body text | unchanged: #811's sentence about #774 item 8 | evidence-moved.md:2072 |
| L1504 | cover items / #774 item A.8 (S-58; story S-30; `E1-ryan.md:377-391`, S-27) | "...#774 item A.8 (S-58; story S-30; `E1-ryan.md:377-391`, S-27) \| neighbour (the docs side of G13.c1; "This issue comes from gap 18 and parts of gaps 12 and 13") \| Iteration 3, Status Backlog,..." | Part 2: #774 Status Plan, Iteration 3, Pipeline Full Submit, size M; updated_at 2026-12-01T05:19:53Z; 3 comments, the third is the owner's four answers (question 3: part A as one docs-only change set after part B is confirmed: Yes); 'Start when: #772 is closed' is story text and #772 is still open | changed: #774's board fields, updatedAt, comment count and comment reading differ from Part 2 Correct: gap-13 cover items, row '#774 item A.8 (S-58 ...)': board field (Status Plan, Pipeline Full Submit), updatedAt 2026-12-01T05:19:53Z, 'both comments' to three, and add the 2026-12-01 answer on question 3 (docs-only change set for part A); state stays `planned-scheduled`. | evidence-moved.md:2072, :2151, :2159 |
| L1507 | cover items / #816 W8 (S-125; story S-33) | "...#816 W8 (S-125; story S-33) \| neighbour for gap 13 (named by the story) \| Iteration 3, Status Backlog, no size, assignee ironbelly, milestone rel-7.0.0 (board, 06:17Z); OPEN; updatedAt 2026-..." | Part 2: #816 open; Status Spec, Iteration 3, Pipeline Full, no size; updated_at 2026-12-01T05:28:00Z; 4 comments (2 new: accuracy check out_of_date 7301798993 and claim 7301799417); the row records Backlog, updatedAt 2026-11-28T16:33:23Z and 'both comments' | changed: #816's board fields, updatedAt and comment count differ from Part 2 Correct: gap-13 cover items, row '#816 W8 (S-125 ...)': board field (Status Spec, Pipeline Full), updatedAt 2026-12-01T05:28:00Z and 4 comments; role 'neighbour' unchanged unless the accuracy-check comment (not read) changes the W8 text. | evidence-moved.md:2069, :2099 |
| L1510 | cover items / `issue-watcher.md:814-823` (S-15) and `issue-watcher-setup.m | "...`issue-watcher.md:814-823` (S-15) and `issue-watcher-setup.md:234` (S-16) \| design text (proposals) \| tracked at baseline; last change of the setup guide `95d4c010c`, of the design `9421d87d..." | issue-watcher-setup.md:234 same text at pin 2; the file changed elsewhere (181, 360, 710, 715-716), so 'last change 95d4c010c' is baseline-dated; issue-watcher.md is not a moved path | unchanged: setup-guide line 234 is outside every hunk | none: outside every hunk (evidence-moved.md:118) |
| L1515 | state | "...#774 (docs, A.8 only) and #816 (an alert): yes, board Iteration 3 and a story each (S-30, S-33); neither covers the caps. Owner decision: none exists for the pace; Clay's comment and his 24..." | Part 2: #774 Iteration 3 (Status Plan) and #816 Iteration 3 (Status Spec); story files S-30 and S-33 are not touched | unchanged: #774 and #816 still sit on Iteration 3 with a story each | evidence-moved.md:2069, :2159 |
| L1519 | remaining | "...Whether the day cap should be confirmed, as `issue-watcher-setup.md:234` says it is for the owner "after the shadow run": no record of a confirmation is found." | issue-watcher-setup.md:234 same text at pin 2 | unchanged: line 234 is outside every hunk | none: outside every hunk (evidence-moved.md:118) |
| L1522 | remaining | "...The "5 minutes" statements: three in IronClaude docs (#774 A.8 names two of them; the third, in the setup guide, falls under the W15 runbook rewrite, #823) and two in Coder (`startup.sh:159`..." | #774 A.8 and #823 are not shown changed (Part 2: #823 unchanged, S-65) | unchanged: the doc statements keep their places | evidence-moved.md:2072, :2074 |
| L1526 | story mapping | "...#816 (761.md:47): `does not cover` (for gap 13). Limiting sentences: "What to build: make `issue-watch status` read the audit log and exit non-zero after three consecutive cycles that end wi..." | quotes of #816's body; no body change shown | unchanged: #816 'does not cover' for gap 13 | evidence-moved.md:2069, :2099 |
| L1527 | story mapping | "..."cites Iteration 3 #816 (W8) and Clay's comment on #717 for gap 15" (761.md:48)." | the sentence quotes the story's line about #816 and Clay's comment | unchanged: story-line quote | evidence-moved.md:2069 |
| L1528 | story mapping | "...#774 A.8 (`partly`, docs side of G13.c1 only: "Any behaviour change in the watcher, the coordinator or `/sc:issue`." is out of its scope), #820 (`does not cover`: it measures; "the review it..." | Part 2: #774 body unchanged; A.8 out-of-scope sentence is body text | unchanged: #774 A.8 role unchanged | evidence-moved.md:2072 |
| L1532 | conflicts | "...both sides were re-read at the baseline for this entry (`issue-watcher.md:15`, `issue-watcher-setup.md:192`, `issue-watcher-zero-setup-coder-handoff.md:23` against `crontab -l` line 3 and `s..." | issue-watcher-setup.md:192 and issue-watcher-zero-setup-coder-handoff.md:23 keep their numbers and text at pin 2 | unchanged: K-6 docs lines are outside every hunk | none: outside every hunk (evidence-moved.md:118, :164) |
| L1533 | conflicts | "...in IronClaude, `issue-watcher-setup.md:192` ("every 5 minutes (the cadence the timeouts are sized for)") is not in A.8's list either (#774 lists `issue-watcher-setup.md` as "overlap referenc..." | issue-watcher-setup.md:192 same text at pin 2; the #774 quotation ('overlap reference for #717 W15 ...') is body text | unchanged: setup-guide line 192 is outside every hunk | none: outside every hunk (evidence-moved.md:118) |
| L1541 | owner decision | "...with the code change that `issue-watcher-setup.md:234` says any change needs ("If one of them has to change, that is a code change, not a configuration edit.")." | issue-watcher-setup.md:234 same text at pin 2 | unchanged: line 234 is outside every hunk | none: outside every hunk (evidence-moved.md:118) |
| L1543 | owner decision | "...to be fixed with #774 A.8 or on its own; whether his 24 Nov call "fine to start" stands (O-4)." | #774 A.8 unchanged (Part 2) | unchanged: question about fixing the Coder text with #774 A.8 | evidence-moved.md:2072 |
| L1546 | owner decision | "...#812, #817 or #774 changes the launch limits or the poll text; `cycle.py:35` or `:36`, `record.py:443` or `dispatch.py:22` to `:27` changes (a limit moved, made configurable or removed); the..." | Part 2: #774's only new text is the owner's answers; no pull request, no change to the poll text or the launch limits | unchanged: the #774 trigger did not fire | evidence-moved.md:2072, :2145-2153 |

#### Changed rows, one line each (for the feed)

- gap-7 L912 (premise): gap-7 premise, bullet 'worker': replace the S-04 line 297 sentence by the pin 2 text (`WORKER-CONTRACT.md:330` and `:334`, PR #968): the coordinator now starts the work agent for worktree, full and full-submit claims as well.
- gap-7 L919 (premise): gap-7 premise, third bullet (the paragraph that starts 'At the pin'): add one sentence 'at pin 2' naming the pieces PR #968, #977, #988 and #981 added; keep the pin 1 sentence as dated.
- gap-7 L974 (simplification / 7d): gap-7 simplification, bullet 7d: quote `WORKER-CONTRACT.md:330` and `:334` instead of S-04 line 297 and say the claim-to-coordinator handoff (PR #968) is text a fold of the worker would touch; the outcome words are re-judged by the later task, not here.
- gap-8 L1037 (coverage / search record): gap-8 'Search before the verdict', bullet 'New cover found' (board fields read 2026-11-29T05:16Z): keep it as dated and add that #816 is Status Spec, Pipeline Full at 2026-12-01T08:35:12Z.
- gap-8 L1047 (cover items / #816 (S-125)): gap-8 cover items, row '#816 (S-125)': board field and state at read (Status Spec, Pipeline Full), updatedAt 2026-12-01T05:28:00Z and 4 comments; the role 'neighbour (does not cover)' stands unless the accuracy-check comment, not read here, changes the W8 text.
- gap-9 L1103 (claims / G9.c1 (sub-claim)): gap-9 claims, G9.c1: keep the claim; correct its evidence bullet and the premise sentence as in the rows for L1095 and L1097.
- gap-9 L1104 (claims / G9.c2 (sub-claim)): gap-9 claims, G9.c2: keep the claim; correct the premise bullet's grep count as in the row for L1098.
- gap-9 L1095 (premise): gap-9 premise, last sentence ('prints nothing ... G9.c1 holds at the pin as written'): add a pin 2 read that the three files changed (PR #968), the cited lines moved to worker-brief.txt:14, brief.py:109 and test_brief.py:341-345 with the same text, and WC-17 and the duty are :60 and :351.
- gap-9 L1097 (premise / G9.c1): gap-9 premise, bullet G9.c1: replace the docstring quote by the pin 2 docstring (`brief.py:4-7`); the gap stays about the level none rows because the `Plan approval:` line of the head (worker-brief.txt:14) is unchanged.
- gap-9 L1098 (premise / G9.c2): gap-9 premise, bullet G9.c2 (the pin paragraph): the STAGE grep count is nine lines at pin 2 (a second brief.py hit at :68); the plan-stage keying is unchanged.
- gap-9 L1122 (coverage / search record): gap-9 'Search before the verdict', bullet 'New cover found' (board fields read 2026-11-29T05:26Z): keep as dated and add #772 Status Spec, Pipeline Full Submit at 2026-12-01T08:35:12Z.
- gap-9 L1130 (cover items / #772 (S-53)): gap-9 cover items, row '#772 (S-53)': board field and state at read (Status Spec, Pipeline Full Submit at 2026-12-01T08:35:12Z); role 'neighbour (K-3; does not cover)' unchanged.
- gap-9 L1137 (state): gap-9 state: replace 'the brief, its builder and its test being unchanged (premise, S-253)' by the pin 2 reading (files changed by PR #968, line and pin test still present).
- gap-9 L1167 (owner decision): gap-9 re-check when, closing sentence ('Did not fire (S-253)'): rewrite for pin 2: the three lines moved (14, 109, 341-345) with the same text, and the diff stat of the premise is not empty (PR #968).
- gap-10 L1193 (claims / G10.c1 (sub-claim)): gap-10 claims, G10.c1 and its premise bullet: apply the corrections of the L1177 rows (S-04 297 quote, S-13 line 7 quote, 'launched agent', the diff-stat sentence).
- gap-10 L1194 (claims / G10.c2 (sub-claim)): gap-10 claims, G10.c2 and its premise bullet: apply the corrections of the L1178 rows ('hooks.json is unchanged', the guard history).
- gap-10 L1177 (premise / G10.c1): gap-10 premise, bullet G10.c1: replace the S-04 line 297 quote ('launch their own agent ... the coordinator starts no worker for them and no brief has a level slot') by the pin 2 sentence at `WORKER-CONTRACT.md:330`; the coordinator now starts the work agent from the claim's handoff record.
- gap-10 L1177 (premise / G10.c1): gap-10 premise, bullet G10.c1: replace the S-13 line 7 quote by worker-brief.txt:7-9 and say that the brief now has a `launch` row (:33-35) whose chain can include /sc:implement; the four level none rows still have no implement row.
- gap-10 L1177 (premise / G10.c1): gap-10 premise, bullet G10.c1: say 'the work agent the coordinator starts from the claim's handoff record' where it says 'the launched agent' (PR #968); the line numbers launch-prompt.md:59-60 stay.
- gap-10 L1177 (premise / G10.c1): gap-10 premise, bullet G10.c1: the clause '`git diff --stat 44e877319` over `worker-brief.txt` and `brief.py` prints nothing' is a pin 1 read; add the pin 2 read (both files changed by PR #968; the level none rows still have no implement row).
- gap-10 L1178 (premise / G10.c2): gap-10 premise, bullet G10.c2 (the pin paragraph): 'hooks.json is unchanged' is wrong at pin 2: PR #981 added a Stop block (hooks.json:190-200); the registrations at :67 and :120 are unchanged.
- gap-10 L1178 (premise / G10.c2): gap-10 premise, bullet G10.c2 (pin paragraph): add that PR #968 changed the guard again (three comment lines at :458-:460 and the pattern at :462); the 'guard has no stage input' statement still holds.
- gap-10 L1179 (premise / G10.c3): gap-10 premise, bullet G10.c3 (the pin paragraph): add 'at pin 2 launch-prompt.md changed at line 16 only (PR #990); lines 27, 29, 31 and 51 are unchanged'.
- gap-10 L1213 (coverage / search record): gap-10 'Search before the verdict', bullet 'Board fields read 2026-11-29T05:39Z': keep as dated and add #772 and #818 at 2026-12-01T08:35:12Z (Status Spec, Pipeline Full Submit).
- gap-10 L1219 (cover items / #772 (S-53; story S-29, `E1-ryan.md:361-374` in S-27)): gap-10 cover items, row '#772 (S-53; story S-29 ...)': board field and state at read (Status Spec, Pipeline Full Submit) and updatedAt 2026-12-01T07:52:23Z; comments still two and no answer to (a) to (d).
- gap-10 L1225 (cover items / launch-level guard (S-139, S-140, S-141)): gap-10 cover items, row 'launch-level guard (S-139, S-140, S-141)': add PR #968's three comment lines and pattern edit after the PR #944 clause.
- gap-10 L1228 (cover items / #825 (S-147), #678 (S-148), Coder#544 (S-149), #818 (S-62), ): gap-10 cover items, row '#825 (S-147), #678 (S-148), Coder#544 (S-149), #818 (S-62), #832 (S-150)': board field of #818 (Status Spec, Pipeline Full Submit at 2026-12-01T08:35:12Z); role 'neighbour' unchanged.
- gap-10 L1265 (owner decision): gap-10 re-check when: record that 'refs/claim.md line 81 changes' fired at pin 2 (now :83, text kept, PR #990) and that the others did not.
- gap-10 L1265 (owner decision): gap-10 re-check when, closing sentence: hooks.json is not unchanged at pin 2 (Stop block :190-:200, PR #981); lines 67 and 120 are.
- gap-11 L1282 (claims / G11.c1 (sub-claim)): gap-11 claims and coverage row G11.c1: re-read #771's comments (7301775446, 7301775856, 7304005301) and the bodies of PRs #978 and #987 before the verdict, state and 'open question' wording of this entry are kept.
- gap-11 L1283 (claims / G11.c2 (sub-claim)): gap-11 claims and premise bullet G11.c2: see the L1276 rows.
- gap-11 L1284 (claims / G11.c3 (sub-claim)): gap-11 claims and coverage row G11.c3: re-read #771's comments (7301775446, 7301775856, 7304005301) and the bodies of PRs #978 and #987 before the verdict, state and 'open question' wording of this entry are kept.
- gap-11 L1274 (premise): gap-11 premise, pin paragraph: 'prints one line, WORKER-CONTRACT.md:23' is a pin 1 read; add that at pin 2 it prints :24, :93, :96 and :349, and that the four-file statement holds.
- gap-11 L1274 (premise): gap-11 premise, pin paragraph: 'commands/issue.md changed only to add implement' is a pin 1 read; add that at pin 2 it changed in 12 places (PRs #967, #968) and the --plan grep still finds no flag (cli.py lines :57, :671, :677, :680).
- gap-11 L1274 (premise): gap-11 premise, last sentence of the pin paragraph: '#771 (S-60) ... have the state and revision their rows record' is false for #771 at pin 2 (three new comments, updated_at 2026-12-01T07:23:49Z, Status Spec); #799, PR #683 and PR #711 are not re-compared here.
- gap-11 L1276 (premise / G11.c2): gap-11 premise, bullet G11.c2 (Grep record): the contract grep has four lines at pin 2 (:24, :93, :96, :349) and the other folders still 0; keep 'built, not wired' only if the later task reads :349 as no post-merge trigger.
- gap-11 L1276 (premise / G11.c2): gap-11 premise, bullet G11.c2: the sentence 'neither names closeout, worktrees or a merge' is false for closeout at pin 2 (WORKER-CONTRACT.md:349); merge and worktrees are still absent.
- gap-11 L1276 (premise / G11.c2): gap-11 premise, bullet G11.c2 (the sentence about #771's text 'holds at the baseline'): keep it as baseline-dated and add that it does not hold at pin 2.
- gap-11 L1279 (premise): gap-11 premise, the 'Enrichment leads re-read' bullet: the 'only mention' is a baseline reading; add that the contract has four closeout lines at pin 2.
- gap-11 L1286 (coverage): gap-11 coverage paragraph: 'no answer in its two comments' no longer matches; re-read #771's comments (7301775446, 7301775856, 7304005301) and the bodies of PRs #978 and #987 before the verdict, state and 'open question' wording of this entry are kept.
- gap-11 L1290 (coverage table / G11.c1): gap-11 coverage table, row G11.c1 ('why'): re-read #771's comments (7301775446, 7301775856, 7304005301) and the bodies of PRs #978 and #987 before the verdict, state and 'open question' wording of this entry are kept.
- gap-11 L1291 (coverage table / G11.c2): gap-11 coverage table, row G11.c2 ('why'): re-read #771's comments (7301775446, 7301775856, 7304005301) and the bodies of PRs #978 and #987 before the verdict, state and 'open question' wording of this entry are kept.
- gap-11 L1292 (coverage table / G11.c3): gap-11 coverage table, row G11.c3 ('why'): re-read #771's comments (7301775446, 7301775856, 7304005301) and the bodies of PRs #978 and #987 before the verdict, state and 'open question' wording of this entry are kept.
- gap-11 L1302 (coverage / search record): gap-11 'Search before the verdict', bullet 'Board fields read 2026-11-29T05:52Z': keep as dated and add #771 Status Spec, Pipeline Full Submit at 2026-12-01T08:35:12Z.
- gap-11 L1309 (cover items / #771 (S-60; story S-28, `E1-ryan.md:212-225` in S-27)): gap-11 cover items, row '#771 (S-60 ...)': board field (Status Spec, Pipeline Full Submit), updatedAt 2026-12-01T07:23:49Z, comments 5, 'no pull request' replaced by PRs #978 and #987 (design only); re-read #771's comments (7301775446, 7301775856, 7304005301) and the bodies of PRs #978 and #987 before the verdict, state and 'open question' wording of this entry are kept.
- gap-11 L1323 (state): gap-11 state: replace 'Backlog, no answer to its three questions' by the pin 2 reading (Status Spec; owner's answers applied by PR #987, text not read); re-read #771's comments (7301775446, 7301775856, 7304005301) and the bodies of PRs #978 and #987 before the verdict, state and 'open question' wording of this entry are kept.
- gap-11 L1326 (remaining): gap-11 remaining, first bullet: say whether question 1 is answered after reading PR #987 and #771's new comments; until then mark the sentence UNVERIFIED at pin 2.
- gap-11 L1328 (remaining): gap-11 remaining, third bullet: say whether question 2 is answered after reading PR #987 and the new comments; keep 'flag is not built' (no --plan flag at pin 2).
- gap-11 L1329 (remaining): gap-11 remaining, fourth bullet (K-5): read PR #987's design text before keeping 'not decided by any source of rank one or two'.
- gap-11 L1332 (remaining): gap-11 remaining: re-read #771's comments and PR #987 and say where the owner's answers are written; re-read #771's comments (7301775446, 7301775856, 7304005301) and the bodies of PRs #978 and #987 before the verdict, state and 'open question' wording of this entry are kept.
- gap-11 L1357 (owner decision): gap-11 re-check when: record that the #771 triggers (pull requests #978, #987; owner's answers applied) and the contract-duties trigger fired at pin 2.
- gap-11 L1357 (owner decision): gap-11 re-check when, closing sentence: add the pin 2 rewrites (PR #968, #977, #988) and that the Closeout bullet (:349) names /sc:closeout without a post-merge trigger.
- gap-12 L1374 (claims / G12.c1 (sub-claim)): gap-12 claims G12.c1 and its coverage row: read the answer of comment 7301654958 into this entry (restart of an exited worker on Orca's positive stall proof allowed; budget and the wording of line 303 not stated).
- gap-12 L1375 (claims / G12.c2 (sub-claim)): gap-12 claims G12.c2 and its coverage row: read the answer of comment 7301654958 into this entry (restart of an exited worker on Orca's positive stall proof allowed; budget and the wording of line 303 not stated); K-1 text stays.
- gap-12 L1378 (coverage): gap-12 coverage paragraph: '#774's story text still waits for Ryan's answer' is stale (answer of 2026-12-01T05:19:42Z, in part); re-judge the K-1 cap with that answer and keep 'nothing is done' (no pull request).
- gap-12 L1382 (coverage table / G12.c1): gap-12 coverage table, row G12.c1 ('why'): replace 'the question is open' by the 2026-12-01 answer (restart on Orca's positive stall proof; budget and line 303 wording not stated); keep 'not done'.
- gap-12 L1383 (coverage table / G12.c2): gap-12 coverage table, row G12.c2 ('why'): say the rule is now chosen in part (2026-12-01) and the contract lines are not yet edited.
- gap-12 L1387 (coverage / decided cover): gap-12 coverage, 'decided cover: #774': say that Ryan's answer of 2026-12-01 backs the story's proposed answer (restart on Orca's proof of exit) and leaves the budget open; the verdict word stays the later task's.
- gap-12 L1394 (coverage / search record): gap-12 'Search before the verdict', bullet 'Board fields read 2026-11-29T06:03Z': keep as dated and add #774 Status Plan, Pipeline Full Submit at 2026-12-01T08:35:12Z.
- gap-12 L1401 (cover items / #774 part B (S-58; story S-30; `E1-ryan.md:377-391`, S-27)): gap-12 cover items, row '#774 part B (S-58 ...)': board field (Status Plan, Pipeline Full Submit), updatedAt 2026-12-01T05:19:53Z, 3 comments, and replace 'No answer in either comment' by the answers of comment 7301654958; state stays `planned-scheduled` (nothing built).
- gap-12 L1402 (cover items / `E1-ryan.md:388` (S-27)): gap-12 cover items, row 'E1-ryan.md:388 (S-27)': say the owner has answered question 2 in the same direction (2026-12-01); the later task decides whether that makes the row `decided`.
- gap-12 L1407 (cover items / #950 (S-248), filed after the baseline): gap-12 cover items, row '#950 (S-248)': 5 comments, updatedAt 2026-12-01T07:23:56Z, PR #981 merged, and replace 'whether it touches the L4 row or the Never line is UNVERIFIED' by the PR #965 read (the S13 row at :149 and the sweep sentence at :323, and its tests; not the L4 row or the Never line).
- gap-12 L1417 (state): gap-12 state: replace 'Backlog, no answer from Ryan' by 'Status Plan, answered in part on 2026-12-01 (restart on Orca's positive stall proof)'; keep 'start waits for #772'.
- gap-12 L1417 (state): gap-12 state, last sentences: add that pin 2 adds PRs #965, #966, #968, #977, #988 to the contract's change list and that none of their text grants a restart.
- gap-12 L1420 (remaining): gap-12 remaining, first bullet: say #774's owner answered on 2026-12-01 and the contract is not yet edited.
- gap-12 L1423 (remaining): gap-12 remaining, fourth bullet: replace 'is open' by the 2026-12-01 answer (kept, with a one-line note on rows R9, R17, R19, R25).
- gap-12 L1426 (remaining): gap-12 remaining, UNVERIFIED bullet: drop the fourth-question item (answered 2026-12-01).
- gap-12 L1426 (remaining): gap-12 remaining, UNVERIFIED bullet: replace the PR #965 item by the read (the S13 row at :149, the sweep sentence at :323 and the tests at :223-235 and :1286-1413; not the L4 row or the Never line); the same fix applies to the 're-check when' item and the #950 row.
- gap-12 L1431 (story mapping): gap-12 story mapping, #774 bullet: add that Ryan answered question 2 on 2026-12-01 and that 'This part needs Ryan's answer at the start of the story' is now answered in part; the verdict word is re-judged later.
- gap-12 L1436 (conflicts): gap-12 conflicts: add the 2026-12-01 answer of the answer owner; the cap statement stays until the contract text is edited, and the later task decides the rank effect.
- gap-12 L1441 (owner decision): gap-12 owner decision S12, question paragraph: add that Ryan answered on 2026-12-01 (rule), leaving the budget and the line 303 wording; slot S12's 'Answer: none' line is for the later task to re-judge (it is written after G2).
- gap-12 L1444 (owner decision): gap-12 owner decision S12, option 2: mark it as not chosen by the 2026-12-01 answer (kept as an option in the record).
- gap-12 L1446 (owner decision): gap-12 owner decision S12, 'Backlog record' option: record the answer 'kept, with a one-line note' (2026-12-01).
- gap-12 L1447 (owner decision): gap-12 owner decision S12, recommendation: replace 'still waits for Ryan's answer' by 'Ryan answered on 2026-12-01; the budget and the line 303 wording are open'.
- gap-12 L1451 (owner decision): gap-12 re-check when: record that the #774 part B trigger fired on 2026-12-01 (comment 7301654958); #716 item 3 is not shown answered.
- gap-12 L1451 (owner decision): gap-12 re-check when: drop PR #965 from the trigger list and record the read.
- gap-13 L1495 (coverage / search record): gap-13 'Search before the verdict', bullet 'Board fields read 2026-11-29T06:17Z': keep as dated and add #816 (Status Spec, Pipeline Full) and #774 (Status Plan, Pipeline Full Submit) at 2026-12-01T08:35:12Z.
- gap-13 L1504 (cover items / #774 item A.8 (S-58; story S-30; `E1-ryan.md:377-391`, S-27)): gap-13 cover items, row '#774 item A.8 (S-58 ...)': board field (Status Plan, Pipeline Full Submit), updatedAt 2026-12-01T05:19:53Z, 'both comments' to three, and add the 2026-12-01 answer on question 3 (docs-only change set for part A); state stays `planned-scheduled`.
- gap-13 L1507 (cover items / #816 W8 (S-125; story S-33)): gap-13 cover items, row '#816 W8 (S-125 ...)': board field (Status Spec, Pipeline Full), updatedAt 2026-12-01T05:28:00Z and 4 comments; role 'neighbour' unchanged unless the accuracy-check comment (not read) changes the W8 text.

#### Counts

| gap | rows | of them sub-claim rows | changed |
|---|---|---|---|
| gap-7 | 18 | 2 | 3 |
| gap-8 | 19 | 3 | 2 |
| gap-9 | 35 | 2 | 9 |
| gap-10 | 71 | 3 | 15 |
| gap-11 | 53 | 3 | 23 |
| gap-12 | 48 | 2 | 24 |
| gap-13 | 37 | 4 | 3 |
| total | 281 | 19 | 79 |

#### Not decided or UNVERIFIED in this pass

- The text of the new comments on #771 (7301775446 accuracy check, 7301775856 claim, 7304005301 closeout), #816 (7301798993, 7301799417) and #818 (7305161621, 7305162098) was not read beyond the first words Part 2 quotes; rows that depend on it say so. Where the owner's answers to #771 are written (PR #987 says they were applied to the design) was not read: gap-11 rows L1286, L1290-L1292, L1323, L1326, L1328, L1329, L1332 are `changed` for that reason, and the verdict words they carry are for the later task.
- The `manual by design` map grep of gap 7 (L918, L919) was not re-run at pin 2; the bodies of #772, #771 and #816 were not re-read (only comments, events and fields in Part 2).
- The word `changed` on a row about a board field (L1037, L1047, L1122, L1130, L1213, L1219, L1228, L1302, L1309, L1394, L1401, L1495, L1504, L1507) means the dated reading of 2026-11-29 differs from Part 2 now; the older reading stays true as dated.
- No `gh` call was made in this pass; every GitHub fact is read from Part 2 of `evidence-moved.md`.

#### New sources without a register row

The register has no row whose number column is one of these (awk over the table rows of the draft at the write time); each is a pull request of `IronbellyOrg/IronClaude`, merged into `integration` (Part 2 section 1b, `merged` true, state closed).

| kind | repo | number | merge SHA and date (Part 2, evidence-moved.md:2028-2045) | why a later task will cite it |
|---|---|---|---|---|
| pull request | IronClaude | #965 | 358341a7af219a9b892eaa2d6e4e9b29c85ef892, 2026-12-01T04:01:14Z (evidence-moved.md:2029) | gap-12: it added the S13 row (WORKER-CONTRACT.md:149), changed the sweep sentence (WORKER-CONTRACT.md:323) and added tests (tests/skills/test_worker_contract.py:223-235 and :1286-1413), and settles the UNVERIFIED question whether it touches the L4 row or the Never line |
| pull request | IronClaude | #966 | 2eba2d81fabbfcc8e437470500e4b21cbb446237, 2026-12-01T04:01:56Z (evidence-moved.md:2041) | gap-12: it wrote the worker-settings bullet (WORKER-CONTRACT.md:333) when the contract change list is updated |
| pull request | IronClaude | #967 | 7581984374cfdb926e0b6578f1f0a51a95da2150, 2026-12-01T06:42:41Z (evidence-moved.md:2039) | gap-11: it changed commands/issue.md and SKILL.md (create-mode related-issue check), part of the "changed in 12 places" correction |
| pull request | IronClaude | #968 | 54c4440c3ca0e366cc80448e38c91cb04aae0d74, 2026-12-01T07:18:11Z (evidence-moved.md:2028) | gap-7, gap-9, gap-10, gap-11, gap-12: the handoff record, the Handoff duty, the `level` slot of the brief, the guard pattern, the claim without launch |
| pull request | IronClaude | #977 | ded6fe01fd5de5428050bfabcfb63471c6a0cf88, 2026-12-01T06:47:31Z (evidence-moved.md:2031) | gap-7, gap-11, gap-12: the Run rule (WORKER-CONTRACT.md:86-99) and the closeout mentions at :93 and :96 (its body says "No code change is applied here"; its file list shows the contract and its test changed, evidence-moved.md:2049) |
| pull request | IronClaude | #978 | 4de943f2548fa7e88582ee2957aa4ef9982e88e9, 2026-12-01T06:44:47Z (evidence-moved.md:2033) | gap-11: design for what the coordinator does after a merge (#771); the closeout comment on #771 names it |
| pull request | IronClaude | #981 | 1df36c3c1418f19bb0dc55432ce406b7b54aacc6, 2026-12-01T07:18:32Z (evidence-moved.md:2030) | gap-7, gap-10, gap-12: the log-only worker-stop guard skeleton (hooks.json:190-200) |
| pull request | IronClaude | #987 | 488b1dda8dc1b39c30c3cefa7b7da0814eb8f369, 2026-12-01T08:15:47Z (evidence-moved.md:2044) | gap-11: it applies the owner's answers on closeout, unfinished work and cleanup to the #771 design |
| pull request | IronClaude | #988 | a84c7af6f6fe8a329fb7b73c002e93ccd903abe4, 2026-12-01T07:18:47Z (evidence-moved.md:2032) | gap-7, gap-11, gap-12: the exact closeout Task title in the Run rule (WORKER-CONTRACT.md:96) |
| pull request | IronClaude | #990 | 6cc2e8291258e25d6fce531a72137ee8a7b0002e, 2026-12-01T08:17:03Z (evidence-moved.md:2045) | gap-10: the criteria carry in refs/claim.md, refs/chains.md and launch-prompt.md line 16, which fires the "refs/claim.md line 81" trigger |

Also cited without a row of its own: comment 7301654958 of #774 (2026-12-01T05:19:42Z), which belongs to S-58 (read at 2026-12-01T08:35:23Z to 08:35:24Z, evidence-moved.md:2145-2153); a later task adds it to the S-58 note, not a new row.

Part 3 of the table (pass C3) covers the header, gap-14 to gap-18, simplification, conflicts, story-lines, search-scope, end and summary; its rows, its changed-row list and its list of new sources follow unchanged.

# Pass C3 part file: table rows for gaps 14 to 18 and the shared sections

Task 2 pass C3 of the plan `TASK-WF-revisionRequest2-20261201-080804`. Part file for pass D; it does not change the draft, the register, `evidence-moved.md`, the feed or `draft-hashes.txt`.

- pin 1: `02076ed80ce47ac078d15bfacec47827b6722953`; pin 2: `6cc2e8291258e25d6fce531a72137ee8a7b0002e` (first lines of `moved-cited-paths.md`); baseline `44e877319`.
- Draft line numbers are those of the draft as it stood after Task 1 (the `D1` draft, sha256 begins `687b1e91`, 2406 lines: the two header lines added by Task 1 are included; the old plan's numbering is two lines earlier). In the current draft (2417 lines, after Task 2 added register rows S-255 to S-265) every line after the `register` section is 11 lines later. Sections covered: header, gap-14, gap-15, gap-16, gap-17, gap-18, simplification, conflicts, story-lines, search-scope, end, summary. Not covered: register (pass D), gaps 1 to 13 (workers C1 and C2).
- Scan: `uv run python` script over the draft: every line of the covered sections that holds (a) the full path, a folder tail, the bare file name or the document stem of one of the 25 moved paths, (b) the register ID `S-nn` of one of them as a whole token (`S-18` is not `S-180`; 22 IDs: S-109, S-16, S-17, S-18, S-217, S-216, S-139, S-135, S-93, S-13, S-80, S-04, S-141, S-140, S-218, S-146, S-81, S-82, S-143, S-14, S-92, S-144), (c) `#771`/S-60, `#816`/S-125, `#772`/S-53, `#818`/S-62, `#949`/S-247, `#950`/S-248, `#755`/S-103 or `#774`/S-58 (also the forms `issue N`, `PR N`, `pull request N`, whole number), plus the pull request numbers #965, #966, #967, #968, #977, #978, #981, #987, #988, #990 (no covered line cites one of them by number).
- Matching lines found: header 0, summary 15, gap-14 14, gap-15 35, gap-16 6, gap-17 25, gap-18 46, simplification 4, conflicts 52 (and 1 implicit line, 2094, which says 'the same file, line 303' and names no path), story-lines 0, search-scope 24, end 3. The scan ran once over the draft as it stands (about 08:4xZ; the exact minute was not logged) and the generator of this file re-checked it at 2026-12-01T09:05:18Z: it stops if any matching line has no row. The scan matches names and IDs only, so lines that continue a cite without naming the file (such as 'the same file, line 303') are found by reading: one such line, 2094, got a row.
- Rows in this file: 242 (of which 17 sub-claim rows); `changed`: 24.
- Rule used for `verdict`: for a cited place I ran `git diff -U0 44e877319 <pin 2> -- <path>` and `git diff -U0 <pin 1> <pin 2> -- <path>`, mapped the cited line to its pin 2 number, and read it with `git show <pin 2>:<path>`. A line inside a hunk is `unchanged` when the quoted words still stand (the new text is quoted), `changed` when they do not. A source of Part 2 is `changed` in a row only where the line records a state, board, `updated_at`, comment or answer value that Part 2 now contradicts or supersedes (a dated read record whose newer value is known counts); role statements and quotes of an unedited body are `unchanged`. A bare `cli.py` that means `src/superclaude/cli/issue_watch/cli.py` is not the moved file.
- Bare-name defect check (d): `cli.py` is written `issue_pipeline/cli.py` or `issue_watch/cli.py` below; `SKILL.md` is `sc-issue-protocol/SKILL.md`; `hooks.json` is not cited by any covered line.

## Reads made in this pass (not in `evidence-moved.md`)

| id | what | command (all GET or read-only git) | read time (UTC) |
|---|---|---|---|
| R-A | line maps of every cited baseline and pin 1 line to pin 2, with the pin 2 text | `git diff -U0 <44e877319 or pin 1> 6cc2e8291258e25d6fce531a72137ee8a7b0002e -- <path>` and `git show 6cc2e8291258e25d6fce531a72137ee8a7b0002e:<path>` for 14 of the 25 moved paths (final run; earlier identical runs 08:4xZ) | 2026-12-01T08:55:13Z to 08:55:15Z |
| R-B | pin 2 text checks `[G1]` to `[G16]` (also-implements sentences, claim.md sentence, stale phrases, relaunch tails, grant row sentence, L4 rows, chains rows) | `git show` / `git grep -n` at `6cc2e8291258e25d6fce531a72137ee8a7b0002e` over the named file or `docs src` | 2026-12-01T08:55:27Z (first run 08:5xZ, identical) |
| R-C | six new comments: #816 7301798993 and 7301799417, #818 7305161621 and 7305162098, #771 7301775446 and 7301775856 | `gh api repos/IronbellyOrg/IronClaude/issues/comments/<id>` | 2026-12-01T08:48:21Z to 08:48:24Z; grep of the #816 bodies 2026-12-01T09:01:25Z |
| R-D | bodies of pull requests #987 and #978 | `gh api repos/IronbellyOrg/IronClaude/pulls/<n> --jq .body` | 2026-12-01T08:52:28Z to 08:52:29Z |
| R-E | `git grep` and `git ls-tree` at pin 2 for: the sentence 'ship gate is open' (setup runbook), story file of #949, `S17` count and `issue-watcher-live-test*` files, `excluded` lines of issue_pipeline (6 at pin 1 and pin 2), the baseline line `The coordinator performs every git and GitHub outward action` (WORKER-CONTRACT.md baseline :242), relaunch sentence tails | `git grep -n`, `git grep -c`, `git ls-tree -r --name-only` at `6cc2e8291258e25d6fce531a72137ee8a7b0002e` and `02076ed80ce47ac078d15bfacec47827b6722953` | 2026-12-01T08:52:48Z |

Legend of the R-B checks, all at pin 2 `6cc2e8291258e25d6fce531a72137ee8a7b0002e` (result in brackets): [G1] src/superclaude/commands/issue.md:16 holds '`full` also implements without a commit or a push' (1 line); [G2] src/superclaude/skills/sc-issue-protocol/SKILL.md:17 holds the same words (1 line); [G3] `git grep -n 'stops after implementation'` over refs/claim.md finds only :163; [G4] refs/claim.md:83 holds 'Only the implement stage' (1 line); [G5] `git grep -n -i 'approval label'` over `docs`, core, commands and sc-issue-protocol finds docs/designs/issue-pipeline-fu1.md:32, :49, :137 and docs/designs/issue-watcher.md:21, :43, :997; [G6] 'never run live' (fixed string) over `docs src .dev/releases` finds only docs/designs/issue-watcher.md:3; [G7] WORKER-CONTRACT.md:359 holds "post an issue write without that issue's grant row" (1); [G8] WORKER-CONTRACT.md:359 holds 'relaunch a dead worker by itself (WC-6 and the person decide)' (1); [G9] launch-prompt.md:34 holds 'Make no commit, push no branch and open no pull request' (1); [G10] docs/designs/issue-watcher-status-pipelines.md:19 holds 'plus one local commit of the report on the issue branch' (1); [G11] WORKER-CONTRACT.md:72 holds 'whether a person opened it or a script started it' (1); [G12] the story file of #949 is absent (0 entries); [G13] WORKER-CONTRACT.md:174, :177, :179 are the L4 row, the L5 paragraph and the restart budget; [G14] refs/chains.md:11-16, 6 of 6 lines hold `/sc:implement`; [G15] issue_pipeline/cli.py:496 holds the docstring 'The approval label, the approver ids and the repo' (1); [G16] docs/designs/issue-watcher-setup.md:582 and :707 hold the 'No cron entry is enabled' and 'A passing check sets `enabled`' texts. The `orchestrator-mode.md` grep (docs/user-guide/orchestrator-mode.md:11 'You open it', :19 'The coordinator is a session you opened') and the technical reference :711 'Person-opened' check ran at 2026-12-01T09:03:59Z.

No `gh` call used a form other than `repos/IronbellyOrg/IronClaude/...`; no GitHub write; no `git fetch`; the draft was only read.

#### header

No line of the `header` section (draft lines 3 to 21) matches: the two lines Task 1 added (`second pin: ...`, `branch clayphi/issue-761 moved to origin/integration ...`) name pin 2 and no moved path, no changed source and no `S-nn` of the 25 paths. Scan result: 0 lines; rows: 0.

#### gap-14

Rows: 16; `changed`: 4.

| draft line | claim or field | the draft's assertion (quoted, at most 200 characters) | fact at pin 2 (path:line at pin 2, or the GitHub read with its time) | verdict | evidence-file line |
|---|---|---|---|---|---|
| 1556 | premise, G14.c1 | The hand-off design (S-18, read now) says what the template is to save: line 32 "Content for the template to save at `~/.config/superclaude/issue-watch-defaults.json` (these equal the built-in values, | docs/designs/issue-watcher-zero-setup-coder-handoff.md:32 at pin 2 reads 'Content for the template to save at `~/.config/superclaude/issue-watch-defaults.json` (these equal the built-in values, so a missing file behaves the same; ...' and :40 reads '  "allowed_owners": ["IronbellyOrg"],' (baseline lines 32 and 40 map to the same numbers; the only hunk is the pure addition at pin 2 lines 66-67) | unchanged: cited lines 32 and 40 are outside the only hunk and the quoted text stands | evidence-moved.md:164 (hunk list), :176-177 (new text); own read R-A |
| 1557 | premise, G14.c2 | a fine-grained token (S-18, line 28: "`gh` stayed logged in (`Logged in to github.com account ironbelly`, token scopes `gist`, `project`, `read:org`, `repo`, `workflow`, exit 0)"), so no token limit a | docs/designs/issue-watcher-zero-setup-coder-handoff.md:28 at pin 2 is the same line ('**`gh` login under cron's environment.** Run on 2026-11-20: ... `gh` stayed logged in ...'); the only hunk is the pure addition at pin 2 lines 66-67 | unchanged: cited line 28 is outside the only hunk and the quoted text stands | evidence-moved.md:164 (hunk list), :176-177 (new text); own read R-A |
| 1563 | G14.c1 (sub-claim row) | G14.c1: only IronbellyOrg repositories are watched by default. Live. Evidence above. The default is the built-in ("IronbellyOrg",) (defaults.py:30); on this host no defaults file exists (S-198). | docs/designs/issue-watcher-zero-setup-coder-handoff.md:32 and :40 at pin 2 unchanged (the only hunk is the pure addition at pin 2 lines 66-67); no changed source or #774 in the sub-claim's lines 1556, 1563, 1570 | unchanged (cites a moved path at premise line 1556 only): S-18 lines 32 and 40 outside the only hunk | evidence-moved.md:164 (hunk list), :176-177 (new text); own read R-A |
| 1564 | G14.c2 (sub-claim row) | G14.c2: IronbellyGroup repositories are skipped unless the defaults file adds that owner. Live. Evidence above. The key allowed_owners exists and is tested; ... | docs/designs/issue-watcher-zero-setup-coder-handoff.md:28 at pin 2 unchanged; no changed source or #774 in lines 1557, 1564, 1571 | unchanged (cites a moved path at premise line 1557 only): S-18 line 28 outside the only hunk | evidence-moved.md:164 (hunk list), :176-177 (new text); own read R-A |
| 1566 | coverage | not an owner list), #816 W8 (an alert), IronFlow#2 (a different coordinator) and Clay's comment on #717 (`raised, not owned`, O-7 default) add no coverage. A `partly` would need one of them to close a | comment 7301799417 of #816 (claim summary, own read R-C, 2026-12-01T08:48:21Z) repeats 'Make `issue-watch status` read the audit log and exit non-zero after three cycles in a row that end with exit 3, 4, 5, 6 or 7', so the role stands | unchanged: role only (neighbour; an alert after three bad cycles); no state value in the line | evidence-moved.md:2099; own read R-C |
| 1573 | coverage (decided cover display) | to 15; #816's own text (body and both comments re-read in full now, S-125) is "What to build: make `issue-watch status` read the audit log and exit non-zero after three consecutive cycles that end wit | #816 at 2026-12-01T08:34:24Z (Part 2): open, updated_at 2026-12-01T05:28:00Z, 4 comments; two new comments by ironbelly (accuracy check, claim summary), board now Status Spec, Iteration 3, Pipeline Full, no size; the claim summary still reads 'exit non-zero after three cycles in a row' (own read R-C) | changed: the line records that #816 was re-read with 'both comments'; #816 now has 4 comments, updated_at 2026-12-01T05:28:00Z, board Status Spec; role (neighbour) and the quoted 'What to build' sentence stand. Correct: gap-14 `decided cover` #816 paragraph, add the pin 2 read (four comments: 7301798993 accuracy check out_of_date, 7301799417 claim summary; updated_at 2026-12-01T05:28:00Z) beside 'both comments' | evidence-moved.md:2069, :2099; own read R-C |
| 1574 | coverage (decided cover display) | decided cover: Clay's comment on #717 (761.md:47 and 761.md:48, "IronClaude#717 (Leandro, Later): Gap 13 to 15: Iteration 3 #816 (W8) and Clay's comment on #717 \| The #761 coverage document cites Iter | no change: #717 is not one of the changed sources (Part 2 table, evidence-moved.md:2057-2084 has no #717 row); #816 appears only inside the quoted story line | unchanged: the line quotes story lines 47 and 48 and Clay's comment on #717; no moved path, no state value of a changed source | evidence-moved.md:2057-2084 |
| 1577 | coverage (search block) | (body and comment), #816 (body and two comments), IronFlow#2 (body in full; the first spec comment to the end of its section 3, line 166 of the saved read; the rest of both spec comments by matching l | #816: 4 comments, updated_at 2026-12-01T05:28:00Z (Part 2); #774: open, updated_at 2026-12-01T05:19:53Z, 3 comments, unchanged since S-58's last read; #772 and #755 are title-only here | changed: '#816 (body and two comments)' was the read of 2026-11-29; #816 now has four comments. Correct: gap-14 search block, the 'Read in full for this entry' sentence, add that #816 has four comments at 2026-12-01T08:34:24Z (the two new ones are an accuracy check and a claim summary). #774, #772 and #755 appear only as titles in the keyword filter (no state value) | evidence-moved.md:2069, :2072, :2099 |
| 1579 | coverage (search block) | 816, 702, 839 and 838: a story file exists for #816 (S-33), #702 and #838, and none for #815, #717, #655 and #839. | Part 2 records no change of any story file; the line cites no moved path | unchanged: a Glob of story files; names #816 only as holder of story S-33; no state value | evidence-moved.md:2057-2084 |
| 1586 | coverage (search block) | assignee, no milestone; #816 Iteration 3, Backlog, no size, assignee ironbelly, milestone rel-7.0.0; #717 Backlog, no Iteration, size XL, no assignee; #702 Iteration 3, Backlog, size M, assignee ironb | #816 board item at 2026-12-01T08:35:04Z to 08:35:12Z: Status Spec, Iteration 3, Pipeline Full, no size (Part 2 section 2a); the other board fields named in the line (#815, #717, #702, #761) are not changed sources | changed: '#816 Iteration 3, Backlog, no size' is the board read of 2026-11-29T06:34Z; the board now holds Status Spec. Correct: gap-14 search block board-fields line, add the pin 2 board read (Status Spec, Iteration 3, Pipeline Full, no size, assignee ironbelly) | evidence-moved.md:2099, :2120-2127 |
| 1597 | cover items | \| #816 W8 (S-125; story S-33) \| neighbour for gap 14 (named by the story) \| Iteration 3, Status Backlog, no size, assignee ironbelly, milestone rel-7.0.0; OPEN; updatedAt 2026-11-28T16:33:23Z; E1 lane | #816 at 2026-12-01T08:34:24Z and board 08:35:12Z (Part 2): open, updated_at 2026-12-01T05:28:00Z, 4 comments, Status Spec, Iteration 3, Pipeline Full, no size | changed: the row's state cell ('Iteration 3, Status Backlog, no size ...; OPEN; updatedAt 2026-11-28T16:33:23Z; body and both comments') is superseded: Status Spec, Pipeline Full, updated_at 2026-12-01T05:28:00Z, 4 comments. Role (neighbour) and lane E1-L2 are unchanged. Correct: gap-14 cover items, #816 row, add the pin 2 values beside the dated ones | evidence-moved.md:2069, :2099 |
| 1605 | state | lists it "Later") and #816 W8 (`planned-scheduled`: Iteration 3, "Start when: now."), and neither touches the owner list. Is any cover on the Iteration 3 board with an Iteration 3 story or owner decis | #816 board item still Iteration 3 (Status now Spec instead of Backlog): evidence-moved.md:2099; E1-ryan.md is not a moved path | unchanged: the state word `planned-scheduled` rests on Iteration 3 and 'Start when: now.'; #816 is still on Iteration 3; the line gives no Status value | evidence-moved.md:2099 |
| 1614 | story mapping | - #816 (761.md:47): `does not cover` (for gap 14). Limiting sentences: "What to build: make `issue-watch status` read the audit log and exit non-zero after three consecutive cycles that end with exit | comment 7301799417 repeats the W8 sentence 'exit non-zero after three cycles in a row that end with exit 3, 4, 5, 6 or 7' (own read R-C); nothing about owners | unchanged: quotes of #816's body and of E1-ryan.md:122; the body is not reported as edited (Part 2 lists new comments and board events only) | evidence-moved.md:2099; own read R-C |
| 1615 | story mapping | and, in the story, "cites Iteration 3 #816 (W8) and Clay's comment on #717 for gap 15" (761.md:48). | no change: the quoted story line is not a moved path; #816 role as owner of the alert is unchanged | unchanged: quote of story line 48; no state value | evidence-moved.md:2099 |
| 1621 | conflicts | the hand-off design (S-18, line 32) says what it is to hold; at the Coder pin no path or `startup.sh` line writes it (S-199). The design itself says "so a missing file behaves the same", so the built- | docs/designs/issue-watcher-zero-setup-coder-handoff.md:32 at pin 2 is the same line ('Content for the template to save at `~/.config/superclaude/issue-watch-defaults.json` ...') | unchanged: cited line 32 outside the only hunk | evidence-moved.md:164 (hunk list), :176-177 (new text); own read R-A |
| 1631 | owner decision | design says to save (S-18, lines 32 to 40); whether his 24 Nov call stands (O-4). | docs/designs/issue-watcher-zero-setup-coder-handoff.md:32 to :40 at pin 2 are the same lines (:40 reads '  "allowed_owners": ["IronbellyOrg"],') | unchanged: cited lines 32 to 40 outside the only hunk | evidence-moved.md:164 (hunk list), :176-177 (new text); own read R-A |

#### gap-15

Rows: 39; `changed`: 4.

| draft line | claim or field | the draft's assertion (quoted, at most 200 characters) | fact at pin 2 (path:line at pin 2, or the GitHub read with its time) | verdict | evidence-file line |
|---|---|---|---|---|---|
| 1644 | premise, G15.c1 | and not read", and `status_command` (`cli.py:179` to `:197`, S-10) prints what that function returns from `dispatch.json`. Nothing goes to GitHub: `issue-watcher.md:958` (S-15) "Only two modules may w | src/superclaude/cli/issue_watch/cli.py is not in the list of 25 moved paths (moved-cited-paths.md:24 lists only src/superclaude/cli/issue_pipeline/cli.py); the PRs #944 and #946 text of the line is at pin 1 | unchanged: the only match is the bare name `cli.py`, which here means src/superclaude/cli/issue_watch/cli.py (S-10), not the moved issue_pipeline/cli.py | none: not a moved path (moved-cited-paths.md:24) |
| 1645 | premise, G15.c2 | makes it a hand duty (`issue-watcher-setup.md:565`, S-16): "**Remove the trigger label from issues that are claimed** (risk R3). The watcher reads at most 100 open trigger-labelled issues assigned to | docs/designs/issue-watcher-setup.md:565 at pin 2 reads '- **Remove the trigger label from issues that are claimed** (risk R3). The watcher reads at most 100 open trigger-labelled issues assigned to its login ...' and :575 reads 'gh issue edit 42 --repo IronbellyOrg/IronClaude --remove-label issue-watch:trigger' (same numbers; R-A) | unchanged: cited lines 565 and 575 are before the only hunk and the quoted text stands | evidence-moved.md:118 (hunk list); own read R-A |
| 1646 | premise, G15.c3 | that is not chosen: `issue-watcher-setup.md:558` "- The alert sink is follow-up FU-4 and has not been chosen. FU-4 also proposes an alert after three bad cycles in a row, meaning exit 3, 4, 5, 6 or 7. | docs/designs/issue-watcher-setup.md:558 at pin 2 reads '- The alert sink is follow-up FU-4 and has not been chosen. FU-4 also proposes an alert after three bad cycles in a row ...' and :377 reads '\| 0 \| warning \| `discovery_count` \| 80 or more trigger-labelled issues were found; at 100 the exit is 4 \|' (same numbers; R-A). #816's comment 7301798993 item 2 says 'still true; section number now drifts' for :558 (own read R-C) | unchanged: cited lines 558 and 377 are before the only hunk and the quoted text stands | evidence-moved.md:118 (hunk list); own read R-A |
| 1651 | G15.c1 (sub-claim row) | G15.c1: skipped or queued issues show only in a local log. Live. Evidence above. Decision lines go to audit.jsonl; status does not read it; nothing is written to GitHub; a queued issue may leave no li | no moved path and no changed-source value in lines 1644, 1651, 1660 other than the #816 role words, which stand | unchanged (no such citation): premise bullet 1644 names only `cli.py:179 to :197`, which is issue_watch/cli.py (S-10), not the moved file; #816 as cover appears in lines 1656, 1660, 1665 (rows below) | none: no moved path in the sub-claim's own lines (moved-cited-paths.md:24 lists only issue_pipeline/cli.py) |
| 1652 | G15.c2 (sub-claim row) | G15.c2: claimed issues keep the trigger label and nothing removes it. Live. Evidence above, from the two Greps and the live label list. | docs/designs/issue-watcher-setup.md:565, 575 at pin 2: same line numbers and same text (the file's only hunk between the pins is the pure addition at pin 2 lines 715-716, after every cited line) | unchanged: cites issue-watcher-setup.md lines 565 and 575 (S-16), outside the only hunk (pin 2 lines 715-716) | evidence-moved.md:118 (hunk list); own read R-A |
| 1653 | claims, G15.c3 | warning from 80 exist; #816 alerts on the stop after three such cycles. | #816's claim summary (comment 7301799417, own read R-C): 'Make `issue-watch status` read the audit log and exit non-zero after three cycles in a row that end with exit 3, 4, 5, 6 or 7 ... None of it is built yet' | unchanged: role statement only (#816 alerts after three bad cycles) | evidence-moved.md:2099; own read R-C |
| 1653 | G15.c3 (sub-claim row) | G15.c3: at 100 labelled issues the watcher stops entirely. Live (open and assigned issues, per repository). The stop and a warning from 80 exist; #816 alerts on the stop after three such cycles. | docs/designs/issue-watcher-setup.md:377, 558 at pin 2: same line numbers and same text (the file's only hunk between the pins is the pure addition at pin 2 lines 715-716, after every cited line); #816 is still the owner of the alert (own read R-C) | unchanged: cites issue-watcher-setup.md lines 558 and 377 (S-16), outside the only hunk; #816's role stands | evidence-moved.md:118 (hunk list); own read R-A; evidence-moved.md:2099 |
| 1654 | G15.c4 (sub-claim row) | G15.c4: the first-run retry is covered by #751. `premise stale`: #751 is closed and PR #759 delivered the retry. Not a live sub-claim. | no line of the sub-claim (1647, 1654, 1663) cites a moved path, a changed source or #774 | unchanged (no such citation) | none: no match |
| 1656 | coverage | `partly`. Reasons: (c1) #816 (OPEN, Iteration 3, story S-33) plans an audit-log reader and an alert, and the Iteration 3 text answers "yes" to skipped issues, but its own "Done when" tests only exit 3 | #816 at 2026-12-01T08:34:24Z: open, board Iteration 3 (Status Spec); accuracy check item 1 (comment 7301798993, own read R-C): 'W8 ... still true (not built); the exit-code set still matches' | unchanged: the line gives #816 as OPEN, Iteration 3, with a story, and reasons from its 'Done when'; all three still hold | evidence-moved.md:2069, :2099; own read R-C |
| 1660 | coverage table, G15.c1 | \| G15.c1 \| yes \| #816 (audit-log reader and alert; story S-33; E1 text "yes" to skipped issues); #775 option (b) for one skip reason \| `planned-scheduled` (#816); `planned-unscheduled` (#775) \| `partl | #816 still Iteration 3 (evidence-moved.md:2099); the row cites src/superclaude/cli/issue_watch/audit.py:86 to :90 (not a moved path) | unchanged: coverage-table row; state word `planned-scheduled` (#816) holds, no Status value in the row | evidence-moved.md:2099 |
| 1661 | coverage table, G15.c2 | the runbook hand duty (`issue-watcher-setup.md:565`) is a workaround, not cover; Clay's question (#717) is unanswered \| | docs/designs/issue-watcher-setup.md:565 at pin 2: same line, same text (the hand duty to remove the trigger label) | unchanged: cited line 565 before the only hunk | evidence-moved.md:118 (hunk list); own read R-A |
| 1662 | coverage table, G15.c3 | \| G15.c3 \| yes \| #816 (alert after three exit-4 cycles) \| `planned-scheduled` \| `partly` \| the stop is visible only after three cycles and only if the alert is built and wired; the stop, its cause (la | #816 still Iteration 3 (evidence-moved.md:2099) | unchanged: coverage-table row; state word `planned-scheduled` holds | evidence-moved.md:2099 |
| 1665 | coverage (decided cover display) | #816's own text (body and both comments re-read in full now, S-125) is "What to build: make `issue-watch status` read the audit log and exit non-zero after three consecutive cycles that end with exit | #816 at 2026-12-01T08:34:24Z: 4 comments, updated_at 2026-12-01T05:28:00Z; a case-insensitive grep of the saved bodies of comments 7301798993 and 7301799417 for 'skip', 'label' and 'truncat' (2026-12-01T09:01:25Z, two files, no limit) finds three lines: 'list truncated: no' (the PR list), 'skips the check if mountinfo is unreadable' (W14 row) and 'ClickUp: skipped (no_token)' (the claim run); none is about skipped issues, the 80 warning or removing the trigger label (own read R-C) | changed: the line records '#816's own text (body and both comments re-read in full now)'; #816 now has four comments. Role (owner for G15.c3 and part of G15.c1), the quoted 'What to build' / 'Done when' and the E1 text stand. Correct: gap-15 `decided cover` #816 paragraph, add the pin 2 read (four comments; the two new ones, 7301798993 and 7301799417, say nothing about skipped issues or the label, grep of 2026-12-01T09:01:25Z) | evidence-moved.md:2069, :2099; own read R-C |
| 1666 | coverage (decided cover display) | and not merged (S-26). Clay's question (a) and (b) is what #816 now holds under E1 (`yes to both`); his label question has no answer anywhere I read. Nothing new is filed (the Decided block, 761.md:23 | #816's claim summary does not restate the E1 decision; the E1 file is not a moved path; no contrary read | unchanged: statement of the E1 decision ('yes to both') and of Clay's question; no state value of #816 | evidence-moved.md:2099 |
| 1669 | coverage (search block) | in full for this entry: #816 (body and 2 comments), #775 (body and 2 comments), #815 (body and 1 comment), #751 (body and 4 comments), #717 (its 3 comments), #814 (title and its one comment). Read in | #816: 4 comments (Part 2); #755: 7 comments, board Status Debug, Iteration 3 (Part 2) but the line cites it only for 'no line about label removal, skipped issues or the stop at 100' (matching lines read 2026-11-29), which is unaffected | changed: '#816 (body and 2 comments)' was read on 2026-11-29; #816 now has four comments. Correct: gap-15 search block 'Read in full for this entry': add the four-comment state. '#755' appears in the line only as a matching-lines read (no state value) | evidence-moved.md:2069, :2084, :2099 |
| 1671 | coverage (search block) | 815, 751, 717 and 814: a story file exists for #816 (S-33) only; none for the other six. | no change: story files are not moved paths | unchanged: Glob of story files; no state value | evidence-moved.md:2057-2084 |
| 1678 | coverage | 2026-11-29T06:00Z, #949 (S-247) and #963 (title read: `/sc:issue --create` checks existing issues for duplicates before posting); the six matches updated after 2026-11-29T06:44Z are #923, #899, #949, | #949 created 2026-11-30 (Part 2 row S-247 recorded updated_at 2026-11-30T19:03:53Z, now 2026-12-01T07:23:53Z): the creation fact and the title are unchanged | unchanged: a dated search re-run (2026-12-01T04:57Z) listing #949 among issues created after 2026-11-29T06:00Z; no state value of #949 | evidence-moved.md:2082 |
| 1681 | coverage (search block) | (I-03 command): #816 Iteration 3, Status Backlog, no size, assignee ironbelly, milestone rel-7.0.0; #717 Backlog, no Iteration, size XL, no assignee; #775 Backlog, no Iteration, size M, no assignee; # | #816 board item at 2026-12-01T08:35:04Z to 08:35:12Z: Status Spec, Iteration 3, Pipeline Full, no size, assignee ironbelly (Part 2 section 2a) | changed: board fields of #816 'Iteration 3, Status Backlog, no size' read 2026-11-29T06:44Z; now Status Spec, Pipeline Full. Correct: gap-15 search block board-fields line, add the pin 2 board read | evidence-moved.md:2099, :2120-2127 |
| 1682 | coverage (search block) | 13 to 15: Iteration 3 #816 (W8) and Clay's comment on #717"); support only, no state rests on it. | no change: volatile plan file, not a moved path | unchanged: quote of the Iteration 4 plan card; no state value | evidence-moved.md:2057-2084 |
| 1689 | cover items | \| #816 W8 (S-125; story S-33; E1 text `E1-ryan.md:122`, S-27) \| owner of the alert; partly cover for G15.c1 and G15.c3 \| OPEN; Iteration 3, Status Backlog, no size, assignee ironbelly, milestone rel-7 | #816 at 2026-12-01T08:34:24Z and board 08:35:12Z (Part 2): open, updated_at 2026-12-01T05:28:00Z, 4 comments, Status Spec, Iteration 3, Pipeline Full, no size | changed: row state cell 'OPEN; Iteration 3, Status Backlog, no size, ...; updatedAt 2026-11-28T16:33:23Z' is superseded (Status Spec, Pipeline Full, updated_at 2026-12-01T05:28:00Z, 4 comments); role, lane E1-L2 and 'Start when: now.' unchanged. Correct: gap-15 cover items, #816 row, add the pin 2 values beside the dated ones | evidence-moved.md:2069, :2099 |
| 1690 | cover items | \| #814 (S-202) \| dependant (its remaining work was folded into #816) \| CLOSED, updatedAt 2026-11-25T01:00:52Z \| comment read in full 06:46Z \| "W6's remaining work is the audit-log reader that #816 bui | no change: #814 is not a changed source; #816 role (builds the audit-log reader) stands (own read R-C item 15 of the accuracy check: 'no reader of the audit log exists in the status path') | unchanged: quotes #814's comment about what #816 builds; no #816 state value | evidence-moved.md:2099; own read R-C |
| 1692 | cover items | an operation id". It says of #816: "Would make `status` exit non-zero after three bad cycles. 534's state yields exit 0 every cycle, so it would not flag it. Overlaps a `status` change". Card D2 is `O | no change: #918 is not a changed source | unchanged: quotes #918 about #816's effect on `status`; no #816 state value | evidence-moved.md:2057-2084 |
| 1694 | cover items | findings link, S-188); body W8 repeats #816's text. State as cover: `none` \| | no change | unchanged: role note about #717's body; no state value | evidence-moved.md:2057-2084 |
| 1695 | cover items | \| `docs/designs/issue-watcher-setup.md:336`, `:377`, `:558`, `:565`, `:575` (S-16) \| tracked design text (the hand duty and the alert sink not chosen) \| tracked at baseline \| read 06:43Z \| the operato | docs/designs/issue-watcher-setup.md:336, 377, 558, 565, 575 at pin 2: same line numbers and same text (the file's only hunk between the pins is the pure addition at pin 2 lines 715-716, after every cited line); :336 reads '- **4.** `truncated` means 100 or more open issues carry the trigger label ...' | unchanged: cited lines 336, 377, 558, 565 and 575 are before the only hunk and unchanged | evidence-moved.md:118 (hunk list); own read R-A |
| 1701 | state | `premise stale`). G15.c1 and G15.c3: `planned-scheduled` for the part #816 covers (Iteration 3, a story, "Start when: now.") and `planned-unscheduled` for #775 option (b), with the exit-0 skips outsid | #816 still Iteration 3 (Status Spec now): evidence-moved.md:2099; no Status value in the line | unchanged: state words; #816 stays Iteration 3 with a story and 'Start when: now.' | evidence-moved.md:2099 |
| 1704 | remaining | but the local log: #816 names a reader but its "Done when" tests exit 3 to 7 only, so exit-0 skips (the reasons of `audit.py:66` to `:82`, and at the pin also the five Implement reasons of `src/superc | comment 7301798993 item 15 (own read R-C): 'no reader of the audit log exists in the status path; `audit.AuditLog` is passed to `status_report` but unused' | unchanged: 'Done when' reading; no state value | own read R-C |
| 1705 | remaining | it to the operator (`issue-watcher-setup.md:565`). Whether the label is kept on purpose or removed when a claim finishes is Clay's question on #717, unanswered; a removal needs a writer, and the desig | docs/designs/issue-watcher-setup.md:565 at pin 2: same line numbers and same text (the file's only hunk between the pins is the pure addition at pin 2 lines 715-716, after every cited line) | unchanged: cited line 565 before the only hunk | evidence-moved.md:118 (hunk list); own read R-A |
| 1706 | remaining | - The stop at 100 stays: an alert after three exit-4 cycles (if #816 is done as written and its alert is wired) only reports it; the bound, and the labels that cause it, are not changed by anything I | no change; #816 not built (comment 7301799417: 'None of it is built yet') | unchanged: conditional statement about #816 'if done as written'; no state value | own read R-C |
| 1710 | story mapping | - #816 (761.md:47): `partly`. Limiting sentences: "What to build: make `issue-watch status` read the audit log and exit non-zero after three consecutive cycles that end with exit 3, 4, 5, 6 or 7, and | no change: body not reported as edited; comment 7301799417 repeats the W8 sentence | unchanged: story mapping quotes of #816's body and E1-ryan.md:122 | evidence-moved.md:2099; own read R-C |
| 1711 | story mapping | - #717, Clay's comment (761.md:47 and 761.md:48): `does not cover`; `raised, not owned` under default O-7. Limiting sentence: "Would removing the label when a claim finishes be acceptable, or is the l | no change | unchanged: quote of story line 48 | evidence-moved.md:2099 |
| 1712 | story mapping | not cover`: a token); #814 (`does not cover` by itself: merged into #816). | no change: #814 merged into #816 stays as the claim summary and accuracy check say (comment 7301798993 item 14: 'sub-issue #814 ... was merged into this issue') | unchanged: role note | own read R-C |
| 1716 | conflicts | ... yes to both." Side B: the body of #816 (S-125) "exit non-zero after three consecutive cycles that end with exit 3, 4, 5, 6 or 7" and its "Done when" (exit-0 skips are not in it), #775 (S-40) "The | #816's accuracy check item 1 (own read R-C): 'W8 ... still true (not built); the exit-code set still matches'; no comment of #816 settles whether the alert covers skipped issues | unchanged: quotes of #816's body and 'Done when' as side B; role of #816 as answer owner stands | evidence-moved.md:2099; own read R-C |
| 1719 | owner decision | nobody answered. Who answers: Ryan, the #816 owner (E1 lane for Ryan), for (1) and (2); Clay asked both. The follow-up recorded here is one comment on #816 (not posted by this plan), never a second is | no change: no comment on #816 or #717 answers it (Part 2 lists #816's two new comments, own read R-C shows neither does) | unchanged: slot S15 question; no state value | evidence-moved.md:2099; own read R-C |
| 1720 | owner decision | - Options (there is no option list in #816; these come from Clay's question on #717 and the E1 decision): | no change: comment 7301799417 gives a summary and next step only, no option list | unchanged: statement about #816's text | own read R-C |
| 1721 | owner decision | on a claimed issue and the runbook duty (`issue-watcher-setup.md:565`) stays by hand. | docs/designs/issue-watcher-setup.md:565 at pin 2: same line numbers and same text (the file's only hunk between the pins is the pure addition at pin 2 lines 715-716, after every cited line) | unchanged: cited line 565 before the only hunk | evidence-moved.md:118 (hunk list); own read R-A |
| 1722 | owner decision | - Option 2, widen #816 by a comment: its reader also reports skipped issues with their reasons and the 80 warning, in the place Ryan names (a status line, the ClickUp message or both); the label rul | no change | unchanged: option text | evidence-moved.md:2099 |
| 1724 | owner decision | not an answer): option 2, as a comment on #816. Reason: the Iteration 3 text already says yes to skipped issues, #816 is the owner and is scheduled, and its audit-log reader is the one piece that show | #816 still owner of the alert and on Iteration 3 (Status Spec) | unchanged: recommendation text ('#816 is the owner and is scheduled') | evidence-moved.md:2099 |
| 1725 | owner decision | owner picks option 3, whether the work goes into #816 (a comment) or waits for a later decision. | no change | unchanged: text only | evidence-moved.md:2099 |
| 1728 | re-check when | 1) or answers slot S15; #816 gets a pull request, changes its "Done when" or gets a comment on skipped issues or the label, or `E1-ryan.md:122` changes; #775 gets an option chosen or an Iteration; #91 | #816: 4 comments, no pull request named in Part 2; comment 7301798993 item 12 mentions PRs #851 and #946 as touching the runbook, not a #816 pull request | unchanged: the trigger 'gets a comment on skipped issues or the label' has not fired: #816's two new comments (7301798993, 7301799417) hold no row or word on skipped issues, the 80 warning or the label (grep of 2026-12-01T09:01:25Z, row 1665); no pull request on #816 in Part 2 | evidence-moved.md:2099; own read R-C |

#### gap-16

Rows: 8; `changed`: 1.

| draft line | claim or field | the draft's assertion (quoted, at most 200 characters) | fact at pin 2 (path:line at pin 2, or the GitHub read with its time) | verdict | evidence-file line |
|---|---|---|---|---|---|
| 1743 | premise | `761.md:49` and `:50`). `WORKER-CONTRACT.md:71` (S-04, read now) reads "These bind the coordinator: an Orca coordinator session, whether a person opened it or a script started it." so the question #92 | src/superclaude/core/WORKER-CONTRACT.md:72 at pin 2 reads 'These bind the coordinator: an Orca coordinator session, whether a person opened it or a script started it. It plans, creates Tasks, starts workers, reads their reports ...' (baseline 71 maps to 72 after the one-line addition at pin 2 line 23; R-A, R-B [G11]) | unchanged: cited baseline line 71 is outside every hunk and the quoted text stands (line shifted by one) | evidence-moved.md:568-574 (hunk list); own read R-A |
| 1746 | G16.c1 (sub-claim row) | G16.c1: the Coder restart check counts any connected Claude terminal in the Coordinator worktree as the coordinator. Live (line 65 and lines 121 to 126 at the pin). | no line of the sub-claim (1738, 1746, 1754) cites a moved path, a changed source or #774; the Coder file is outside IronClaude | unchanged (no such citation) | none: no match |
| 1747 | G16.c2 (sub-claim row) | G16.c2: claim tabs live in the same worktree. Live (owner decision of 2026-11-18, generate.py:256, cycle.py:1193, launch.py:159). Whether a finished claim tab stays connected is UNVERIFIED. | PR #968 changed what the claim does at levels worktree and full (it writes a handoff record and ends; the coordinator starts the agent: WORKER-CONTRACT.md:334 at pin 2), but the watcher still launches its claim session into the Coordinator worktree; launch.py, generate.py and cycle.py are not moved paths | unchanged (no such citation in its own lines 1739, 1747, 1755); its coverage reasoning (1750) and cover items (1783) cite #949, rows below | evidence-moved.md:641 (contract text at pin 2) |
| 1750 | coverage | and #13 (sleep), and, filed after the baseline, #949 (S-247: a claim worker that closes after the claim at the levels worktree and full; see the cover items). | #949 open, 3 comments, updated_at 2026-12-01T07:23:53Z (Part 2); the new comment 7304006570 is a closeout for PR #968 (verdict not_done) and keeps #949 a neighbour of gap 16; its remaining list still keeps 'the first agents are cleaned up (no pull request yet)' | unchanged: role only (#949, S-247: a claim worker that closes after the claim at levels worktree and full; neighbour, not cover); no state value in the line | evidence-moved.md:2082, :2102, :2110 |
| 1761 | coverage (search block) | check; S-153) and IronClaude #755 (matching lines: "the standing coordinator session COORD-IronClaude (the Coordinator worktree) created two Orca Runs", about Runs, not terminals; S-103). Title only: | #755 still is about Orca Runs (Part 2 row: 'Coordinator created multiple Orca Runs by default ...', evidence-moved.md:2010); the contract Run rule (WORKER-CONTRACT.md:86-99 at pin 2, PRs #977 and #988) is about Runs too, not terminals | unchanged: a dated matching-lines read of #755 ('about Runs, not terminals'); no state value | evidence-moved.md:2010, :2084, :2104 |
| 1783 | cover items | \| #949 (S-247), filed after the baseline \| neighbour of G16.c1 and G16.c2 (a claim worker that closes after the claim at the levels worktree and full) \| OPEN, assignee ironbelly, label bug; project 2 | #949 at 2026-12-01T08:33:51Z (Part 2): open, updated_at 2026-12-01T07:23:53Z, 3 comments, board Status Backlog, no Iteration, no size; closeout comment 7304006570: 'The issue stays open.'; `git ls-tree 6cc2e8291258e25d6fce531a72137ee8a7b0002e .dev/iterations/iteration-3/stories/949.md` prints nothing (own read R-E, 2026-12-01T08:52:48Z) | changed: the row's state cell ('updatedAt 2026-11-30T19:03:53Z, 2 comments; ... body and both comments read in full 2026-12-01T04:56:10Z') is superseded: updated_at 2026-12-01T07:23:53Z, 3 comments (new: closeout comment 7304006570 for PR #968, verdict not_done, 'delivered in part by PR #968'); board Status Backlog, no Iteration, no size unchanged; 'no story file at the pin' still true at pin 2 (git ls-tree prints nothing, R-E). Role (neighbour) and 'does not cover' unchanged. Correct: gap-16 cover items, #949 row, add the pin 2 values and the closeout comment beside the dated ones | evidence-moved.md:2082, :2102, :2110; own read R-E |
| 1785 | cover items | \| `WORKER-CONTRACT.md:71` (S-04) \| neighbour (contract text) \| tracked at baseline \| re-read 06:56Z \| "These bind the coordinator: an Orca coordinator session, whether a person opened it or a script s | src/superclaude/core/WORKER-CONTRACT.md:72 at pin 2 is the same sentence ('These bind the coordinator: an Orca coordinator session, whether a person opened it or a script started it.') | unchanged: cited baseline line 71 outside every hunk; quoted text stands | evidence-moved.md:568-574 (hunk list); own read R-A |
| 1799 | story mapping | (`does not cover`); #949 (S-247, filed after the baseline; `does not cover`: "The primary coordinator owns the only active work in the worktree; both the claim worker in the Coordinator worktree and i | Part 2 records one new comment on #949 (closeout for PR #968) and no body change; the quoted Expected Behavior item is unchanged | unchanged: role quote only ('The primary coordinator owns the only active work ...'); body of #949 not reported as edited | evidence-moved.md:2082, :2102 |

#### gap-17

Rows: 27; `changed`: 3.

| draft line | claim or field | the draft's assertion (quoted, at most 200 characters) | fact at pin 2 (path:line at pin 2, or the GitHub read with its time) | verdict | evidence-file line |
|---|---|---|---|---|---|
| 1828 | premise | in assignees,` and `cli.py:371`; the #698 accuracy comment (comment id 7239849711, 2026-11-28T13:19:03Z) says "No enforcement found." This matches #698's body: "`assignee_is_host_login` (line 300) is | src/superclaude/cli/issue_pipeline/cli.py at pin 2: baseline 371 -> :603 ('"assignee_is_host_login": status.assignee_is_host_login,'), pin 1 323 -> :500, 324 -> :501, 329 -> :506 ('cycle.validate_approvers(config.approvers_file) - config.approval_excluded_ids,'), 426 -> :603, 521 -> :698, 566 -> :743 ('excluded_ids=config.approval_excluded_ids,') (R-A). The pin 1 'six lines' of `git grep -n excluded` over issue_pipeline are six at pin 2 too (issue_pipeline/claim_status.py:57, :135, issue_pipeline/cli.py:500, :501, :506, :743; R-E) | unchanged: cited lines of src/superclaude/cli/issue_pipeline/cli.py (baseline :371, pin 1 :323, :324, :329, :521, :566, :426) are all after the old line 135, where the file's largest hunk is a pure addition; no cited line is changed | evidence-moved.md:377-380 (hunk list; the largest hunk is a pure addition at old line 135); own read R-A |
| 1831 | premise | `_load_stage_inputs` (`cli.py:318` to `:331`) subtracts it at line 329 and `stage-status` uses it (`cli.py:521`); tests `test_stage_status.py:830` and `:843` (read, not run) (S-253). Not reached at th | src/superclaude/cli/issue_pipeline/cli.py:495 to :508 at pin 2 hold `_load_stage_inputs` (:495 'def _load_stage_inputs(config_path: Path) -> tuple[str, frozenset[int], str]:', :506 the subtraction of `config.approval_excluded_ids`) and :698 the `stage-status` call; issue_watch/cli.py:214 to :224 is not a moved path | unchanged: cited pin 1 lines 318 to 331 and 521 are after the insertion point; text unchanged | evidence-moved.md:377-380 (hunk list; the largest hunk is a pure addition at old line 135); own read R-A |
| 1835 | claims, G17.c1 | the exclusion too (`cli.py:329`, PR #938), the re-arm mover check of PR #946 (S-245) does not (`cycle.py:1053` to `:1057`), and the warning is still the watcher's (`git grep -n approver_is_launch_acco | src/superclaude/cli/issue_pipeline/cli.py:506 at pin 2: 'cycle.validate_approvers(config.approvers_file) - config.approval_excluded_ids,'; `issue_watch/cli.py:224` is the other (unmoved) file | unchanged: cited pin 1 line 329 unchanged in text | evidence-moved.md:377-380 (hunk list; the largest hunk is a pure addition at old line 135); own read R-A |
| 1835 | G17.c1 (sub-claim row) | G17.c1: the approver list lets the account the watcher launches with approve ... at the pin the plan-approval route subtracts the exclusion too (`cli.py:329`, PR #938) ... | src/superclaude/cli/issue_pipeline/cli.py:500, :501, :506, :603, :698, :743 at pin 2 hold the cited pin 1 and baseline texts (R-A); see rows 1828, 1831, 1835, 1838, 1842, 1866, 1867, 1873, 1880, 1884, 1885, 1899, 1900 for each line | unchanged: every cited line of issue_pipeline/cli.py is after the old line 135 and unchanged in text; #818 as a neighbour keeps its role | evidence-moved.md:377-380 (hunk list; the largest hunk is a pure addition at old line 135); own read R-A |
| 1836 | G17.c2 (sub-claim row) | G17.c2: nothing can tell a person from a helper on the same login. Live. | no line of the sub-claim (1830, 1836, 1843) cites a moved path, a changed source or #774 (its owner #722 has no row among the changed sources, evidence-moved.md:2057-2084) | unchanged (no such citation) | none: no match |
| 1838 | coverage | approver set is the approvers file minus `approval_excluded_ids` (`cli.py:329`) (S-253). That does not close c1: the exclusion stays opt-in and empty by default (`cycle.py:111`, the same line at the p | src/superclaude/cli/issue_pipeline/cli.py:506 at pin 2 (same text); #818 is still a neighbour that does not cover (its accuracy check item 4, own read R-C, says its 'second approver refused or flagged' claim now 'conflicts with built behaviour') | unchanged: cited pin 1 line 329 unchanged; '#818' appears in the neighbours sentence as a role (no state value) | evidence-moved.md:377-380 (hunk list; the largest hunk is a pure addition at old line 135); own read R-A; evidence-moved.md:2101 |
| 1842 | coverage table, G17.c1 | PR #938 added it there (`cli.py:329`), but the re-arm mover check of PR #946 does not apply it; #698 accepts the login limit and PR #938's design keeps it (`issue-pipeline-fu1.md:49`); #753 as written | src/superclaude/cli/issue_pipeline/cli.py:506 at pin 2 (same text) | unchanged: cited pin 1 line 329 unchanged; #753 and #818 appear only inside the `why` text | evidence-moved.md:377-380 (hunk list; the largest hunk is a pure addition at old line 135); own read R-A |
| 1850 | coverage (search block) | #837, #825, #823, #819, #818, #776, #775, #773, #753, #722, #702, #698, #534, #362), 3 Coder titles (#544, #432, #413), 1 IronOrca title (#13) and 1 IronFlow title (#4). Titles about this gap: #698, # | no change: #818 title unchanged in Part 2 | unchanged: title-filter list; no state value | evidence-moved.md:2076 |
| 1851 | coverage (search block) | 3, size M, ironbelly; #818 Backlog, Iteration 3, no size, ironbelly; #839 Backlog, no Iteration, no size, no assignee; #900 Backlog, no Iteration, no size, ironbelly; #928 Backlog, no Iteration, no si | #818 board item at 2026-12-01T08:35:04Z to 08:35:12Z: Status Spec, Iteration 3, Pipeline Full Submit, no size (Part 2 section 2a) | changed: board fields of #818 'Backlog, Iteration 3, no size' read 2026-11-29; the board now holds Status Spec, Pipeline Full Submit. Correct: gap-17 search block board-fields line, add the pin 2 board read for #818 | evidence-moved.md:2101, :2120-2127 |
| 1852 | coverage (search block) | 818, 900, 702 and 839: a story file exists for #698 (S-36), #753 (S-35), #818 (S-34) and #702; none for #722, #900 and #839. `E1-ryan.md:178` (S-27) says for #698: "the approver rule follows #753 (eve | no change | unchanged: Glob of story files; no state value | evidence-moved.md:2076 |
| 1854 | coverage | 27, total 27: complete. The 27 include #753, #775, #698, #818, #817, #816, #815, #900, #812, #776, #777, #773, #800, #717, #924, #928, #918, #716 (open) and #814, #813, #811, #810, #809, #655, #331, # | no change: #816 and #818 are listed by title only | unchanged: title list of a dated search; no state value | evidence-moved.md:2069, :2076 |
| 1858 | coverage | `host login`: no line), #772, #761, #718, #716, #669, #289, #655, #571, #392, #687, #354 (title only, none about approvers). New cover found: none. | no change | unchanged: title list; no state value | evidence-moved.md:2073 |
| 1866 | cover items | to `:139`) and `approval_excluded_ids` subtracted (`cli.py:329`) (S-253); `partly` for c1 \| | src/superclaude/cli/issue_pipeline/cli.py:506 at pin 2 (same text) | unchanged: cited pin 1 line 329 unchanged in text | evidence-moved.md:377-380 (hunk list; the largest hunk is a pure addition at old line 135); own read R-A |
| 1867 | cover items | to `:139`), and the subtraction (`cli.py:329`) (S-253); answer 4 stays a later option, not built (`issue-pipeline-fu1.md:64`) \| | src/superclaude/cli/issue_pipeline/cli.py:506 at pin 2 (same text) | unchanged: cited pin 1 line 329 unchanged in text | evidence-moved.md:377-380 (hunk list; the largest hunk is a pure addition at old line 135); own read R-A |
| 1870 | cover items | and it names the warning at `cli.py:214-224` among the things to update "if their meaning changes under the new rule". State as cover: `planned-scheduled` (Iteration 3) for a change that widens the li | not a moved path (moved-cited-paths.md:24) | unchanged: the draft's `cli.py:214-224` is src/superclaude/cli/issue_watch/cli.py (the check-config warning, not a moved path) | none: not a moved path |
| 1871 | cover items | \| #818 (S-62) \| neighbour (K-4 side A): a second approver \| OPEN; board 2: Backlog, Iteration 3, no size, assignee ironbelly; updatedAt 2026-11-28T16:33:25Z; story S-34 \| body and 1 comment in full, i | #818 at 2026-12-01T08:34:31Z (Part 2): open, updated_at 2026-12-01T08:19:13Z, 3 comments; new comments 7305161621 (accuracy check, verdict out_of_date) and 7305162098 (claim summary); board Status Spec, Iteration 3, Pipeline Full Submit, no size | changed: the row's state cell 'OPEN; board 2: Backlog, Iteration 3, no size ...; updatedAt 2026-11-28T16:33:25Z ... body and 1 comment' is superseded: updated_at 2026-12-01T08:19:13Z, 3 comments, Status Spec, Pipeline Full Submit. Role (neighbour, K-4 side A) unchanged. Correct: gap-17 cover items, #818 row, add the pin 2 values and the accuracy check (comment 7305161621, out_of_date; item 4: the 'second approver is refused or flagged' claim 'changed (conflicts with built behaviour)') beside the dated ones | evidence-moved.md:2076, :2101; own read R-C |
| 1873 | cover items | and the warning (`cli.py:214` to `:224`; `first_run.py:242` to `:245`). State as cover: `built` for those items, opt-in, watcher route only; `none` for the plan-approval route and for G17.c2. After th | src/superclaude/cli/issue_pipeline/cli.py:506 at pin 2 (same text) | unchanged: `cli.py:214` to `:224` is issue_watch/cli.py (not moved); `cli.py:329` is the moved file, unchanged in text | evidence-moved.md:377-380 (hunk list; the largest hunk is a pure addition at old line 135); own read R-A |
| 1875 | cover items | (S-15), `issue-watcher-zero-setup-coder-handoff.md:61` (S-18), `issue-pipeline-fu1.md:32` (S-122) \| neighbours (they state the limit) \| tracked at baseline \| re-read in the same window \| the warning " | docs/designs/issue-watcher-zero-setup-coder-handoff.md:61 at pin 2 reads 'The launch-level guard is text-only, and the launch account is also an approver, so launched agents and workers should hold a token with no issues or projects write, or ...' (same line number; hunk at pin 2 lines 66-67) | unchanged: cited line 61 is outside the only hunk and the quoted text stands | evidence-moved.md:164 (hunk list), :176-177 (new text); own read R-A |
| 1880 | state | route (`cli.py:329`, used by `stage-status` at `cli.py:521`), present at the pin (S-253), and #698 is CLOSED `completed` 2026-11-29T14:05:24Z, project 2 Status Done (S-63); answer 4 (2b) `decided` as | src/superclaude/cli/issue_pipeline/cli.py:506 and :698 at pin 2 (same text: ':698 label, approvers, config_repo = _load_stage_inputs(config_path.expanduser())') | unchanged: cited pin 1 lines 329 and 521 unchanged in text | evidence-moved.md:377-380 (hunk list; the largest hunk is a pure addition at old line 135); own read R-A |
| 1884 | remaining | both approval routes (`predicates.py:280`, `cli.py:329`) but not the re-arm mover check of PR #946 (`cycle.py:1053` to `:1057`, `predicates.py:371` to `:373`) (S-245, S-253); whether that check should | src/superclaude/cli/issue_pipeline/cli.py:506 at pin 2 (same text) | unchanged: cited pin 1 line 329 unchanged in text | evidence-moved.md:377-380 (hunk list; the largest hunk is a pure addition at old line 135); own read R-A |
| 1885 | remaining | by PR #938 (S-241; `stage_predicates.py:131` to `:139`, `cli.py:329`, S-253); what is left is the live-host check its design names before deploying (`issue-pipeline-fu1.md:68` to `:73`: "Confirm the o | src/superclaude/cli/issue_pipeline/cli.py:506 at pin 2 (same text) | unchanged: cited pin 1 line 329 unchanged in text | evidence-moved.md:377-380 (hunk list; the largest hunk is a pure addition at old line 135); own read R-A |
| 1892 | story mapping | the issue watcher."), #818 (`does not cover`: "adding a second approver is refused or flagged until a check exists."), #928 (`partly` for c2, a design of one option: "outside this design-first issue") | comment 7305161621 item 4 (own read R-C) calls that claim 'changed (conflicts with built behaviour)', so the quote stays accurate as a quote of the issue; the role (does not cover) is unchanged | unchanged: role quote ('adding a second approver is refused or flagged until a check exists'); the quote is #818's body, which is unchanged | evidence-moved.md:2101; own read R-C |
| 1896 | conflicts | text, FR-5.1); both are still OPEN with the same `updatedAt` (#753 2026-11-28T16:33:13Z, 2 comments; #818 2026-11-28T16:33:25Z, 1 comment; re-confirmed 2026-12-01T02:56:16Z to 02:56:17Z, S-61, S-62). | #818 at 2026-12-01T08:34:31Z: open, updated_at 2026-12-01T08:19:13Z, 3 comments; #753 at 2026-12-01T08:34:31Z: open, updated_at 2026-11-28T16:33:13Z, 2 comments (Part 2 section 2) | changed: 'both are still OPEN with the same `updatedAt` (#753 2026-11-28T16:33:13Z, 2 comments; #818 2026-11-28T16:33:25Z, 1 comment; re-confirmed 2026-12-01T02:56:16Z to 02:56:17Z)' is no longer true for #818: updated_at 2026-12-01T08:19:13Z, 3 comments. #753 is unchanged (updated_at 2026-11-28T16:33:13Z, 2 comments). Correct: gap-17 `conflicts` field, K-4 sentence, add the pin 2 re-read of #818 (updated_at 2026-12-01T08:19:13Z; comments 7305161621 accuracy check and 7305162098 claim summary) and keep #753's. the draft's `cli.py:329` in the same line (issue_pipeline/cli.py) is unchanged (:506 at pin 2) | evidence-moved.md:2075-2076, :2101 |
| 1899 | owner decision | and subtracts the exclusion (`cli.py:329`), built by PR #938 (merge `ec31480aba1b87c169a96b1989e31719ead49844`, 2026-11-29T14:05:22Z, S-241); an id on the list still approves on both approval routes u | src/superclaude/cli/issue_pipeline/cli.py:506 at pin 2 (same text) | unchanged: cited pin 1 line 329 unchanged in text | evidence-moved.md:377-380 (hunk list; the largest hunk is a pure addition at old line 135); own read R-A |
| 1900 | owner decision | built that choice (`stage_predicates.py:131` to `:139`, `cli.py:329`) and its design records (2b) as "A later option, not built" (`issue-pipeline-fu1.md:64`) (S-253); they are listed here so the owner | src/superclaude/cli/issue_pipeline/cli.py:506 at pin 2 (same text) | unchanged: cited pin 1 line 329 unchanged in text | evidence-moved.md:377-380 (hunk list; the largest hunk is a pure addition at old line 135); own read R-A |
| 1902 | owner decision | this entry records that #753 and #818 move the other way (K-4) and that #928 is a design of one option of #722 (default O-4, no answer from Clay). | #818 and #753 stay open, neighbours that do not cover (Part 2 section 2) | unchanged: role statement (K-4 side A) | evidence-moved.md:2075-2076 |
| 1905 | re-check when | `:950`, `:1083`, `cli.py:214` to `:224` or `generate.py:243` to `:245` changes after the baseline `44e877319`; the three host configs (`approval_excluded_ids`, `owner_account_id`) or the approvers fil | src/superclaude/cli/issue_pipeline/cli.py:495 to :508 at pin 2 (same text as pin 1 :318 to :331) | unchanged: triggers: `cli.py:214` to `:224` is issue_watch/cli.py (unmoved), `_load_stage_inputs` (`cli.py:318` to `:331` at pin 1) has the same text at pin 2 lines 495 to 508, so the trigger 'changes' has not fired | evidence-moved.md:377-380 (hunk list; the largest hunk is a pure addition at old line 135); own read R-A |

#### gap-18

Rows: 53; `changed`: 5.

| draft line | claim or field | the draft's assertion (quoted, at most 200 characters) | fact at pin 2 (path:line at pin 2, or the GitHub read with its time) | verdict | evidence-file line |
|---|---|---|---|---|---|
| 1914 | premise | moved at the baseline. Re-read after the baseline at the pin `02076ed80ce47ac078d15bfacec47827b6722953` (S-253) with `git show`, `git grep`, `git blame` and `git diff 44e877319`, 2026-12-01T06:46:53Z | changed hunks at pin 2: setup.md and status-pipelines.md pure additions (pin 2 lines 715-716 and 216-217); technical reference 10 hunks; WORKER-CONTRACT.md 7 hunks; commands/issue.md 12; refs/claim.md 15; refs/chains.md 2 (hunk lists). #772: updated_at 2026-12-01T07:52:23Z, 2 comments (same ids), events issue_field_added 07:52:25Z and project_v2_item_status_changed 08:01:42Z, board Status Spec. #774 unchanged since S-58's last read | changed: the line states the pin 1 re-read of 'the eight docs and contract files' and that '#772 and #823 are unchanged' (read 2026-12-01T06:47:39Z to 06:48:24Z). At pin 2 seven of those files, all among the 25 moved paths (issue-watcher-setup.md, issue-watcher-status-pipelines.md, the technical reference, WORKER-CONTRACT.md, commands/issue.md, refs/claim.md, refs/chains.md), changed again, and #772 is no longer unchanged (updated_at 2026-12-01T07:52:23Z). Correct: gap-18 premise, add a pin 2 re-read sentence (the changed files with their pull requests #965, #966, #967, #968, #977, #988, #990; #772's new updated_at and Status Spec); keep the pin 1 sentence | evidence-moved.md:24-40, :118, :141, :458-476, :561-574, :927-935, :959-980; :2073, :2100 |
| 1915 | premise, G18.c1 | of `cli.py:267` is `src/superclaude/cli/issue_pipeline/cli.py:319` with the same words. One more line has the words: `docs/designs/issue-pipeline-fu1.md:49`, "A worker that applies the approval label | src/superclaude/cli/issue_pipeline/cli.py:496 at pin 2 reads '"""The approval label, the approver ids and the repo of the watcher's configuration.' (baseline 267 -> pin 1 319 -> pin 2 496; R-A, R-B [G15]); the other quoted lines (issue-watcher.md:21 and :43, issue-pipeline-fu1.md:32 and :49) are not moved paths and `approval label` still appears there at pin 2 (R-B [G5]) | unchanged: the cited pin 1 line 319 is after the old line 135 (pure-addition hunk) and its text is unchanged | evidence-moved.md:377-380 (hunk list; the largest hunk is a pure addition at old line 135); own read R-A |
| 1916 | premise, G18.c2 | session you opened.**". Stale (already fixed): `WORKER-CONTRACT.md:71` (S-04), "These bind the coordinator: an Orca coordinator session, whether a person opened it or a script started it."; `HOW-WE-WO | WORKER-CONTRACT.md:71 -> :72 at pin 2 ('These bind the coordinator: an Orca coordinator session, whether a person opened it or a script started it.'); technical reference baseline :2183 -> :2185 ('\| Person-opened \| Historical term. Since 2026-11-23 a coordinator need not be person-opened: a person or a script may start it, ...') and :709 -> :711 (R-A, R-B [G11]); the four fixing pull requests are baseline history | unchanged: cited baseline lines are outside every hunk and the quoted sentences stand | evidence-moved.md:568-574 (hunk list); own read R-A; evidence-moved.md:31-40 (hunk list; none at old lines 318, 709, 2183) |
| 1917 | premise, G18.c3 | the same words; `claim.md:146` (S-81), "For `full`: "It runs every step and stops after implementation.""; `sc-issue-command.md:44` (S-216), "`full` (also implements, no commit or push)"; `sc-issue-cl | refs/claim.md baseline :146 / pin 1 :152 fall in hunk h14 (pin 2 :162-166, PR #968): the sentence 'For `full`: "It runs every step and stops after implementation."' now sits at refs/claim.md:163 inside the `written` bullet of 'The handoff result' (R-B [G3]); commands/issue.md:16 (hunk h2, PR #968) and sc-issue-protocol/SKILL.md:17 (hunk h2, PR #968) still read '`full` also implements without a commit or a push' (R-B [G1], [G2]); the pin 1 sentence of refs/claim.md:81 is now inside :83 and still says 'Only the implement stage, and the chains that reach it at level `full` or `full submit`, run `/sc:implement`' (R-B [G4]); sc-issue-command.md:44 and sc-issue-claim-pipeline-flag.md:45 and :79 same lines; test_issue_protocol.py baseline :880 -> :898 same assertion; launch-prompt.md :28 -> :34 and :45 -> :51 same text; chains.md pin 1 :33 to :37 -> :35 to :39 same rows | unchanged: every quoted sentence still stands at pin 2; the cited places that fall in a hunk are re-quoted. Note for a later task: the sentence of `claim.md:146` (pin 1 :152) is now at refs/claim.md:163 | evidence-moved.md:966-980 (hunk list), :1086-1092; evidence-moved.md:465-476 (hunk list), :506 (new text of line 16); evidence-moved.md:719-741 (hunk list); evidence-moved.md:1458-1481 (hunk list) |
| 1918 | premise, G18.c4 | install and paid run". Against them: `WORKER-CONTRACT.md:246` (S-04), "Before any push that would publish worker commits the person has not seen, the coordinator shows them to the person and pushes on | WORKER-CONTRACT.md:246 (pin 1 :263) -> :279 at pin 2 (hunk h4, PR #968): 'Before any push that would publish worker commits the person has not seen, the coordinator shows them to the person and pushes only on the person's go; no earlier pre-authorization waives this, except the person's own typed `/sc:pr-submit --monitor 3` line or the Full Submit go ...'; :324 (pin 1 :346) -> :380 'Outward actions: none; the coordinator performs every push, PR, comment, install and paid run.'; technical reference :318 -> :320 '... the coordinator does every push, PR, comment, install and paid run ...' | unchanged: the cited baseline line 246 falls in a hunk but the quoted sentence is still its opening; :324 and the technical reference :318 are outside every hunk | evidence-moved.md:568-574 (hunk list); own read R-A, :625; evidence-moved.md:31-40 (hunk list; none at old lines 318, 709, 2183) |
| 1919 | premise, G18.c5 | see R17 to R19"; `issue-watcher-zero-setup-coder-handoff.md:13` (S-18), "\| R17 \| 516 \| Nothing manual. The session is named `COORD-<RepoName>` and starts from the standing prompt of section 5. \|". The | docs/designs/issue-watcher-zero-setup-coder-handoff.md:13 at pin 2 reads '\| R17 \| 516 \| Nothing manual. The session is named `COORD-<RepoName>` and starts from the standing prompt of section 5. \|'; WORKER-CONTRACT.md baseline :303 (= pin 1 :325, outside every pin 1 to pin 2 hunk, shifted by the net +34 of the earlier hunks) -> :359: the sentence 'post an issue write without that issue's grant row' stands there (R-B [G7]); requirements lines are not moved paths | unchanged: S-18 line 13 outside the only hunk; the contract line 303 is re-found at :359 | evidence-moved.md:164 (hunk list), :176-177 (new text); own read R-A; evidence-moved.md:568-574 (hunk list); own read R-A |
| 1920 | premise, G18.c6 | one line). Against it: `crontab -l` on this host has the minute entry `issue-watch run-all` (S-52) and the three configs read `"enabled": true` (S-215); `issue-watcher-setup.md:707` (S-16) says "A pas | docs/designs/issue-watcher-setup.md:5, 266, 582, 707 at pin 2: same line numbers and same text (the file's only hunk between the pins is the pure addition at pin 2 lines 715-716, after every cited line); :582 reads 'No cron entry is enabled and `enabled` stays `false` until you have run one live test ...' and :707 'A passing check sets `enabled` to `true` ...' (R-B [G16]) | unchanged: cited runbook lines 266, 582 and 707 are before the only hunk; `issue-watcher.md:3` is not a moved path and still holds 'never run live' (R-B [G6]) | evidence-moved.md:118 (hunk list); own read R-A |
| 1921 | premise, G18.c7 | `still applies`. `issue-watcher-status-pipelines.md:19` (S-17), Research row, Level `full` cell: "as `worktree` plus one local commit of the report on the issue branch"; `launch-prompt.md:28` (S-14), | docs/designs/issue-watcher-status-pipelines.md:19 at pin 2 still reads '... plus one local commit of the report on the issue branch' (R-B [G10]); launch-prompt.md baseline :28 -> :34 reads 'Make no commit, push no branch and open no pull request, by any command or skill' (R-B [G9]) | unchanged: both cited lines are unchanged in text | evidence-moved.md:141 (hunk list: pure addition after old line 215); evidence-moved.md:1289 (hunk list: old line 16 only) |
| 1924 | G18.c1 (sub-claim row) | G18.c1: the design text and the requirements record call the approval a label; the approval is the `Approved` issue field. Live (docs only; the code is right). | src/superclaude/cli/issue_pipeline/cli.py:496 at pin 2: '"""The approval label, the approver ids and the repo of the watcher's configuration.' | unchanged: the one cited moved line (issue_pipeline/cli.py baseline :267 -> pin 2 :496) keeps its words; 'approval label' still stands at issue-watcher.md:21 and :43 and issue-pipeline-fu1.md:32 and :49 at pin 2 (R-B [G5]) | evidence-moved.md:377-380 (hunk list; the largest hunk is a pure addition at old line 135); own read R-A |
| 1925 | G18.c2 (sub-claim row) | G18.c2: three lines still say a person opens the coordinator. Live for three lines; the contract, the routing guide, CLAUDE.md and the glossary are fixed (PRs #735, #736, #752, #754). | WORKER-CONTRACT.md:72 at pin 2 ('whether a person opened it or a script started it'); orchestrator-mode.md:11 and :19 still say 'You open it' and 'The coordinator is a session you opened' (R-B grep [person-opened] at pin 2) | unchanged: the three live lines are outside the moved paths (orchestrator-mode.md:11, :19; issue-watcher.md:43); the fixed contract line :71 -> :72 and the technical reference :2183 -> :2185 keep their words | evidence-moved.md:568-574 (hunk list); own read R-A |
| 1926 | claims, G18.c3 | - G18.c3: the command, the skill, the claim instructions, two design files and a test say `full` implements. Live; true for a manual claim, false for a watcher stage claim at the baseline. At the pin | refs/claim.md:83 at pin 2 holds the pin 1 sentence (R-B [G4]); refs/chains.md:35-39 at pin 2 give level `full` the chains research alone; spec, plan, implement; plan, implement; implement alone; debug alone (R-A) | unchanged: the claim text of c3 ('narrowed ... true also for a watcher stage claim at level `full` from Spec, Plan or Implement and false only for one from Research or Debug') still matches the cited places | evidence-moved.md:966-980 (hunk list); evidence-moved.md:934-935 (hunk list), :949-955 |
| 1926 | G18.c3 (sub-claim row) | G18.c3: the command, the skill, the claim instructions, two design files and a test say `full` implements. Live; true for a manual claim, false for a watcher stage claim at the baseline. At the pin st | commands/issue.md:16, sc-issue-protocol/SKILL.md:17 (R-B [G1], [G2]); refs/claim.md:163 (R-B [G3]); sc-issue-command.md:44; sc-issue-claim-pipeline-flag.md:45 and :79; tests/skills/test_issue_protocol.py:898 | unchanged: all five places still say it at pin 2 (issue.md:16 and sc-issue-protocol/SKILL.md:17 in hunks that keep the words; the claim.md sentence moved to :163; the two design files and the test at the same lines); see row 1917 | evidence-moved.md:465-476 (hunk list), :506 (new text of line 16); evidence-moved.md:966-980 (hunk list) |
| 1927 | G18.c4 (sub-claim row) | G18.c4: three guide lines say the coordinator does every push and merge. Live. | docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:320 at pin 2: '\| 4 \| Workers never act outward; the coordinator does every push, PR, comment, install and paid run \| WC-9 ...'; WORKER-CONTRACT.md:380 | unchanged: the technical reference line :318 -> :320 keeps its words; WORKER-CONTRACT.md :246 (-> :279) and :324 (-> :380) stand | evidence-moved.md:31-40 (hunk list; none at old lines 318, 709, 2183); evidence-moved.md:568-574 (hunk list); own read R-A |
| 1928 | G18.c5 (sub-claim row) | G18.c5: three rows say nothing is manual. Live (wording; the same file lists the grant row as a manual gate). | docs/designs/issue-watcher-zero-setup-coder-handoff.md:13 at pin 2; WORKER-CONTRACT.md:359 (R-B [G7]) | unchanged: S-18 line 13 unchanged; the contract's grant-row sentence moved to :359 and stands | evidence-moved.md:164 (hunk list), :176-177 (new text); own read R-A; evidence-moved.md:568-574 (hunk list); own read R-A |
| 1929 | G18.c6 (sub-claim row) | G18.c6: the status line of the watcher design says never run live. Live. | docs/designs/issue-watcher-setup.md:582, 707 at pin 2: same line numbers and same text (the file's only hunk between the pins is the pure addition at pin 2 lines 715-716, after every cited line) | unchanged: 'never run live' still appears only at issue-watcher.md:3 at pin 2 (R-B [G6]); issue-watcher-setup.md :582 and :707 unchanged | evidence-moved.md:118 (hunk list); own read R-A |
| 1930 | G18.c7 (sub-claim row) | G18.c7: the status-pipelines table and the launch prompt disagree about a local commit. Live. | R-B [G9], [G10] | unchanged: both quoted texts stand at pin 2 (status-pipelines.md:19; launch-prompt.md :28 -> :34) | evidence-moved.md:141 (hunk list: pure addition after old line 215); evidence-moved.md:1289 (hunk list: old line 16 only) |
| 1932 | coverage | line of its sentence, `WORKER-CONTRACT.md:324` (a brief template slot, read by the search-scope task), is in none of the lists of #774 A.4, so the roll-up gives `partly` by itself; in addition the con | src/superclaude/core/WORKER-CONTRACT.md:380 at pin 2 (baseline :324): 'Outward actions: none; the coordinator performs every push, PR, comment, install and paid run.' | unchanged: the line cited as 'the fourth live line' is unchanged | evidence-moved.md:568-574 (hunk list); own read R-A |
| 1933 | coverage (search block) | and none in IronFlow. Read for this gap: #774, #823, #772, #775, #900; matching lines of #777, #869, #820 and #773 (below). Title only, no line about the seven sentences: #922 (model aliases), #918, # | #774 and #772 titles unchanged in Part 2; no moved path in the line | unchanged: dated inventory sentence ('a story file exists for #774 (S-30), #772 (S-29)'); no state value of #772 or #774 | evidence-moved.md:2072-2073 |
| 1935 | coverage | the first 50 were read (titles only: #755, #811, #720, #813, #814, #809, #723, #779, #651, #810, #765, #443, #289, #379, #441, #571, #826, #834, #668, #431, #675, #687, #322): none is about the seven | no change | unchanged: title list of a paged search; no state value | evidence-moved.md:2084 |
| 1939 | coverage | in other subjects, e.g. #922, #825, #777, #774); the `gh search` form of this search was not run; not used as proof. | no change | unchanged: title list; no state value | evidence-moved.md:2072 |
| 1940 | coverage (search block) | a shared file only); #820 repeats the text of W15 (matching body line, "update the owner runbook (`docs/designs/issue-watcher-setup.md` and the issue 442 runbook) to the unified design as run") and co | docs/designs/issue-watcher-setup.md still exists at pin 2 with the same sections (hunk: pure addition at 715-716) | unchanged: quote of #820's body naming docs/designs/issue-watcher-setup.md as a file (no line cite); no state value | evidence-moved.md:118 (hunk list); own read R-A |
| 1942 | coverage | - G18.c1, c2, c4, c5, c6: owner #774 (S-58, OPEN, Iteration 3, Status Backlog at the first read and Plan, with Pipeline Full Submit, at the re-read of 2026-12-01T06:48:17Z, size M, assignee ironbell | #774 at 2026-12-01T08:35:23Z (Part 2 section 4): open, board Status Plan, Iteration 3, Pipeline Full Submit, size M, assignee ironbelly; answer to question 4 'Kept, with a one-line note that later changes replaced rows R9, R17, R19 and R25' (comment 7301654958, 2026-12-01T05:19:42Z); `WORKER-CONTRACT.md:324` -> :380 unchanged text | unchanged: the state sentence about #774 equals Part 2 | evidence-moved.md:2072, :2133-2161, :2152 |
| 1943 | coverage | - G18.c3 and c7: owner #772 by K-6 (S-53, OPEN, Iteration 3, Status Backlog, size M, assignee ironbelly; story S-29; `E1-ryan.md:366` to `:375`, Ryan, lane first). Its acceptance: "One description o | #772 at 2026-12-01T08:34:30Z (Part 2): open, updated_at 2026-12-01T07:52:23Z, 2 comments (7145753424, 7183243879), events issue_field_added 07:52:25Z and project_v2_item_status_changed 08:01:42Z by ironbelly; board Status Spec, Iteration 3, Pipeline Full Submit, size M | changed: '#772 (S-53, OPEN, Iteration 3, Status Backlog, size M ...)' is superseded: #772's board Status is now Spec (event 2026-12-01T08:01:42Z), Pipeline Full Submit, size M, updated_at 2026-12-01T07:52:23Z; no new comment, so 'no answer to (d)' and the quoted acceptance stand. Correct: gap-18 per-sub-claim reasons, the #772 bullet, add the pin 2 Status and updated_at beside 'Status Backlog'. The cited `test_issue_protocol.py:878 to :880` map to :896 to :898 at pin 2, same assertion | evidence-moved.md:2073, :2100; evidence-moved.md:1458-1481 (hunk list) |
| 1944 | coverage | is none: Glob finds no `docs/designs/issue-watcher-live-test*.md` and `S17` occurs 0 times in the setup runbook (S-224); the setup runbook itself says the owner writes that record (`issue-watcher-setu | `git grep -c S17 6cc2e8291258e25d6fce531a72137ee8a7b0002e -- docs/designs/issue-watcher-setup.md` prints 0 and `git ls-tree -r --name-only 6cc2e82... -- docs/designs` lists no `issue-watcher-live-test` file (own read R-E, 2026-12-01T08:52:48Z; a substring line count over one file, no limit, result 0); setup.md:5 is the same line | unchanged: both baseline negative statements still hold at pin 2 | evidence-moved.md:118 (hunk list); own read R-A; own read R-E |
| 1948 | coverage table, G18.c1 | \| G18.c1 \| "approval label" \| yes \| #774 (A.1) \| "Approval wording names the right field and describes the loader accurately." \| `planned-scheduled` \| `fully` (if done as written) \| | #774 board Status Plan, Iteration 3 (Part 2 section 4) | unchanged: table row; state `planned-scheduled` (#774) holds | evidence-moved.md:2072, :2133-2161 |
| 1949 | coverage table, G18.c2 | \| G18.c2 \| "person-opened coordinator" \| yes (3 lines) \| #774 (A.2) \| "Coordinator wording covers sessions started by a person or a script" \| `planned-scheduled`; the rest fixed by PRs #735, #736, #75 | #774 as above; the PRs #735, #736, #752, #754 are baseline history | unchanged: table row; #774 holds | evidence-moved.md:2072, :2133-2161 |
| 1950 | coverage table, G18.c3 | \| G18.c3 \| Full "implements" \| yes (narrowed; at the pin false only for a watcher claim at level `full` from Research or Debug, S-253) \| #772 (question (d)); #774 (A.3) applies the wording \| "One desc | #772 comments are still 7145753424 and 7183243879 (Part 2); the 'false only for a watcher claim at level `full` from Research or Debug' cell stands (claim.md:83, chains.md:35-39 at pin 2) | unchanged: table row; #772 question (d) still unanswered (no new comment) | evidence-moved.md:2073, :2100 |
| 1951 | coverage table, G18.c4 | \| G18.c4 \| "the coordinator does every push and merge" \| yes \| #774 (A.4) \| "does not imply permission to push or merge without the person's go" \| `planned-scheduled` \| `partly` (the quoted acceptance | src/superclaude/core/WORKER-CONTRACT.md:380 at pin 2 same text | unchanged: table row; the fourth live line :324 is unchanged (:380) | evidence-moved.md:568-574 (hunk list); own read R-A |
| 1952 | coverage table, G18.c5 | \| G18.c5 \| "nothing manual" \| yes (wording) \| #774 (A.5) \| "corrected or explicitly confirmed current" and question 4 \| `planned-scheduled` \| `fully` (if done as written; question 4 answered 2026-12-0 | comment 7301654958 answer 4: 'Kept, with a one-line note that later changes replaced rows R9, R17, R19 and R25' (Part 2 section 4) | unchanged: table row; the answer of question 4 is as recorded | evidence-moved.md:2152 |
| 1953 | coverage table, G18.c6 | \| G18.c6 \| "never run live" header \| yes \| #774 (A.6, first part); runbook twin: #823, conditional on a captured live test \| "The live-status header reflects the rollout evidence." \| `planned-schedule | #774 as above; #823 is not among the changed sources | unchanged: table row; #774 holds; #823 twin unchanged (no live-test record at pin 2, R-E) | evidence-moved.md:2072, :2133-2161 |
| 1954 | coverage table, G18.c7 | \| G18.c7 \| "one local commit" against "make no commit" \| yes \| #772 (question (d)); #774 (A.7) applies the wording \| "The Research row and launch prompt agree about local commits." \| `planned-schedule | #772 as above | unchanged: table row; #772 (d) unanswered | evidence-moved.md:2073, :2100 |
| 1956 | coverage (decided cover display) | decided cover: #774 (761.md:46, "Gap 18: Iteration 3 #774 and #823 (runbook)"; story decision line 23: "Gap 18 cites #774 for the contract and design text and #823 for the setup runbook"), verified ro | #774 body unchanged (updated_at equals S-58's); its part B is gap 12 | unchanged: role of #774 as owner of c1, c2, c4, c5, c6 and (with #772) c3, c7 and the quoted story text are unchanged | evidence-moved.md:2072, :2133-2161 |
| 1957 | coverage (decided cover display) | decided cover: #823 (761.md:54, "Gap 18: Iteration 3 #774 and #823 (runbook)"), verified role: dependant (the runbook twin of c6; none of the seven sentences is in the runbook), evidence verdict `part | #823: open, updated_at 2026-11-26T05:19:37Z, 1 comment (Part 2 section 2) | unchanged: role of #823 as the runbook twin; Part 2 lists #823 as unchanged (row S-65) | evidence-moved.md:2074 |
| 1963 | cover items | \| #774 (S-58) \| owner of G18.c1, c2, c4, c5, c6 and (with #772) c3, c7 \| OPEN; board 2: Status Backlog, Iteration 3, size M, assignee ironbelly (read 2026-11-29T07:49Z); updatedAt 2026-11-26T18:26:47Z | #774 at 2026-12-01T08:35:23Z: open, updated_at 2026-12-01T05:19:53Z, 3 comments, board Status Plan, Iteration 3, Pipeline Full Submit, size M; the three answers quoted in the row are those of comment 7301654958 (evidence-moved.md:2149-2152) | unchanged: the row already carries the 2026-12-01 re-read and equals Part 2 | evidence-moved.md:2072, :2133-2161 |
| 1964 | cover items | \| #772 (S-53) \| owner of G18.c3 and c7 (K-6); not named by the story for gap 18 \| OPEN; board 2: Backlog, Iteration 3, size M, assignee ironbelly; updatedAt 2026-11-26T18:26:44Z; story S-29 \| body and | #772 at 2026-12-01T08:34:30Z and board 08:35:12Z (Part 2): open, updated_at 2026-12-01T07:52:23Z, 2 comments, Status Spec, Iteration 3, Pipeline Full Submit, size M | changed: the row's state cell 'OPEN; board 2: Backlog, Iteration 3, size M ...; updatedAt 2026-11-26T18:26:44Z' is superseded (Status Spec, Pipeline Full Submit, updated_at 2026-12-01T07:52:23Z; comments unchanged). Correct: gap-18 cover items, #772 row, add the pin 2 values beside the dated ones | evidence-moved.md:2073, :2100 |
| 1966 | cover items | Components: "`docs/designs/issue-watcher-setup.md:566,645`". It edits two other runbook lines (what cancels approval) and none of the seven sentences. State as cover: `none` \| | docs/designs/issue-watcher-setup.md:566, 645 at pin 2: same line numbers and same text (the file's only hunk between the pins is the pure addition at pin 2 lines 715-716, after every cited line) | unchanged: cited lines 566 and 645 are before the only hunk | evidence-moved.md:118 (hunk list); own read R-A |
| 1970 | cover items | at the baseline is `WORKER-CONTRACT.md:71` and `HOW-WE-WORK.md:371` (quoted above). State: `built` for those lines (merged pull requests with number, SHA and date given in G18.c2); `none` for the thre | src/superclaude/core/WORKER-CONTRACT.md:72 at pin 2 same sentence; HOW-WE-WORK.md is not a moved path | unchanged: cited baseline line 71 outside every hunk | evidence-moved.md:568-574 (hunk list); own read R-A |
| 1973 | state | (#823). Is any cover on the Iteration 3 board with an Iteration 3 story or owner decision? Yes: #774 (S-30) and #772 (S-29). At the first read both waited for the owner's answers (part B and question | #772's comments are still the two ids 7145753424 and 7183243879 (Part 2 section 2a); #774 'Start when: #772 is closed' is still unmet (#772 open); the line gives no board Status value | unchanged: the state sentence about #772 ('#772 still waits for question (d)') still holds: no new comment on #772 | evidence-moved.md:2073, :2100 |
| 1976 | remaining | - The meaning of Full (c3, c7): the owner of #772 (Ryan, `E1-ryan.md:366`), by slot S18; #774 applies the wording afterwards. | no new comment on #772 (Part 2) | unchanged: remaining item; #772 (d) unanswered | evidence-moved.md:2073, :2100 |
| 1977 | remaining | - Whether the requirements record (c1, c5: R9, R17, R19, R25) is updated or kept with a note: answered on #774 by its owner on 2026-12-01T05:19:42Z, "Kept, with a one-line note that later changes repl | comment 7301654958 answer 4 (Part 2 section 4) | unchanged: quotes comment 7301654958 as recorded | evidence-moved.md:2152 |
| 1978 | remaining | - The runbook twin (setup sections 14.1 and 17, and the lines `issue-watcher-setup.md:5` and `:266` that #774 A.6 does not list): #823 (Leandro, `volatile` plan row), after a captured live test; until | docs/designs/issue-watcher-setup.md:5, 266 at pin 2: same line numbers and same text (the file's only hunk between the pins is the pure addition at pin 2 lines 715-716, after every cited line) | unchanged: cited setup.md lines :5 and :266 are before the only hunk | evidence-moved.md:118 (hunk list); own read R-A |
| 1979 | remaining | - Lines the issue texts do not list: `issue-watcher.md:33`, `issue-watcher-setup.md:5` and `:266` (the "no cron until the live test" idea), `WORKER-CONTRACT.md:324` (a brief template slot, read 2026-1 | docs/designs/issue-watcher-setup.md:5, 266 at pin 2: same line numbers and same text (the file's only hunk between the pins is the pure addition at pin 2 lines 715-716, after every cited line); src/superclaude/core/WORKER-CONTRACT.md:380 (baseline :324) same text | unchanged: the lines :5, :266, :324 and the setup runbook are unchanged | evidence-moved.md:118 (hunk list); own read R-A; evidence-moved.md:568-574 (hunk list); own read R-A |
| 1980 | remaining | as follow-ups (S-245). No owner issue of this entry names them: #774 names `issue-watcher.md:15` for the cadence only (A.8; a case-insensitive substring search of its body for the three lines and for | #772 updated_at 2026-12-01T07:52:23Z (Part 2); docs/designs/issue-watcher-setup.md:181 at pin 2 (pin 1 -> pin 2 same line); docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:670 at pin 2 ('\| Watcher prompt gate \| an issue number \| exactly `/sc:issue --claim <n> --pipeline <none\|worktree\|full [--submit]> --stage ...') | changed: '#772 and #823 were last updated on 2026-11-26 (S-53, S-65)' is no longer true of #772's `updated_at` (2026-12-01T07:52:23Z, from two project events; no body edit and no new comment); the cited pin 1 lines are unchanged at pin 2 (issue-watcher-setup.md:181, technical reference :668 -> :670, status-pipelines.md:149); the four relaunch passages stand (worker-brief.txt pin 1 :17 -> :19; status-pipelines.md :66 and :80 same; WORKER-CONTRACT.md pin 1 :314 -> :330, hunk h6, the relaunch sentence 'a relaunch needs the owner to move the Status back to an allowed value, because In review fails the project check' is word for word the same, R-E). Correct: gap-18 remaining bullet 'Lines made out of date after the baseline', restate '#772 ... last updated on 2026-11-26' as 'last edited and last commented 2026-11-26; updated_at 2026-12-01T07:52:23Z by project events' | evidence-moved.md:2073, :2100; evidence-moved.md:118 (hunk list); own read R-A; evidence-moved.md:568-574 (hunk list); own read R-A |
| 1981 | remaining | - UNVERIFIED: the Pipeline field descriptions on the board (not read); the diffs of PRs #735, #736, #752, #754; whether the owner's hosts still run the `*/5` coordinator check; the names and values of | no change: Part 2 section 4 lists no event names for #774 | unchanged: UNVERIFIED list; the #774 event names are still not given by the REST timeline | evidence-moved.md:2133 |
| 1984 | story mapping | - #774 (761.md:46): `confirmed` for six of the seven sentences (c1, c2, c3 with #772, c5, c6, c7 with #772) and `partly` for c4, whose fourth live line (`WORKER-CONTRACT.md:324`) it does not list. Lim | comment 7301654958 (Part 2 section 4): 'Yes' to Proposed Solution 3 and part B answered | unchanged: story mapping; answers quoted as recorded | evidence-moved.md:2147-2153 |
| 1985 | story mapping | - #823 (761.md:54): `partly`. Limiting sentence: "After the S17 live tests, update the owner runbook (`docs/designs/issue-watcher-setup.md` and the issue 442 runbook) to the unified design as run, wit | no change | unchanged: quote of #823 naming docs/designs/issue-watcher-setup.md; no line cite | evidence-moved.md:118 (hunk list); own read R-A |
| 1986 | story mapping | the story for gap 18: #772 (`partly`; owner of c3 and c7 by K-6; "The owner answers (a) to (d) in this issue."), #775 (`does not cover`: "Changing the approval gate itself or who may approve." is out | no new comment on #772 (Part 2) | unchanged: role and quote ('The owner answers (a) to (d) in this issue.') unchanged | evidence-moved.md:2073, :2100 |
| 1990 | conflicts | **conflicts**: K-6 (docs): the three claimants of the docs refresh are #774 part A, #772 and #823; K-6 holds the conflict and its table; this entry does not restate it. The re-read agrees with K-6's o | launch-prompt.md baseline :25 -> :29, :28 -> :34, :45 -> :51 (same texts); docs/designs/issue-watcher-setup.md:566, 645 at pin 2: same line numbers and same text (the file's only hunk between the pins is the pure addition at pin 2 lines 715-716, after every cited line) | unchanged: names `launch-prompt.md:25` against `:45`, `:28` and `issue-watcher-setup.md:566` and `:645`; all unchanged | evidence-moved.md:1289 (hunk list: old line 16 only); evidence-moved.md:118 (hunk list); own read R-A |
| 1993 | owner decision | the pinned test `test_issue_protocol.py:878` to `:880`. (3) the runbook twin of c6 belongs to #823 (Leandro): does it wait for a captured live test (its text), or is the contradiction of sections 14.1 | tests/skills/test_issue_protocol.py:898 at pin 2: 'assert "`full` also implements without a commit or a push" in skill' (R-A, R-B) | unchanged: cited baseline lines map to :896 to :898 with the same assertion | evidence-moved.md:1458-1481 (hunk list) |
| 1994 | owner decision | texts give these). From #774 question 4: (a) update the documents under `.dev/releases/backlog/issue-watcher-zero-setup/`; (b) keep them "as the record of decisions made on the day", with "a one-line | comment 7301654958 answer 4 (Part 2) | unchanged: options text; the choice made is as recorded | evidence-moved.md:2152 |
| 1995 | owner decision | launched agent follows (`launch-prompt.md:28`) and tests pin the rendered prompt (`test_issue_protocol.py`, S-144); I did not search the code for a step that makes the one local commit (UNVERIFIED). C | launch-prompt.md:34 at pin 2 reads 'Level: full. Run every step of `next-steps.md` through the last one; ... Make no commit, push no branch ...'; tests/skills/test_issue_protocol.py:898 same assertion | unchanged: cited baseline line 28 maps to :34 with the same text; the test file keeps the assertion | evidence-moved.md:1289 (hunk list: old line 16 only); evidence-moved.md:1458-1481 (hunk list) |
| 1996 | owner decision | from Clay). For G18.c4 the owner of #774 is also asked to add `WORKER-CONTRACT.md:324` (the `Outward actions:` slot of the brief template) to A.4's lines, by the same comment; that is what keeps c4 at | src/superclaude/core/WORKER-CONTRACT.md:380 at pin 2 same text | unchanged: request text; :324 -> :380 unchanged | evidence-moved.md:568-574 (hunk list); own read R-A |
| 1999 | re-check when | rows for #823 change. Fired after the baseline: the owner answered #774 question 4 and part B on 2026-12-01T05:19:42Z and #774 is at Status Plan with Pipeline Full Submit (S-58). Of the quoted lines, | WORKER-CONTRACT.md:279 and :380; refs/claim.md:163; tests/skills/test_issue_protocol.py:898; launch-prompt.md:34; docs/designs/issue-watcher-zero-setup-coder-handoff.md:66-67 ('> **Amended 2026-12-01 (issue 949):** where this record says the claim launches or starts the agent for `worktree` or `full`, the claim now writes a handoff record and the project's primary coordinator starts the one work agent with `worker-start` ...') at pin 2 | changed: the sentences 'Of the quoted lines, at the pin ... `WORKER-CONTRACT.md:246` and `:324` keep their text at pin lines ... 263 and 346', '`issue.md:16` ... keep text and line' and '`git diff --stat 44e877319 <pin>` prints nothing for ... `issue-watcher-zero-setup-coder-handoff.md`' are true at pin 1 only. At pin 2: WORKER-CONTRACT.md:246 (pin 1 :263) is now :279 with a longer sentence (the quoted opening stands); :324 (pin 1 :346) is :380 same text; issue.md:16 is in hunk h2 (PR #968; '`full` also implements without a commit or a push' stands); claim.md:146 (pin 1 :152) is in hunk h14 and the sentence is at :163; test_issue_protocol.py:880 (pin 1 :883) is :898; launch-prompt.md:28 (pin 1 :34) is :34; the zero-setup design now differs from baseline by the pure addition at pin 2 lines 66-67. Correct: gap-18 `re-check when`, add the pin 2 line and add 'at pin 2' for the zero-setup design (amendment of PR #968, note for issue 949) to the fired list | evidence-moved.md:568-574 (hunk list); own read R-A, :625; evidence-moved.md:966-980 (hunk list); evidence-moved.md:1458-1481 (hunk list); evidence-moved.md:164 (hunk list), :176-177 (new text); own read R-A; evidence-moved.md:465-476 (hunk list), :506 (new text of line 16) |

#### simplification

Rows: 4; `changed`: 0.

| draft line | claim or field | the draft's assertion (quoted, at most 200 characters) | fact at pin 2 (path:line at pin 2, or the GitHub read with its time) | verdict | evidence-file line |
|---|---|---|---|---|---|
| 2016 | simplification table row | \| `compatible` \| R37 \| #772 (a) \| `owner decision required: #772 question (a)` (the task's words; the mechanical rule gives `conditional: a person's typed go for every push and merge stays (R38 (D))`, | #772 comments unchanged (two ids); evidence-moved.md:2100 | unchanged: role statement; #772 question (a) has no answer | evidence-moved.md:2073, :2100 |
| 2017 | simplification table row | stays` \| R38 (D) \| #772 (a) \| `owner decision required: #772 question (a)` (the task's words; the mechanical rule gives `conditional: a person's typed go for every push and merge stays (R38 (D))`, see | #772 as above | unchanged: role statement | evidence-moved.md:2073, :2100 |
| 2018 | simplification table row | and R38 are silent) \| #772 (a); the chain is #891's \| `owner decision required: #772 question (a)` (the task's words; the mechanical rule gives `conditional: a person's typed go for every push and mer | #772 as above | unchanged: role statement | evidence-moved.md:2073, :2100 |
| 2034 | simplification table row | (A)) \| #777 (S-79); #772 (S-53), question (a), for Status as progress (gap 3) \| | #772 as above; #772's board Status moved to Spec (not stated in the row) | unchanged: role statement; the row's code cite (`predicates.py:321`) is not a moved path | evidence-moved.md:2073, :2100 |

#### conflicts

Rows: 53; `changed`: 7.

| draft line | claim or field | the draft's assertion (quoted, at most 200 characters) | fact at pin 2 (path:line at pin 2, or the GitHub read with its time) | verdict | evidence-file line |
|---|---|---|---|---|---|
| 2043 | conflicts, preamble | row in the register; the rows S-58 to S-78 were appended to the register (after S-57, existing rows unchanged) in the review fix pass of this task for the sources that had none. Quotes are verbatim fr | no state value of #774 in the line | unchanged: S-58 stands only as the end of a register-row range (a statement about when rows were appended), not as a citation of #774's state | evidence-moved.md:2072 |
| 2049 | conflicts, K-index | \| K-1 restart \| 12 \| #774 part B \| dependants #788, #793, #869; neighbours #901 (not cover), #339 \| | #774 part B is answered in comment 7301654958 (Part 2 section 4); the owner role of #774 is unchanged | unchanged: the index row names #774 part B as answer owner (a role that stands) and its dependants; the stale parts are in the K-1 detail rows 2096 and 2100. Task 8 restates K-1 (detail) and may add that the answer is recorded to this index row | evidence-moved.md:2072, :2133-2161 |
| 2051 | conflicts, K-index | \| K-3 stage flow \| 3, 9, 10 \| #772 question (a) \| #891, #733 (item B8, named by #772), #776 (gap 9) \| | #772 still has only comments 7145753424 and 7183243879 (Part 2 section 2a) | unchanged: index row; #772 question (a) still has no answer | evidence-moved.md:2073, :2100 |
| 2052 | conflicts, K-index | \| K-4 approvers \| 17 \| two questions: #722 (how to tell who approved) and #698 (the approver rule text) \| #753, #818, #900 \| | #818 open, 3 comments (Part 2); comment 7305161621 item 4 (own read R-C) says its 'second approver refused or flagged' claim now 'conflicts with built behaviour' | unchanged: index row (two answer questions; dependants #753, #818, #900); roles stand. Task 8 may add #818's accuracy check to K-4 side A (row 2127) | evidence-moved.md:2076, :2101 |
| 2053 | conflicts, K-index | \| K-5 never closes \| 11 \| R38 (owner ruling, S-03 line 64) until Clay rules (O-6) \| #771 \| | #771 open, 5 comments, board Status Spec, Iteration 3 (Part 2) | unchanged: index row; #771 is the dependant that carries the work; it stays open | evidence-moved.md:2064, :2098, :2114 |
| 2054 | conflicts, K-index | \| K-6 docs \| 18 \| one owner per sentence (table in K-6) \| #774 part A, #772, #823 \| | #774 and #772 open, #823 open and unchanged (Part 2 section 2) | unchanged: index row; #774 part A, #772 and #823 stay the three claimants (all open) | evidence-moved.md:2072, :2133-2161; evidence-moved.md:2073, :2100 |
| 2061 | conflicts, K read log | \| IronClaude #774 \| 2026-11-26T18:26:47Z \| 2 \| S-58 (S-30 is its story file) \| | #774 at 2026-12-01T08:35:23Z: open, updated_at 2026-12-01T05:19:53Z, 3 comments | changed: the read-log row records '#774 updatedAt 2026-11-26T18:26:47Z, 2 comments' (read 2026-11-29T03:39Z to 03:44Z); #774 now has updated_at 2026-12-01T05:19:53Z and 3 comments (the owner's answers 7301654958). The row is a dated read record; Correct: Task 8 adds a pin 2 read line for #774 (3 comments, updated_at 2026-12-01T05:19:53Z) | evidence-moved.md:2072, :2133-2161 |
| 2064 | conflicts, K read log | \| IronClaude #772 \| 2026-11-26T18:26:44Z \| 2 \| S-53 (was one body line; whole issue read now) \| | #772 at 2026-12-01T08:34:30Z: open, updated_at 2026-12-01T07:52:23Z, 2 comments (7145753424, 7183243879) | changed: the read-log row records '#772 updatedAt 2026-11-26T18:26:44Z, 2 comments'; #772 now has updated_at 2026-12-01T07:52:23Z (project events only) and the same 2 comments. Correct: Task 8 adds a pin 2 read line for #772 | evidence-moved.md:2073, :2100 |
| 2066 | conflicts, K read log | \| IronClaude #771 \| 2026-11-26T18:27:00Z \| 2 \| S-60 (S-28 is its story file) \| | #771 at 2026-12-01T08:33:52Z: open, updated_at 2026-12-01T07:23:49Z, 5 comments; own read R-C of 7301775446 and 7301775856 (2026-12-01T08:48:21Z) | changed: the read-log row records '#771 updatedAt 2026-11-26T18:27:00Z, 2 comments'; #771 now has updated_at 2026-12-01T07:23:49Z and 5 comments (accuracy check 7301775446, claim summary 7301775856, closeout for PR #978 7304005301). Correct: Task 8 adds a pin 2 read line for #771 | evidence-moved.md:2064, :2098, :2114; own read R-C |
| 2068 | conflicts, K read log | \| IronClaude #818 \| 2026-11-28T16:33:25Z \| 1 \| S-62 (S-34 is its story file) \| | #818 at 2026-12-01T08:34:31Z: open, updated_at 2026-12-01T08:19:13Z, 3 comments | changed: the read-log row records '#818 updatedAt 2026-11-28T16:33:25Z, 1 comment'; #818 now has updated_at 2026-12-01T08:19:13Z and 3 comments (accuracy check 7305161621, claim summary 7305162098). Correct: Task 8 adds a pin 2 read line for #818 | evidence-moved.md:2076, :2101; own read R-C |
| 2088 | conflicts, K read log | Files re-read at the baseline `44e877319` (IronClaude) for this section: `src/superclaude/core/WORKER-CONTRACT.md` lines 23, 71, 155, 158, 160, 246, 290 to 303 (S-04); `.dev/iterations/iteration-3/epi | WORKER-CONTRACT.md baseline :23 -> :24, :71 -> :72, :155 -> :174, :158 -> :177, :160 -> :179, :246 -> :279 (hunk; the quoted opening stands), :290 to :303 -> :323 to :359; launch-prompt.md :25 -> :29, :27 -> :33, :28 -> :34, :45 -> :51; worker-brief.txt :12 -> :14, :17 -> :19; status-pipelines.md :19 same, :65 -> :66, :75 -> :76, :79 -> :80; setup.md :578 to :582 same, :702 to :709 same and :710 in a pin 1 hunk (PR #944) that still holds 'ship gate is open' (R-A final run 2026-12-01T08:55:13Z to 08:55:15Z) | unchanged: a record of baseline reads; every baseline line named maps to an unchanged or re-found text at pin 2 (the lines that fall in a hunk keep the quoted words) | evidence-moved.md:568-574 (hunk list); own read R-A; evidence-moved.md:1289 (hunk list: old line 16 only); evidence-moved.md:426-427 (hunk list); evidence-moved.md:141 (hunk list: pure addition after old line 215); evidence-moved.md:118 (hunk list); own read R-A |
| 2093 | conflicts, K-1 | - **side A, the contract allows a restart:** `src/superclaude/core/WORKER-CONTRACT.md` (S-04, `44e877319`, last change `303bea45e`). Line 155, rung L4: "Only with an Orca stall proof, or a person-dire | src/superclaude/core/WORKER-CONTRACT.md:174 at pin 2 '\| L4 restart with resume note \| Reconcile, stop the worker, settle it, set the old Task `failed --result cancelled`, create a new Task \| Only with an Orca stall proof, ...'; :177 'When the ladder is exhausted, the coordinator reports to the person (L5). It restarts a worker (L4) only on one of Orca's positive stall proofs ...'; :179 '- Restart budget: per lineage, 1 restart per rolling 60 minutes and 2 in total.' (R-A, R-B [G13]) | unchanged: baseline lines 155, 158 and 160 are outside every hunk and the quoted texts stand | evidence-moved.md:568-574 (hunk list); own read R-A |
| 2094 | conflicts, K-1 | - **side B, the contract forbids it:** the same file, line 303, the last line of "Issue pipeline duties" (heading at line 292; line 294 says the duties "apply only to an issue that the issue watcher c | src/superclaude/core/WORKER-CONTRACT.md:359 at pin 2 (baseline :303 = pin 1 :325, outside every pin 1 to pin 2 hunk and shifted by their net +34; heading :292 -> :325, :294 -> :327): '- **Never:** tell a worker to pass its plan boundary without an approval row; act on a Status move alone; move a Status backward; relaunch a dead worker by itself (WC-6 and the person decide); post an issue write without that issue's grant row.' The clause 'move a Status backward' was added at pin 1 (PR #944); side B is still in force, because the contract rewording that #774 part B's answer asks for is not in the pin 2 text (R-B [G8]) | unchanged (implicit cite: the line says 'the same file, line 303' and names no path): the sentence 'relaunch a dead worker by itself (WC-6 and the person decide)' stands at pin 2 | evidence-moved.md:568-574 (hunk list); own read R-A (no hunk covers pin 1 :325) |
| 2095 | conflicts, K-1 | - **consequence:** two lines of one file, with equal rank, give two answers for the same dead worker. #774 states the gap itself: "The contract does not say which rule governs a worker started for a w | the two contract lines (A: :174, :177, :179; B: :359) both stand at pin 2; #774's body is unchanged (Part 2) | unchanged: the quoted #774 sentence and the consequence about the two contract lines still hold at pin 2 | evidence-moved.md:568-574 (hunk list); own read R-A; evidence-moved.md:2072, :2133-2161 |
| 2096 | conflicts, K-1 | - **answer owner:** #774 part B (OPEN, read now). Its question: "Which rule and budget, if any, should apply?" Its suggestion, which it labels "a question, not an agreed rule": "allow a restart of an | comment 7301654958 (ironbelly, 2026-12-01T05:19:42Z), answer 2: 'Allow a restart of an exited worker on Orca's positive stall proof'; the comment mentions none of the budget, the 'stalled but live worker would still wait' sentence or the rewording of line 303 (Part 2 section 4, reading 1) | changed: the bullet says the owner has not answered ('That text is a proposed answer that still waits for Ryan, so the conflict stays open' and its budget words 'at most once an hour' differ from the contract). The owner answered part B on 2026-12-01T05:19:42Z: 'Allow a restart of an exited worker on Orca's positive stall proof' (comment 7301654958; it names no budget). The conflict between the two contract lines stays open at pin 2 only because the contract text was not reworded. Correct (Task 8): restate the K-1 answer owner bullet with the recorded answer and the pin 2 lines (A :174, :177, :179; B :359) | evidence-moved.md:2147-2155 |
| 2097 | conflicts, K-1 | - **dependants (each depends by the text it quotes; none says it waits for #774):** #788 (C7, worker start): "a blind retry could start two workers in one worktree; keep the plan's no-double-start pri | none of #788, #793, #869 is a changed source (Part 2 section 2 has no row for them) | unchanged: dependants #788, #793, #869 and their quotes; #869's text quotes 'WORKER-CONTRACT.md' only as a shared file | evidence-moved.md:2057-2084 |
| 2098 | conflicts, K-1 | - **neighbours, never cover for gap 12:** #901 (OPEN, updated 2026-11-29T00:06:00Z) is the capped retry message for an API-error halt: "Assumption: do not type into a busy, unknown-state, or person-pr | pin 2 adds more changes to WORKER-CONTRACT.md (PRs #965, #966, #968, #977, #988; evidence-moved.md:568-574) none of which names #901; the S13 'hook cap reached' row (:149, PR #965) says the hint is 'never proof of a stall' (a gap 12 point for Task 3, not a K-1 fact) | unchanged: PR #933's change to WORKER-CONTRACT.md is baseline-to-pin 1 history; the statement 'its diff was not read here' stays true of this draft | evidence-moved.md:568-574 (hunk list); own read R-A, :620 |
| 2100 | conflicts, K-1 | - **what the owner must decide (not answered here):** which rule governs a worker started for a watcher-claimed issue (the L4 rows of lines 155 to 160, or line 303); whether the budget is 1 per rollin | comment 7301654958 answers 2 and 4 (Part 2 section 4); the contract rows at pin 2: L4 :174, :177, :179 and the Never line :359 are still unreworded | changed: the bullet lists three open decisions: (1) which rule governs a worker started for a watcher-claimed issue, (2) the budget, (3) 'the backlog-record choice named in #774's fourth question'. The owner answered (1) 'Allow a restart of an exited worker on Orca's positive stall proof' (no budget named, so (2) is not stated) and (3) 'Kept, with a one-line note that later changes replaced rows R9, R17, R19 and R25' on 2026-12-01T05:19:42Z. Correct (Task 8): restate this K-1 bullet so only the budget and the contract rewording remain open | evidence-moved.md:2147-2155 |
| 2114 | conflicts, K-3 | the brief names it: the approval route of `launch-prompt.md:25` is the plan-approval route that #776 covers for gap 9 (`761.md:32`); the link is not a decision between #772 and #891, and the gap 9 ent | launch-prompt.md:29 at pin 2 reads 'When the plan exists, print its path and the words `Waiting for approval`, then wait. A human approves only by running the printed implement command in this session ...' (R-A) | unchanged: cited baseline line 25 -> :29 at pin 2, same text; #772 only as a role | evidence-moved.md:1289 (hunk list: old line 16 only) |
| 2115 | conflicts, K-3 | - **side A, #772 question (a) is open** (OPEN, read now): "(a) Should the Status chain Research to Spec to Plan through the watcher, or should it only show progress while the Pipeline field carries th | #772 at 2026-12-01T08:34:30Z: open, comments still 7145753424 and 7183243879 (Part 2); E1-ryan.md:372 is not a moved path | unchanged: #772 is still open and question (a) still has no answer | evidence-moved.md:2073, :2100 |
| 2116 | conflicts, K-3 | - **side B, #891 specifies the chain** (OPEN; its claim run ended "Result of the run: partial", "Pull request: none"): "Full pipeline starting at Spec moves to Plan when spec completes, then to Implem | no change: the quoted E2B line is not a moved path; #774 is the same issue (Part 2) | unchanged: the line names `claim.md` only inside a quoted merge order from E2B-clay.md:203 ('#774, then #721, then #773 and #891'); no state value of #774 | evidence-moved.md:2072, :2133-2161 |
| 2117 | conflicts, K-3 | - **second conflict, the launch prompt (gap 10):** `launch-prompt.md:25`: "A human approves only by running the printed implement command in this session, a prompt whose first line starts `/sc:impleme | launch-prompt.md:29 and :51 at pin 2 ('A human approves only by running the printed implement command ...'; 'Stage: plan. ... Stop at the tasklist package it writes; never run `/sc:implement` or `/task` for this stage.') (R-A); the conflict is unchanged. At pin 2 the same file also holds the `planfull` (:54) and `implementfull` (:60) blocks of pin 1 | unchanged: cited baseline lines 25 and 45 -> :29 and :51 at pin 2, same texts | evidence-moved.md:1289 (hunk list: old line 16 only) |
| 2118 | conflicts, K-3 | (S-50); `issue-watcher-setup.md:710` reads "The ship gate is open, so every Pipeline level launches"; #924 reads "The ship gate for governed levels has been open since 2026-11-25." UNVERIFIED: which c | docs/designs/issue-watcher-setup.md:710 at pin 2 still contains 'ship gate is open' (`git grep -n -i 'ship gate is open'` over the file lists :162 and :710 at pin 2, own read R-E, 2026-12-01T08:52:48Z; scope one file, no limit, whole count 2); the only pin 1 to pin 2 hunk is at :715-716 | unchanged: cited baseline line 710 sits in the pin 1 hunk (PR #944) but the sentence 'the ship gate is open' still stands there at pin 2 | evidence-moved.md:118 (hunk list); own read R-A |
| 2119 | conflicts, K-3 | - **consequence:** neither #772 nor #891 counts as cover for gap 10 until its ship-gate premise is re-read (FR-5.6): the gap 10 entry re-reads each issue's gate sentence against the baseline and recor | no change | unchanged: consequence text; #772 role unchanged | evidence-moved.md:2073, :2100 |
| 2120 | conflicts, K-3 | - **answer owner:** #772 question (a) (Ryan's answer, `E1-ryan.md:372`). | #772 comments unchanged (Part 2) | unchanged: #772 still the answer owner; no answer yet | evidence-moved.md:2073, :2100 |
| 2121 | conflicts, K-3 | - **dependants and neighbours:** #891; #733 item B8 (named by #772 as the reason nothing plans a build step; not re-read); #776 (gap 9; S-39, body start read: "the approval code only knows plans: `STA | src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:14 at pin 2: 'Plan approval: after writing the plan, follow rule WC-17 in ~/.claude/WORKER-CONTRACT.md before any further step.' (R-A) | unchanged: the cited brief line 12 -> worker-brief.txt:14 at pin 2, same text | evidence-moved.md:426-427 (hunk list) |
| 2122 | conflicts, K-3 | - **what the owner must decide:** (a) whether Status chains through the watcher or only shows progress; (b) whether a build step through the watcher exists; (d) which of the three descriptions of Full | #772 has no new comment (Part 2) | unchanged: decisions (a), (b), (d) of #772 stay open | evidence-moved.md:2073, :2100 |
| 2127 | conflicts, K-4 | - **side A, widen who can approve:** #753 (OPEN): "The owner's rule (2026-11-23): every maintainer and every admin of the repository must always be allowed to approve issues for the issue watcher." It | #818 open, updated_at 2026-12-01T08:19:13Z, 3 comments (Part 2); comment 7305161621 item 4: 'A refusal would reject the generated config. Open #753 says every maintainer and admin must always be allowed to approve.' (own read R-C) | unchanged: role and quotes stand (#753 and #818 pull the other way). Task 8 may add to K-4 side A that #818's accuracy check (comment 7305161621, 2026-12-01T08:19:12Z, item 4) now calls its 'second approver refused or flagged' claim 'changed (conflicts with built behaviour)' | evidence-moved.md:2076, :2101; own read R-C |
| 2130 | conflicts, K-4 | - **consequence:** if #753 is built as written, the launch account (the shared login) becomes an approver by rule and more maintainers join, which is what #818 would flag or refuse and what #722 calls | no change | unchanged: consequence text; #818 role unchanged | evidence-moved.md:2076, :2101 |
| 2132 | conflicts, K-4 | - **dependants and neighbours:** #753, #818, #900. The merged requirements also name #702 and #839 here; they were not re-read in this task and are not asserted. | #753, #818, #900 open (#818 with new comments) | unchanged: dependants list; roles unchanged | evidence-moved.md:2076, :2101 |
| 2133 | conflicts, K-4 | - **what the owner must decide:** which solution of #722 (or none: "Status quo" is its option 3); whether #753's automatic maintainer and admin rule and its launch-account change stand next to #698's | no change; see row 2127 | unchanged: decision text ('whether a second approver is warned about (E1 text), flagged or refused (#818)') | evidence-moved.md:2076, :2101 |
| 2139 | conflicts, K-5 | - **side B, #771 and the Iteration 3 text.** `E1-ryan.md:223` (the #771 story): "**Question:** Does the worktrees schedule stay off? Does "never closes" in ruling R38 also cover issues? **Decided:** S | src/superclaude/core/WORKER-CONTRACT.md:24 at pin 2: '- **Never-as-worker list**: `/sc:agent`, `/sc:closeout`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:sweep`, `/sc:swarm-wizard` and `/sc:worktrees`, plus ...' (R-A). #771 at 2026-12-01T08:33:52Z: open, 5 comments | unchanged: the cited `WORKER-CONTRACT.md:23` -> :24 at pin 2 still lists `/sc:closeout` in the never-as-worker list; #771 quotes are body text | evidence-moved.md:568-574 (hunk list); own read R-A; evidence-moved.md:2064, :2098, :2114 |
| 2140 | conflicts, K-5 | - **consequence:** R38 (D) says "closes" without saying pull request or issue; the Iteration 3 text and #771 read it as merging only. By the source rank (FR-5.1) R38 ranks first, and a story's Decided | PR #987 body (own read R-D, 2026-12-01T08:52:28Z): closeout is asked of the person and never run unasked; #771's closeout comment 7304005301 says 'Only the design document is merged. The rule in the worker contract and its tests are not built' | unchanged: consequence text about R38 (D); no pin 2 source read here changes it. UNVERIFIED: PR #987 ('apply the owner's answers on closeout, unfinished work and cleanup', merged 2026-12-01T08:15:47Z; body: the coordinator 'asks the person whether to run `/sc:closeout`. It never runs it unasked.') may bear on how 'closes' is read; its design file was not read | evidence-moved.md:2044, :2114; own read R-D |
| 2141 | conflicts, K-5 | - **answer owner:** R38, an owner ruling (S-03 line 64), until Clay rules on O-6; #771 carries the work that depends on the answer. | see row 2140 | unchanged: answer owner stays R38 until Clay rules; Task 3 and Task 8 must read the #987 design before restating K-5 (UNVERIFIED which design file) | evidence-moved.md:2044, :2114 |
| 2142 | conflicts, K-5 | - **dependants and neighbours:** #771. The merged requirements also name #797, #799 and #800; they were not re-read in this task. | #771 open, Status Spec, Iteration 3 (Part 2) | unchanged: dependant list; #771 still carries the work | evidence-moved.md:2064, :2098, :2114 |
| 2147 | conflicts, K-6 | - **gaps:** 18. The docs refresh is claimed in three places: #774 part A (OPEN, items A.1 to A.8), #772 (OPEN, the "move the Status back" sentences, what Full means, the Worktree and Plan wording) and | #774, #772 and #823 are open at the Part 2 reads (evidence-moved.md:2072-2074) | unchanged: the claimants and their issue states (#774 OPEN, #772 OPEN, #823 OPEN) still hold | evidence-moved.md:2072, :2133-2161; evidence-moved.md:2073, :2100 |
| 2148 | conflicts, K-6 | at the baseline:** `docs/designs/issue-watcher-setup.md:582` (section 14.1): "No cron entry is enabled and `enabled` stays `false` until you have run one live test on a test issue and committed its re | docs/designs/issue-watcher-setup.md:582 at pin 2 'No cron entry is enabled and `enabled` stays `false` until you have run one live test ...'; :707 '2. Runs the first-run check ... A passing check sets `enabled` to `true` ...'; :710 still holds 'ship gate is open' (R-B [G16], R-E) | unchanged: cited baseline lines 582 and 707 stand at pin 2, and line 710 (changed at pin 1 by PR #944) still holds 'ship gate is open' | evidence-moved.md:118 (hunk list); own read R-A |
| 2149 | conflicts, K-6 | - **side A, #774 gives the runbook rewrite away:** "The runbook rewrite after the live test, already planned in #717, item W15. The overlap is the contradiction between sections 14.1 and 17 of `docs/d | #774 body not reported as edited (Part 2 section 4) | unchanged: quotes of #774's body and acceptance; body unchanged (updated_at equals S-58's) | evidence-moved.md:2072, :2133-2161 |
| 2150 | conflicts, K-6 | - **side B, #823 (W15) never names the contradiction:** "After the S17 live tests, update the owner runbook (`docs/designs/issue-watcher-setup.md` and the issue 442 runbook) to the unified design as r | #823: open, updated_at 2026-11-26T05:19:37Z (Part 2 section 2) | unchanged: quote of #823's body naming docs/designs/issue-watcher-setup.md as a file; #823 unchanged | evidence-moved.md:2074 |
| 2151 | conflicts, K-6 | - **shared scope of #772 and #774** (`E1-ryan.md:373` and `:389`): "One scope with #774 (same owner, Ryan): settle it at the start of whichever of the two starts first. Shared ground: The wording of w | commands/issue.md:16 (hunk h2 of PR #968, wording kept: R-B [G1]); refs/claim.md:163 (R-B [G3]); launch-prompt.md:34; issue-watcher-status-pipelines.md:19; tests/skills/test_issue_protocol.py:898 | unchanged: the shared Full wording still sits in the named files at pin 2 | evidence-moved.md:465-476 (hunk list), :506 (new text of line 16); evidence-moved.md:966-980 (hunk list); evidence-moved.md:1289 (hunk list: old line 16 only); evidence-moved.md:141 (hunk list: pure addition after old line 215); evidence-moved.md:1458-1481 (hunk list) |
| 2156 | conflicts, K-6 | \| "approval label" (now a field) \| #774 A.1 \| P: `issue-watcher.md` lines 21, 43, 997 and others \| #774 \| only #774 lists it \| | #774 owner unchanged (Part 2) | unchanged: K-6 table row; #774 A.1 owner; issue-watcher.md lines are not moved paths | evidence-moved.md:2072, :2133-2161 |
| 2157 | conflicts, K-6 | \| "person-opened coordinator" \| #774 A.2 \| P: `issue-watcher.md:43`, `orchestrator-mode.md:11` and `:19`; R: `WORKER-CONTRACT.md:71` already reads "whether a person opened it or a script started it" \| | src/superclaude/core/WORKER-CONTRACT.md:72 at pin 2 'These bind the coordinator: an Orca coordinator session, whether a person opened it or a script started it.' | unchanged: cited `WORKER-CONTRACT.md:71` -> :72 at pin 2, same sentence | evidence-moved.md:568-574 (hunk list); own read R-A |
| 2158 | conflicts, K-6 | \| Full "implements" \| #774 A.3, #772 Problem 2 \| P: `commands/issue.md:16`, `SKILL.md:17`, `refs/claim.md:145`, two design files, the test at `tests/skills/test_issue_protocol.py:878-880` \| #772 \| #77 | see row 1917 (same facts); #772 still the answer owner for (d), no answer yet | unchanged: locations are 'as the issue gives it, not re-read' (P); at pin 2 the places still say it: commands/issue.md:16, sc-issue-protocol/SKILL.md:17, refs/claim.md baseline :145/:146 (pin 1 :152) now :163, two design files, tests/skills/test_issue_protocol.py:878-880 -> :896-:898 | evidence-moved.md:465-476 (hunk list), :506 (new text of line 16); evidence-moved.md:966-980 (hunk list); evidence-moved.md:1458-1481 (hunk list) |
| 2159 | conflicts, K-6 | \| "one local commit" against "make no commit" \| #774 A.7, #772 Problem 2 \| R: `issue-watcher-status-pipelines.md:19` ("as `worktree` plus one local commit of the report on the issue branch") and `laun | docs/designs/issue-watcher-status-pipelines.md:19 (R-B [G10]); launch-prompt.md baseline :28 -> :34 (R-B [G9]) | unchanged: both quoted lines stand at pin 2 | evidence-moved.md:141 (hunk list: pure addition after old line 215); evidence-moved.md:1289 (hunk list: old line 16 only) |
| 2160 | conflicts, K-6 | \| "the coordinator does every push and merge" \| #774 A.4 \| P: `orchestrator-mode.md:11`, `HOW-WE-WORK.md:362`, the technical reference line 318 \| #774 \| only #774 lists it \| | docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:320 at pin 2 (R-A) | unchanged: the technical reference baseline line 318 -> :320 at pin 2 keeps its words | evidence-moved.md:31-40 (hunk list; none at old lines 318, 709, 2183) |
| 2161 | conflicts, K-6 | \| "nothing manual" \| #774 A.5 \| P: requirements rows R9 and R17, `issue-watcher-zero-setup-coder-handoff.md:13` \| #774 \| only #774 lists it \| | docs/designs/issue-watcher-zero-setup-coder-handoff.md:13 at pin 2 (R17 row, same text) | unchanged: `issue-watcher-zero-setup-coder-handoff.md:13` outside the only hunk | evidence-moved.md:164 (hunk list), :176-177 (new text); own read R-A |
| 2162 | conflicts, K-6 | \| "never run live" status line \| #774 A.6 (first part) \| R: `issue-watcher.md:3`, "never run live; `enabled` ships as `false`; no schedule is installed" \| #774 \| only #774 lists it; #823 does not name | docs/designs/issue-watcher.md:3 at pin 2 (R-B [G6]) | unchanged: `issue-watcher.md:3` is not a moved path and still reads 'never run live' (R-B [G6]) | none: not a moved path |
| 2163 | conflicts, K-6 | \| 14.1 against 17 (enable) \| #774 A.6 (second part), #823 \| R: `issue-watcher-setup.md:582` and `:707` \| #823 \| #774 gives it to W15 ("We suggest W15 owns that rewrite"); the issue text of #823 does n | docs/designs/issue-watcher-setup.md:582, 707 at pin 2: same line numbers and same text (the file's only hunk between the pins is the pure addition at pin 2 lines 715-716, after every cited line) | unchanged: cited baseline lines 582 and 707 stand | evidence-moved.md:118 (hunk list); own read R-A |
| 2164 | conflicts, K-6 | \| cadence "every 5 minutes" \| #774 A.8 \| R: `issue-watcher.md:15` ("Every 5 minutes"); `crontab -l` line 3 is `* * * * *` (S-52), which is the check #774 names \| #774 \| only #774 lists it \| | #774 owner unchanged (Part 2) | unchanged: cadence quotes (issue-watcher.md:15, crontab) are not moved paths; #774 A.8 owner | evidence-moved.md:2072, :2133-2161 |
| 2165 | conflicts, K-6 | \| "move the Status back to run again" (four places) \| #772 Problem 1 \| R: `worker-brief.txt:17` ("Relaunch: In review fails the project check, so after the coordinator's move to In review a relaunch n | worker-brief.txt:17 -> :19 ('Relaunch: In review fails the project check, so after the coordinator's move to In review a relaunch needs the owner to move the Status back to an allowed value.'); WORKER-CONTRACT.md baseline :297 (pin 1 :314) -> :330 (hunk h6; the relaunch sentence is word for word the same); docs/designs/issue-watcher-status-pipelines.md :65 -> :66 and :79 -> :80 (R-A, R-E) | unchanged: all four places still carry the relaunch sentence at pin 2 | evidence-moved.md:426-427 (hunk list); evidence-moved.md:568-574 (hunk list); own read R-A, :635; evidence-moved.md:141 (hunk list: pure addition after old line 215) |
| 2166 | conflicts, K-6 | \| Worktree against Plan wording \| #772 Problem 3 \| R: `launch-prompt.md:25` against `:45` \| #772 \| only #772 lists it (see K-3) \| | launch-prompt.md:29 and :51 at pin 2 (R-A) | unchanged: cited baseline `launch-prompt.md:25` and `:45` -> :29 and :51, same texts | evidence-moved.md:1289 (hunk list: old line 16 only) |
| 2169 | conflicts, K-6 | - **what the owner must decide:** the meaning of Full (#772 (d)) before any of the Full wording is edited; whether the runbook contradiction waits for the S17 live test (#823); whether the backlog req | comment 7301654958 answer 4 (Part 2 section 4) | changed: the third item ('whether the backlog requirements are updated or kept as a record (#774's fourth question)') is answered: 'Kept, with a one-line note that later changes replaced rows R9, R17, R19 and R25' (comment 7301654958, 2026-12-01T05:19:42Z). Correct (Task 8): restate this K-6 bullet so that only the meaning of Full (#772 (d)) and the runbook contradiction remain open | evidence-moved.md:2152 |
| 2177 | conflicts, K-7 | - **stale premise inside two of these sources:** #925 and Coder#552 finding 6 ask whether `WORKER-CONTRACT.md` line 71 covers a script-started coordinator ("an Orca coordinator session the person open | src/superclaude/core/WORKER-CONTRACT.md:72 at pin 2 'These bind the coordinator: an Orca coordinator session, whether a person opened it or a script started it.' | unchanged: cited baseline line 71 -> :72 at pin 2, same sentence | evidence-moved.md:568-574 (hunk list); own read R-A |

#### story-lines

No line of the `story-lines` section (draft lines 2184 to 2199) matches: it cites #339, #924, Coder#554 and the story lines 55 to 57 only (none of them a changed source or #774) and no moved path. Scan result: 0 lines; rows: 0.

#### search-scope

Rows: 24; `changed`: 0.

| draft line | claim or field | the draft's assertion (quoted, at most 200 characters) | fact at pin 2 (path:line at pin 2, or the GitHub read with its time) | verdict | evidence-file line |
|---|---|---|---|---|---|
| 2228 | search-scope, I record | brainstorm and `docs/designs/issue-watcher-setup.md:641` (two dispatch stores for one login, a different matter). The `adoption row` lines include R29 (`requirements.md:55`), `docs/designs/issue-watch | setup.md:641 same line; status-pipelines.md baseline :69 -> :70; WORKER-CONTRACT.md baseline :298 -> :331 and :300 -> :351 (the 'adoption row' lines; R-A) | unchanged: a baseline-dated `git grep` result list; the cited lines stand at pin 2 (the count is a baseline count and was not re-run at pin 2) | evidence-moved.md:118 (hunk list); own read R-A; evidence-moved.md:141 (hunk list: pure addition after old line 215); evidence-moved.md:568-574 (hunk list); own read R-A |
| 2229 | search-scope, I record | and #525 (titles only). Tracked lines: `requirements.md` 2 (R24 and line 105), `issue-pipeline-fu1.md` 2, `issue-watcher-status-pipelines.md` 1, `sc-issue-launch-level-hook.md` 2, `issue_pipeline/cli. | the baseline counts (cli.py 1, WORKER-CONTRACT.md 3, status-pipelines 1) differ from the pin 2 counts (2, 4, 2): additions of PRs #968 and #990 and others; the sentence is dated 44e877319 and stays true as a baseline statement | unchanged: baseline-dated counts per file (`git grep -c -i -F "grant row" 44e877319 ...`); not re-run as a baseline claim. For reference at pin 2 the same pattern gives launch-level-hook design 2, issue_pipeline/cli.py 2, WORKER-CONTRACT.md 4, launch-level-guard.sh 1, tests/skills/test_worker_contract.py 4 and status-pipelines 2 (own read R-E, 2026-12-01T08:55:13Z) | evidence-moved.md:568-574 (hunk list); own read R-A; evidence-moved.md:377-380 (hunk list; the largest hunk is a pure addition at old line 135); own read R-A; evidence-moved.md:141 (hunk list: pure addition after old line 215) |
| 2247 | search-scope, I record | IronFlow 1 of 1 (#2). The 49 titles were read: the watcher ones (#717, #716, #819, #818, #817, #816, #815, #812, #774, #918, #925, #753, #811, #810, #809, #813, #814) are neighbours already in the reg | no change: #816, #818 and #774 listed by title only | unchanged: a dated title list; no state value | evidence-moved.md:2069, :2072, :2076 |
| 2248 | search-scope, I record | read file by file). `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1502` and `:1740` describe the constant (S-109). | technical reference :1502 -> :1504 and :1740 -> :1742 at pin 2, same text (R-A) | unchanged: cited baseline lines 1502 and 1740 are outside every hunk | evidence-moved.md:31-40 (hunk list; none at old lines 318, 709, 2183) |
| 2249 | search-scope, I record | - Paths read with SHA (baseline `44e877319`): `cycle.py:35-36, 849-851, 867-868, 924-933, 999-1000` (S-07), `record.py:443, 699-703` (S-97), `dispatch.py:22-27` (S-186), `tests/issue_watch/test_cycle. | docs/designs/issue-watcher-setup.md:234 at pin 2: same line numbers and same text (the file's only hunk between the pins is the pure addition at pin 2 lines 715-716, after every cited line) | unchanged: baseline read list; `issue-watcher-setup.md:234` is the same line at pin 2 | evidence-moved.md:118 (hunk list); own read R-A |
| 2255 | search-scope, I record | 0)`, S-133) and `issue-watcher-setup.md:366` (the reason table). | docs/designs/issue-watcher-setup.md:366 at pin 2: same line numbers and same text (the file's only hunk between the pins is the pure addition at pin 2 lines 715-716, after every cited line) | unchanged: cited line 366 before the only hunk | evidence-moved.md:118 (hunk list); own read R-A |
| 2261 | search-scope, I record | the technical reference (S-109 line 1740); R5 and R16 (S-03 lines 31 and 37) are the owner rulings that set it; `dispatch.py:22-23` (S-186) holds the cross-repository stop. | docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1742 at pin 2 '\| Issue watcher constants \| `GH_TIMEOUT_S` 20, ...' (R-A) | unchanged: baseline line 1740 -> :1742 at pin 2, same text | evidence-moved.md:31-40 (hunk list; none at old lines 318, 709, 2183) |
| 2268 | search-scope, I record | files that repeat R15, `issue-watcher-zero-setup-coder-handoff.md:40` (`"allowed_owners": ["IronbellyOrg"],`) and `sc-issue-command.md:279` (a template source note naming IronbellyGroup/GFxAI); none p | docs/designs/issue-watcher-zero-setup-coder-handoff.md:40 at pin 2 '  "allowed_owners": ["IronbellyOrg"],'; docs/designs/sc-issue-command.md:279 at pin 2 'The four issue-body templates, adapted from GFxAI ... (IronbellyGroup/GFxAI, read 2026-11-04)' (R-A) | unchanged: baseline `git grep` hits stand: S-18 :40 and sc-issue-command.md:279 are outside every hunk | evidence-moved.md:164 (hunk list), :176-177 (new text); own read R-A; evidence-moved.md:215-219 |
| 2276 | search-scope, I record | 44`, and the hand-off design `issue-watcher-zero-setup-coder-handoff.md:28-40` (S-18). | docs/designs/issue-watcher-zero-setup-coder-handoff.md:28 to :40 at pin 2 same lines | unchanged: cited lines 28 to 40 outside the only hunk | evidence-moved.md:164 (hunk list), :176-177 (new text); own read R-A |
| 2284 | search-scope, I record | stays."), and `issue-watcher-setup.md:336, 564, 565, 572, 575` (the hand duty). The debate verdict `.dev/brainstorms/20261120-pr686-unify/debates/D01/VERDICT.md` item 7 (line 18), read now: "The separ | docs/designs/issue-watcher-setup.md:336, 564, 565, 572, 575 at pin 2: same line numbers and same text (the file's only hunk between the pins is the pure addition at pin 2 lines 715-716, after every cited line) | unchanged: a baseline `git grep` result; the cited setup lines are unchanged at pin 2 (the count over the technical reference is baseline-dated and not re-run) | evidence-moved.md:118 (hunk list); own read R-A |
| 2285 | search-scope, I record | (S-15), `issue-watcher-setup.md:565, 572-575` (S-16), `requirements.md:61` (S-03). | docs/designs/issue-watcher-setup.md:565, 572, 575 at pin 2: same line numbers and same text (the file's only hunk between the pins is the pure addition at pin 2 lines 715-716, after every cited line) | unchanged: cited lines before the only hunk | evidence-moved.md:118 (hunk list); own read R-A |
| 2287 | search-scope, I record | repositories (U-26); the ClickUp destination of #816's alert (U-06). | comment 7301799417 'ClickUp: skipped (no_token)' is about the claim run, not the W8 alert destination (own read R-C) | unchanged: an out-of-reach note; #816 text does not say the destination | own read R-C |
| 2293 | search-scope, I record | finds `SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:515` ("claim session (Claude, Bash tool) runs scripts/orca_worktree.py") and `orchestrator-mode.md:24` ("Workers that edit project files need the | docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:517 at pin 2: 'claim session (Claude, Bash tool) runs scripts/orca_worktree.py:' (R-A) | unchanged: cited baseline line 515 -> :517 at pin 2, same text (the line itself is outside every hunk; hunks h1 and h2 of the technical reference, evidence-moved.md:31-32, mark the claim's `launch` run as retired in other lines) | evidence-moved.md:31-40 (hunk list; none at old lines 318, 709, 2183) |
| 2309 | search-scope, text | #665, #675, #339, #761, #771, #774, #776, #777, #881, #918, #668, #674, #720, #689, #751 and others); Coder total 2 (#515, #516); IronOrca 0 of 0, IronFlow 0 of 0 (`empty`). `"Clay's design"` IronClau | no change | unchanged: a title list of the '655 design' search; no state value | evidence-moved.md:2064, :2072 |
| 2329 | search-scope, U row | \| U-06 \| ClickUp: the destination "A ClickUp message" of #816's alert (`E1-ryan.md:122`), ClickUp tasks of a claim (`clickup_claim.py`, contents not read), the ClickUp side of the Iteration 4 board \| | own read R-C: neither new comment of #816 names the destination | unchanged: UNVERIFIED row; the destination of #816's alert is still unread | own read R-C |
| 2344 | search-scope, U row | \| U-21 \| `WORKER-CONTRACT.md:324`: this was UNVERIFIED in the first draft of gap 18 and is settled by this task (a brief template slot, read 2026-11-29T08:01Z); kept here as a trace \| gap 18 \| done \| | src/superclaude/core/WORKER-CONTRACT.md:380 at pin 2 'Outward actions: none; the coordinator performs every push, PR, comment, install and paid run.' | unchanged: baseline line 324 -> :380 at pin 2, same text | evidence-moved.md:568-574 (hunk list); own read R-A |
| 2352 | search-scope, U row | Spec or Plan claim; read `test_issue_protocol.py:880` \| none: it only prices one option of a labelled recommendation (its cost line); no coverage word of gap 18 rests on it \| | tests/skills/test_issue_protocol.py:898 at pin 2 (R-A) | unchanged: baseline line 880 -> :898 at pin 2, same assertion | evidence-moved.md:1458-1481 (hunk list) |
| 2355 | search-scope, U row | \| U-32 \| whether #788 rewrites WC-6: the statement rests on `stories/901.md:29` ("#788 the WC-6 and never-start-again rules"), while the body of #788 (S-66) names "WC-8, WC-13" and never WC-6 \| gap 12 | #774 part B answered (Part 2 section 4) but the row's UNVERIFIED #788 fact is unaffected | unchanged: UNVERIFIED row; 'the roll-up rests on #774 part B' stays a role statement. Gap 12's coverage reading is Task 3's | evidence-moved.md:2072, :2133-2161 |
| 2362 | search-scope, U row | the runbook lines read (`issue-watcher-setup.md:567`) decide the entry; a template read could only add cover \| | docs/designs/issue-watcher-setup.md:567 at pin 2: same line numbers and same text (the file's only hunk between the pins is the pure addition at pin 2 lines 715-716, after every cited line) | unchanged: cited line 567 before the only hunk | evidence-moved.md:118 (hunk list); own read R-A |
| 2365 | search-scope, U row | \| U-42 \| whether the check of #816 that "covers skipped issues" would show `day_cap` skips: #816's text does not say \| gap 13 \| read #816's done-when and, once built, run `issue-watch status` with a d | comment 7301798993 item 15 and comment 7301799417 do not say whether the check covers `day_cap` skips (own read R-C) | unchanged: UNVERIFIED row; #816's text still does not say | own read R-C |
| 2372 | search-scope, text | - Gap 9 (the one gap rolled up to `fully`): the UNVERIFIED fact is the runtime behaviour at the `Plan approval:` line (U-14). The verdict rests on the quoted criteria 4 and 5 of #776 and on the code a | worker-brief.txt:12 -> :14 (same text); brief.py:78 -> :109 ('lines = [*sections["head"], *marker, *sections[row]]'); tests/issue_pipeline/test_brief.py:281-285 -> :341-345 (same assertions) (R-A) | unchanged: cited baseline lines stand at pin 2 | evidence-moved.md:295-301, :426-427, :1352-1354 |
| 2374 | search-scope, text | - Gap 18 (seven rows `fully (if done as written)`): the UNVERIFIED fact was the context of `WORKER-CONTRACT.md:324` in G18.c4. It did raise a verdict: with the context unread, c4 was `fully`; read now | src/superclaude/core/WORKER-CONTRACT.md:380 at pin 2 | unchanged: `WORKER-CONTRACT.md:324` -> :380 same text; #774 A.4 unchanged | evidence-moved.md:568-574 (hunk list); own read R-A |
| 2381 | search-scope, text | - gap 18: G18.c4 `fully` becomes `partly` (see the spot check); the coverage text, the c4 row, the c4 premise line, the #774 story-mapping mark, the decided-cover line and the slot S18 note were chang | no change | unchanged: a record of an earlier change; no pin 2 effect | evidence-moved.md:2072, :2133-2161 |
| 2385 | search-scope, text | read) and Coder #432. `WORKER-CONTRACT.md` lines 312 to 331 (S-04 holds other lines). | src/superclaude/core/WORKER-CONTRACT.md:368 to :387 at pin 2 (the section 5 coordinator brief template; :380 is the 'Outward actions:' slot) (R-A) | unchanged: baseline lines 312 to 331 -> :368 to :387 at pin 2, same brief template | evidence-moved.md:568-574 (hunk list); own read R-A |

#### end

Rows: 3; `changed`: 0.

| draft line | claim or field | the draft's assertion (quoted, at most 200 characters) | fact at pin 2 (path:line at pin 2, or the GitHub read with its time) | verdict | evidence-file line |
|---|---|---|---|---|---|
| 2398 | end, change log line | - S-144 (`tests/skills/test_issue_protocol.py` and the `tests` search): the search for `next-steps` or `next_steps` in `tests` prints 29 lines (27 in `.py` files plus 2 in `tests/issue_pipeline/fixtur | baseline claim only; no pin 2 value read | unchanged: a baseline-dated search count (29 lines in `tests` at 44e877319); it was not re-run at pin 2 (tests/skills/test_issue_protocol.py has 24 hunks between the pins, so a re-run would not reproduce the count; UNVERIFIED at pin 2) | evidence-moved.md:1458-1481 (hunk list) |
| 2403 | end, change log line | - S-146, S-166 and S-175 (partly re-read in the first pass): finished now. `chains.md` lines 11 to 16 each end in an `/sc:implement` step (re-read lines 9 to 20); `worktrees.md` line 17 holds "`/sc:wo | refs/chains.md:11-16 at pin 2: all six rows end with a `/sc:implement` step (R-B [G14]: 6 of 6) | unchanged: 'chains.md lines 11 to 16 each end in an `/sc:implement` step' still holds at pin 2 (rows 12 and 13 were rewritten by PR #990 but end with '5. `/sc:implement <plan path>`') | evidence-moved.md:934-935 (hunk list), :949-955 |
| 2404 | end, change log line | - S-227 to S-239 added (thirteen sources that had no register row): D07 `VERDICT.md` (S-227), D01 `VERDICT.md` (S-228), `DECISIONS.md` lines 331 and 1241 (S-229), issues #699 (S-230), #665 (S-231), #6 | src/superclaude/core/WORKER-CONTRACT.md:368 to :387 at pin 2 (R-A) | unchanged: `WORKER-CONTRACT.md` lines 312 to 331 of the S-04 note map to :368 to :387 at pin 2, same text | evidence-moved.md:568-574 (hunk list); own read R-A |

#### summary

Rows: 15; `changed`: 0.

| draft line | claim or field | the draft's assertion (quoted, at most 200 characters) | fact at pin 2 (path:line at pin 2, or the GitHub read with its time) | verdict | evidence-file line |
|---|---|---|---|---|---|
| 307 | summary, table row | \| 3 \| Issues don't move between stages. \| still applies \| `partly` \| `planned-scheduled` (#772, the decision); `planned-unscheduled` (#891, the build and chain work) \| #772 question (a); #891 \| owner | #772 board Status Spec, Iteration 3, Pipeline Full Submit, size M (Part 2); the row names no Status | unchanged: state words; #772 stays `planned-scheduled` (Iteration 3; board Status Spec) | evidence-moved.md:2073, :2100 |
| 314 | summary, table row | \| 10 \| No build step through the watcher. \| still applies; G10.c2 `premise stale` in part \| `partly` \| `planned-scheduled` (#772, the decision); `planned-unscheduled` (#891, the build trigger) \| #891 | #772 as above | unchanged: state words as in row 307 | evidence-moved.md:2073, :2100 |
| 315 | summary, table row | \| 11 \| Nothing carries work to the finish. \| still applies; G11.c1 second half only, G11.c3 `premise stale` in part \| `partly` \| `planned-scheduled` (#771); `planned-unscheduled` (#799); #683 and #711 | #771 open, board Status Spec, Iteration 3, 5 comments incl. closeout 7304005301 for PR #978 (not_done: 'Only the design document is merged. The rule in the worker contract and its tests are not built') (Part 2) | unchanged: the row repeats gap 11's `state` field (#771 `planned-scheduled`); #771 is still Iteration 3 (Status Spec). Gap 11's state is Task 3's; this row follows it | evidence-moved.md:2064, :2098, :2114 |
| 316 | summary, table row | \| 12 \| Workers that die wait for a person. \| still applies in part (`premise stale` in part) \| `partly` \| `planned-scheduled` (#774 part B); `planned-unscheduled` (dependants #793, #788, #869) \| #774 | #774 part B answered 2026-12-01T05:19:42Z (comment 7301654958); #774 board Status Plan, Iteration 3 | unchanged: the row repeats gap 12's `state` field; #774 part B is `planned-scheduled` as written. Gap 12's state, coverage and `differs` are Task 3's; this row follows them | evidence-moved.md:2072, :2133-2161 |
| 317 | summary, table row | \| 13 \| Throughput is low. \| still applies in part; G13.c1 `premise stale` \| `not at all` \| `none` for G13.c2 to G13.c4; G13.c1 `built` (Coder PR #526, outside the roll-up) \| none (no owner issue); #77 | #774 owner role unchanged (Part 2) | unchanged: role statement ('#774 A.8 owns the IronClaude docs side of G13.c1'); #774 unchanged | evidence-moved.md:2072, :2133-2161 |
| 319 | summary, table row | \| 15 \| Silent skips and a hidden stop. \| still applies for G15.c1 to G15.c3; G15.c4 `premise stale` \| `partly` \| `planned-scheduled` (#816); `planned-unscheduled` (#775 option (b)); `none` for G15.c2; | #816 Iteration 3, Status Spec (Part 2) | unchanged: state words (#816 `planned-scheduled`); still Iteration 3 | evidence-moved.md:2099 |
| 322 | summary, table row | \| 18 \| Docs out of date \| still applies; G18.c2 partly stale \| `partly` \| `planned-scheduled` (#774, #772); `planned-unscheduled` (#823, the runbook twin of G18.c6) \| #774 (G18.c1, c2, c4, c5, c6); #7 | #774 and #772 on Iteration 3; #823 unchanged (Part 2) | unchanged: state words (#774, #772 `planned-scheduled`; #823 `planned-unscheduled`); owners unchanged | evidence-moved.md:2072, :2133-2161; evidence-moved.md:2073, :2100 |
| 336 | summary, differs line | - Gap 3: #891 and #772 (761.md:33, 761.md:34), `partly`, differs: "Each problem is a question for the owner, not a verdict." | #772 body not reported as edited (Part 2) | unchanged: a 'differs' quote of #772's body ('Each problem is a question for the owner, not a verdict.') | evidence-moved.md:2073, :2100 |
| 342 | summary, differs line | - Gap 10: #891 and #772 (761.md:33, 761.md:34), `partly`, differs: "Each problem is a question for the owner, not a verdict." | #772 as above | unchanged: a 'differs' quote of #772's body | evidence-moved.md:2073, :2100 |
| 343 | summary, differs line | - Gap 11: #771 (761.md:43), `partly`, differs: "These are questions and options, not decisions about how Ryan's work should change." | #771 body not reported as edited; its Status is Spec and the design is merged (#978, #987) | unchanged: a 'differs' quote of #771's body ('These are questions and options, not decisions about how Ryan's work should change.'); gap 11's own mark is Task 3's | evidence-moved.md:2064, :2098, :2114 |
| 344 | summary, differs line | - Gap 12: #793 (761.md:44), `not at all` as owner of either sub-claim, differs: "Nothing in this item is built yet."; #901 (761.md:45), `not at all`, differs: "Assumption: do not type into a busy, unk | comment 7301654958 records the answer to part B (Part 2 section 4) | unchanged: the #774 mark quotes E1-ryan.md:388 ('This part needs Ryan's answer at the start of the story ...'), a quote that stays accurate; gap 12's own `differs` mark is restated by Task 3 and this line follows it | evidence-moved.md:2147-2155 |
| 345 | summary, differs line | - Gap 13: #816 (761.md:47), `not at all`, differs: "What to build: make `issue-watch status` read the audit log and exit non-zero after three consecutive cycles that end with exit 3, 4, 5, 6 or 7, and | comment 7301799417 repeats the W8 sentence (own read R-C) | unchanged: a 'differs' quote of #816's body; no state value | own read R-C |
| 346 | summary, differs line | - Gap 14: #816 (761.md:47), `not at all`, differs: "What to build: make `issue-watch status` read the audit log and exit non-zero after three consecutive cycles that end with exit 3, 4, 5, 6 or 7, and | as row 345 | unchanged: a 'differs' quote of #816's body; no state value | own read R-C |
| 347 | summary, differs line | - Gap 15: #816 (761.md:47), `partly`, differs: "What to build: make `issue-watch status` read the audit log and exit non-zero after three consecutive cycles that end with exit 3, 4, 5, 6 or 7, and cho | as row 345 | unchanged: a 'differs' quote of #816's body; no state value | own read R-C |
| 350 | summary, differs line | - Gap 18: #774 (761.md:46), `fully` for the sentences if done as written (`partly` for G18.c4), capped to `partly` by K-6, differs: A.4 lists three of the four live lines of G18.c4 (`WORKER-CONTRACT.m | src/superclaude/core/WORKER-CONTRACT.md:380 at pin 2 'Outward actions: none; the coordinator performs every push, PR, comment, install and paid run.' | unchanged: the mark names `WORKER-CONTRACT.md:324` as the fourth live line; :324 -> :380 at pin 2, same text | evidence-moved.md:568-574 (hunk list); own read R-A |

## Changed rows, one line each (what a later task must correct)

- gap-14, draft line 1573 (coverage (decided cover display)): gap-14 `decided cover` #816 paragraph, add the pin 2 read (four comments: 7301798993 accuracy check out_of_date, 7301799417 claim summary; updated_at 2026-12-01T05:28:00Z) beside 'both comments'
- gap-14, draft line 1577 (coverage (search block)): gap-14 search block, the 'Read in full for this entry' sentence, add that #816 has four comments at 2026-12-01T08:34:24Z (the two new ones are an accuracy check and a claim summary). #774, #772 and #755 appear only as titles in the keyword filter (no state value)
- gap-14, draft line 1586 (coverage (search block)): gap-14 search block board-fields line, add the pin 2 board read (Status Spec, Iteration 3, Pipeline Full, no size, assignee ironbelly)
- gap-14, draft line 1597 (cover items): gap-14 cover items, #816 row, add the pin 2 values beside the dated ones
- gap-15, draft line 1665 (coverage (decided cover display)): gap-15 `decided cover` #816 paragraph, add the pin 2 read (four comments; the two new ones, 7301798993 and 7301799417, say nothing about skipped issues or the label, grep of 2026-12-01T09:01:25Z)
- gap-15, draft line 1669 (coverage (search block)): gap-15 search block 'Read in full for this entry': add the four-comment state. '#755' appears in the line only as a matching-lines read (no state value)
- gap-15, draft line 1681 (coverage (search block)): gap-15 search block board-fields line, add the pin 2 board read
- gap-15, draft line 1689 (cover items): gap-15 cover items, #816 row, add the pin 2 values beside the dated ones
- gap-16, draft line 1783 (cover items): gap-16 cover items, #949 row, add the pin 2 values and the closeout comment beside the dated ones
- gap-17, draft line 1851 (coverage (search block)): gap-17 search block board-fields line, add the pin 2 board read for #818
- gap-17, draft line 1871 (cover items): gap-17 cover items, #818 row, add the pin 2 values and the accuracy check (comment 7305161621, out_of_date; item 4: the 'second approver is refused or flagged' claim 'changed (conflicts with built behaviour)') beside the dated ones
- gap-17, draft line 1896 (conflicts): gap-17 `conflicts` field, K-4 sentence, add the pin 2 re-read of #818 (updated_at 2026-12-01T08:19:13Z; comments 7305161621 accuracy check and 7305162098 claim summary) and keep #753's. the draft's `cli.py:329` in the same line (issue_pipeline/cli.py) is unchanged (:506 at pin 2)
- gap-18, draft line 1914 (premise): gap-18 premise, add a pin 2 re-read sentence (the changed files with their pull requests #965, #966, #967, #968, #977, #988, #990; #772's new updated_at and Status Spec); keep the pin 1 sentence
- gap-18, draft line 1943 (coverage): gap-18 per-sub-claim reasons, the #772 bullet, add the pin 2 Status and updated_at beside 'Status Backlog'. The cited `test_issue_protocol.py:878 to :880` map to :896 to :898 at pin 2, same assertion
- gap-18, draft line 1964 (cover items): gap-18 cover items, #772 row, add the pin 2 values beside the dated ones
- gap-18, draft line 1980 (remaining): gap-18 remaining bullet 'Lines made out of date after the baseline', restate '#772 ... last updated on 2026-11-26' as 'last edited and last commented 2026-11-26; updated_at 2026-12-01T07:52:23Z by project events'
- gap-18, draft line 1999 (re-check when): gap-18 `re-check when`, add the pin 2 line and add 'at pin 2' for the zero-setup design (amendment of PR #968, note for issue 949) to the fired list
- conflicts, draft line 2061 (conflicts, K read log): Task 8 adds a pin 2 read line for #774 (3 comments, updated_at 2026-12-01T05:19:53Z)
- conflicts, draft line 2064 (conflicts, K read log): Task 8 adds a pin 2 read line for #772
- conflicts, draft line 2066 (conflicts, K read log): Task 8 adds a pin 2 read line for #771
- conflicts, draft line 2068 (conflicts, K read log): Task 8 adds a pin 2 read line for #818
- conflicts, draft line 2096 (conflicts, K-1): restate the K-1 answer owner bullet with the recorded answer and the pin 2 lines (A :174, :177, :179; B :359)
- conflicts, draft line 2100 (conflicts, K-1): restate this K-1 bullet so only the budget and the contract rewording remain open
- conflicts, draft line 2169 (conflicts, K-6): restate this K-6 bullet so that only the meaning of Full (#772 (d)) and the runbook contradiction remain open

## For Task 8: `conflicts` rows to restate, and `search-scope` rows

- K-1 (draft lines 2096 and 2100, answer owner and 'what the owner must decide'): `changed`. The K-1 index row (2049) stays correct as to the role; restate the detail with the recorded answer of comment 7301654958 and the pin 2 lines of the contract (side A :174, :177, :179; side B :359, the rewording of that line is not in the pin 2 text).
- K read log (2061 #774, 2064 #772, 2066 #771, 2068 #818): `changed` (dated values); add one pin 2 read line for each (Part 2 values).
- K-6 (2169): `changed` ('what the owner must decide' lists #774 question 4, which is answered).
- K-3, K-4, K-5, K-7 and the K-2 detail: no `changed` row. Notes for Task 8: K-4 side A (2127) should gain #818's accuracy check item 4 (comment 7305161621); K-5 (2140, 2141) must be restated only after the design of PR #987 is read (UNVERIFIED: the design file; the body says closeout is asked of the person and never run unasked).
- `search-scope`: every covered row is `unchanged`; the U rows (U-06, U-21, U-29, U-32, U-42) stay as they are; U-18 (draft line 2341, not a match of this scan) is UNVERIFIED still, with a lead: comment 7301775446 item 11 of #771 says the named surfaces can be ruled out statically. Rows 2229 (grant-row counts) and 2398 (`end`, S-144 count) are baseline-dated counts that a pin 2 re-run would not reproduce; they are `unchanged` as baseline statements.

## Lines I could not decide

- None undecided. UNVERIFIED notes carried: (1) the design file changed by PR #987 (K-5 rows 2140, 2141); (2) the content of the four comments of #949, #950 and #755 other than the closeout heads quoted in Part 2 (none of my rows rests on them); (3) `docs/designs/issue-watcher.md` lines (not a moved path) were not re-read beyond the pin 2 greps [G5], [G6].

## New sources without a register row

Kinds and reasons only; pass D numbers the rows (from `S-255`).

- Pull request, IronClaude #968 (merge `54c4440c3ca0e366cc80448e38c91cb04aae0d74`, 2026-12-01T07:18:11Z): credits the pin 2 changes of S-16, S-17, S-18, S-109, S-216, S-217, S-139, S-135, S-93, S-13, S-80, S-04, S-140, S-218, S-143, S-81 in gaps 16, 17 (cli.py shifted) and 18 (rows 1914, 1917, 1980, 1999) and in K-6.
- Pull request, IronClaude #987 (merge `488b1dda8dc1b39c30c3cefa7b7da0814eb8f369`, 2026-12-01T08:15:47Z) and #978 (merge `4de943f2548fa7e88582ee2957aa4ef9982e88e9`): the design for #771, bearing on K-5 (rows 2140, 2141) and on the summary rows 315 and 343.
- Pull requests #965, #977, #988, #990, #966, #967, #981 (merge SHAs in `evidence-moved.md:2028-2045`): cited only through the paths they changed; a later task that credits a contract or claim.md change to one of them needs the row.
- Comments (kind: issue comment, repo IronClaude): #774 7301654958 (the owner's four answers; cited by rows 2096, 2100, 2169), #816 7301798993 and 7301799417, #818 7305161621 and 7305162098, #771 7301775446 and 7301775856, #949 7304006570, #950 7304007708 and #755 7304002857 and 7304004120 (closeouts, quoted in Part 2). Why: later tasks that restate gaps 14, 15, 17 and K-4 cite the #816 and #818 comments; K-1 cites 7301654958.

