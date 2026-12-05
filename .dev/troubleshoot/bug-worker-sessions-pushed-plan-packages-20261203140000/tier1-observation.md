# Tier 1 observation: what the two workers did (from their session transcripts)

Provenance. Parent-collected from two session transcripts, read as data and never executed:
- issue-881 worker: `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-881/0bdaec2a-51b9-475c-89c1-de4615094636.jsonl` (5496 lines), digest `transcripts/881-digest.md`
- issue-706 worker: `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-706/ccd9cb0a-c8e3-4aee-a266-c1208f374c60.jsonl` (9483 lines), digest `transcripts/706-digest.md`
- digest tool: `tools/extract_transcript.py` (keeps user prompts, Skill calls, Bash commands, Agent calls, file writes, PR links, route results, and assistant text only when it matches a keyword list). Digest line ids `L<n>` are transcript line numbers (1-based) and can be re-read.
- Limits: assistant reasoning ("thinking") blocks are not in the transcript text (one stub only), so a worker's reasons are not recorded; assistant text outside the keyword filter was not digested, so the absence of a remark is not proof it was never made.

## Worker 881 (session started 2026-12-03T09:23:10Z, launched at level full with the submit block)

| Transcript line / time | Event |
|---|---|
| L15, 09:23:10 | First prompt: "Read .dev/issues/881/launch-prompt.md and follow it." |
| L70, 09:23:23 | `sc:workflow @.dev/issues/881/issue-summary.md` |
| L561, 09:32:16 | `sc:reflect-protocol --mode pre` (full tier 2 review of the first plan) |
| L1206, 09:54:44 | `remediate.py route --blocking 6 --label-high 6 --medium 11` -> `{"route": "regenerate", "forced": false}` (L1210) |
| L1422, 10:09:29 | `remediate.py route --blocking 10 --label-high 5 --medium 11 --regenerated-already` -> `{"route": "escalate", "forced": false}` (L1426) |
| L1454-1455, 10:09:46-47 | Worker: "Now the single `mark` call: regenerate route, review FAIL, open blockers." Runs `remediate.py mark ... --review-fail --open-blockers D1,D2,D3,D4,D5,R2-01,R2-02,R2-03,R2-07,R2-08 --fix-cycles 0` |
| L1490, 10:10:15 | PR list check for the branch (step 1 of the submit block) |
| L1516, 10:10:26 | `git add .dev/tasks ...` then `git commit` |
| L1543-1544, 10:10:40 | Worker: "Branch is level with origin/integration plus my one commit. Pushing the feature branch." push |
| L1570, 10:10:53 | `sc:pr-submit --monitor 3 --head ironbelly/issue-881 ...` (PR 1129 opened, PR-LINK at L1641, 10:11:18) |

Interval from the `escalate` result to the pull request call: 84 seconds. No text in the digest shows the worker weighing the FAIL against publishing.

| L1828, 11:59:56 | USER: "Owner order (relayed by the coordinator): pull request 1129 ... was merged by the owner, but its review found 10 blocking defects. Next step: start a fresh branch off origin/integration, run /sc:workflow --revise on the merged plan package with the 10 fixes in its rereview report, review the revised plan again, and open it as a new pull request through /sc:pr-submit --monitor 3. Keep option (a) for --as ... Do not implement. Never merge." The order does not say "surgical" and has no "unless the review fails" condition. |
| L1884, 12:01:06 | Worker invokes `sc:workflow --revise ...095536 --review .../rereview-report.md --remediate surgical`: the forced `surgical` is the worker's own argument. Route result at L1941: `{"route": "surgical", "forced": true}` with 10 blockers |
| L2470, 12:20:25 | `sc:pr-submit --monitor 3 --head ironbelly/issue-881-r2` (PR 1132, PR-LINK L2530) |
| L2660, 12:33:16 | Worker's closing table: "The plan still fails its own review, with 6 open blocking findings. You decide who repairs it." |
| L2664, 12:47:04 | A user-typed command `/sc:workflow --revise ...121217 --review .../rereview-cycle2.md` (no `--remediate`), author not recorded |
| L2707, 12:47:25 | route result `regenerate` (6 blockers, fresh run, no `--regenerated-already`) |
| L3138-3143, 13:02:55 | `route --blocking 8 --label-high 3 --medium 7` without `--regenerated-already` -> `regenerate` (a new run again resets the flag) |
| L3388-3392, 13:19:37 | `route --blocking 6 --label-high 4 --medium 12 --regenerated-already` -> `escalate`, `mark` FAIL |
| L3841-3845, 13:30:15 | `route --blocking 3 --label-high 3 --medium 5 --regenerated-already` -> `surgical` (not forced) -> the passing package 133034 |

## Worker 706 (session started 09:16:55Z, launched at level full with the submit block, stage spec)

| Transcript line / time | Event |
|---|---|
| L1362, 09:51:15 | spec stage `sc:pr-submit` (PR 1126, design) |
| L2896, 11:59:58 | USER: "Owner order (relayed by the coordinator): your design pull request 1126 was merged ... Proceed to the next stage, plan: start a fresh branch off origin/integration and run /sc:workflow on the merged design with --depth standard --handoff none, then review the plan. Keep two owner points open ... Open the plan as a pull request through /sc:pr-submit --monitor 3. Do not implement. Never merge." No condition on the review result. |
| L4409, 12:34:59 | `route --blocking 9 --label-high 0 --medium 11` -> `regenerate` (L4414) |
| L5259, 13:01:24 | route -> `escalate` (second review: 6 open blockers M2-01..M2-06); `mark` FAIL |
| L5332, 13:02:08 | `git commit -F /tmp/commit-msg-706-plan.txt` |
| L5361-5390, 13:02:17-28 | rebase, push of `ironbelly/issue-706-plan` |
| L5444, 13:02:53 | `sc-pr-submit-protocol ... --title "docs(plan): plan for the observer follow-up of issue 706 (review verdict FAIL)"`; the worker wrote the FAIL into the title and body |
| L6622, 13:32:28 | route -> `escalate` again (after a third plan, 4 blockers) |
| L6695, 13:33:50 | USER: "Coordinator: yes. Fix the four blockers on a copy, re-review once, and if it passes run /sc:implement on Tasks 1 to 5 only, then /sc:pr-submit --monitor 3. The three DECISION NEEDED lines stay with the owner. If the re-review fails, stop and report." |
| L6740, 13:34:02 | route `{"route": "surgical", "forced": true}` (forced by that order's "on a copy") |
| L7116, 13:41:33 | USER: "... re-review once, and if it passes build Tasks 1 to 10 ... then /sc:pr-submit --monitor 3. If it fails again, stop and report." |
| result-impl.md | The worker stopped before `/sc:implement` and pushed nothing: "stopped before /sc:implement as ordered (re-review failed)" |

## What the transcripts establish

1. Both first submissions followed an `escalate` result within about 90 seconds, with no sign of a check of the contract's `review_verdict` between them.
2. Worker 881's first push was driven by the launch prompt's submit block (the order of the steps in that prompt matches the transcript order). Worker 881's second push (1132) and worker 706's plan push (1137) were driven by coordinator-relayed owner orders that said to open a pull request and carried no stop condition on the review result.
3. The forced `surgical` route of 1132 was typed by the worker, not ordered. The forced `surgical` of 706's fourth plan was ordered ("fix ... on a copy").
4. When the order carried an explicit stop condition ("If the re-review fails, stop and report", 706 at 13:33:50 and 13:41:33), the worker stopped and pushed nothing.
5. The 881 chain regenerated across separate runs (12:47, 13:02): the once-per-run flag reset each time, as the transcripts show (`route` called without `--regenerated-already` at L2707 and L3138).
