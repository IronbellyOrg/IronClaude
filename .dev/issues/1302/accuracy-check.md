## Accuracy check for #1302

**Verdict:** out_of_date

Checked against `origin/integration` at `842234ac71128c71f59fb5c4110ffa6281ca3cc9`, after fetching origin, and the pull requests merged since the issue was opened (11 strictly after creation; list truncated: no). The scout's date-only search returned 24 PRs, including 14 merged earlier that day; the refreshed search returned 25, adding #1313. All listed scopes were checked for relevance. Issue #1302 had no comments at this check.

The wording bug remains unfixed. The stale parts are the pending merge prerequisite, parent issue state, worktree-only evidence references and two precise test line citations. The merged evidence also contains later reply probes that the filing's R1-based account does not describe.

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "The contract requires listing sessions through Orca or ListAgents" at `WORKER-CONTRACT.md:391` | still true | `src/superclaude/core/WORKER-CONTRACT.md:391` still says "MUST list sessions (Orca or ListAgents), find the open coordinator session of that project". #1307 changed this file elsewhere, not WC-18. |
| 2 | "permits human fallback after a reasonable wait" at `WORKER-CONTRACT.md:395` | still true | `src/superclaude/core/WORKER-CONTRACT.md:395` retains the exact phrase. Line 398 expressly fixes no duration, wake-up behaviour, discovery command or permission-mode behaviour. This is not an existing numeric timeout. |
| 3 | "The guide and its plugin mirror repeat both" at lines 387 and 391 | still true | `src/superclaude/core/HOW-WE-WORK.md:387,391` and `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md:387,391` contain both clauses; each has the disclaimer at line 392. All three rule files still exist. |
| 4 | "tests/skills/test_worker_contract.py:729" pins discovery | changed | The phrase is at `tests/skills/test_worker_contract.py:730`, in `RULE_PHRASES["peer-first-discovery"]`; line 729 is the opening list bracket. This location was already 730 in #1307's first-parent base; #1307 did not change this pin. |
| 5 | "tests/skills/test_worker_contract.py:788" pins reply fallback | changed | The phrase is at `tests/skills/test_worker_contract.py:789`, in `RULE_PHRASES["peer-human-fallback-no-reply"]`; line 788 is `None`. This location was already 789 before #1307. |
| 6 | "tests/core/test_how_we_work_routing_table.py:1005" pins discovery | still true | `_PEER_CLAUSES["peer-first"]` at `tests/core/test_how_we_work_routing_table.py:1005` still pins the old route. |
| 7 | "tests/core/test_how_we_work_routing_table.py:1018" pins reply fallback | still true | `_PEER_CLAUSES["fallback-no-reply"]` at `tests/core/test_how_we_work_routing_table.py:1018` still pins "no reply arrives after a reasonable wait". Four phrase pins still need updating together if both clauses change. |
| 8 | "Wait until #1091's evidence files are merged"; "merge status was not checked"; parent "OPEN" | changed | #1303 merged the six evidence documents at merge commit `07f379055`; #1091 is CLOSED, closed at `2026-12-11T18:19:30Z`. The pending-merge prerequisite is satisfied. Use the repository's `docs/designs/peer-coordinator-*.md`, not the old issue worktree. Closure did not make the inconclusive checks conclusive. |
| 9 | "discovery ... stating a route before its inconclusive check" and "reasonable-wait text ... open or example ... not ... fixed duration" | still true | Merged `docs/designs/peer-coordinator-checks.md:84-87` makes exactly this distinction. Its explicit follow-up at line 195 targets discovery; #1302 additionally requests a wait-clause clarification, which should not be silently dropped. |
| 10 | "discovery, reply wake-up, permission-mode and hook checks as inconclusive"; "no reply-wait duration was found" | still true; evidence expanded | `docs/designs/peer-coordinator-checks.md:9-13,36-39` still lists those four as inconclusive. Latest reply record is now PCC-W-R3, not just R1: `docs/designs/peer-coordinator-reply-wakeup-check.md:232-250` records foreground-shell delivery only after return, but no Orca-wait or Monitor observation; F4 still gives no reply duration. An idle receiver was observed, not all wake-up cases. |
| 11 | "requires a later rule to cite qualifying findings, and excludes inconclusive records as a basis for asserted behaviour" at index lines 212-214 | changed location; substance still true | The citation interface is now `docs/designs/peer-coordinator-checks.md:216-218`; lines 212-214 are the later-record addendum. An observed finding inside an inconclusive record is expressly not a basis for new behavioural rule text. |
| 12 | "Preserve the other peer-question safeguards" at contract lines 392-396 | still true | `src/superclaude/core/WORKER-CONTRACT.md:392-396,410-412` still requires read-only questions, no peer write instructions or approval, answers treated as data, unchanged supervision, receiving-side refusal, and confidentiality/identity checks. Preserve them and the three disclaimers. |

The environment paragraph describes the filing session, not the current branch or a package-version claim. The under-100-lines limit, implementation sequence and desired test results are labelled proposals or assumptions, not completed work. This check does not convert them into an approved plan or claim any test passed. The named lint and sync targets exist; validation outcomes remain Not known yet for this fix.

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #1303 | docs(designs): evidence records for the peer coordinator checks (issue 1091) | `docs/designs/peer-coordinator-checks.md`, `docs/designs/peer-coordinator-discovery-check.md`, `docs/designs/peer-coordinator-reply-wakeup-check.md`, `docs/designs/peer-coordinator-permission-modes-check.md`, `docs/designs/peer-coordinator-hook-feasibility-check.md`, `docs/designs/peer-coordinator-real-prompt-check.md` | Directly relevant: merged the prerequisite evidence, including R2/R3 reply and mode records. No rule or test fix. Commit `9729251d1` and merge diff confirm all six files despite API file-list truncation. |
| #1307 | feat(closeout): release the finished worker's terminal after a done closeout | `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py`; closeout command, skill, result, settlement script, docs and tests | Shared-file overlap only. Commits `f860a848f` and `2b21aae46` change O9, closeout and terminal settlement plus later test sections. Neither WC-18 clause nor either peer pin changed. Preserve these unrelated changes. |
| #1314 | issue-watch discovery counts | Watcher audit/CLI/cycle, watcher tests and setup/design documentation | Unrelated: watcher candidate counts, not peer coordinator discovery. |
| #1312 | worker Stop guard enforce mode | Worker-stop hook, hook registration/tests and orchestration/freshness documentation | Unrelated to these clauses; no relevant rule/pin edit. |
| #1311 | pr-submit frozen head | PR-submit FSM, command/skill/state-machine, user documentation and PR-submit tests | Unrelated: no WC-18 wording or pin change. |
| #1310 | recurring job lifecycle tests | Lifecycle test helpers/tests and lifecycle documentation | Unrelated: recurring-job launch coverage, not peer discovery/reply wording. |
| #1308 | reflect type annotation | `tests/cli/reflect/test_ensemble_stub_integration.py` | Unrelated test annotation. |
| #1306 | branch protection decision record | Branch-protection decision/docs and `tests/docs/test_private_repo_protection_decision.py` | Unrelated repository policy documentation. |
| #1304 | backward transcript scan | Sweep models/probes/report, sweep tests and command documentation | Unrelated ask-transcript scanning; no peer rule/pin change. |
| #1295 | research report check | `.dev/` material only in the merge diff; no non-`.dev/` paths | No edit to WC-18, either test file, or the merged peer evidence. |
| #1313 | helper-sized Pragmatic style (added after scout) | Output styles, pragmatic helper/hook, installer, Makefile, tests and associated docs | Unrelated helper-output fix; included in the checked integration tip. |

The remaining 14 PRs in the scout's date-inclusive result all merged before #1302 was created: #1300 and #1291 (sweep asks/join), #1299 and #1293 (watcher gap records), #1297/#1294/#1292 (closeout documentation/protocol), #1290/#1287/#1286/#1283 (staging/release identity and safety files), #1289 (ccsession tab mapping), and #1288/#1280 (observer evidence). Their changed scopes were reviewed; none constitutes a post-filing fix of these two clauses or four pins. Generated task/evidence material is not an implementation of WC-18. Large-PR API file lists were supplemented with merge diffs for #1303, #1307 and #1295.

Static follow-up analysis: [analyze-core.md](analysis/analyze-core.md). No source edit, live peer probe, test run, staging, commit or GitHub write was performed.

<!-- sc:issue:accuracy-check -->
