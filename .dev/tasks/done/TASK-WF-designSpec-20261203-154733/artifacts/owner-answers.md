# Owner answers recorded for the issue 706 stage 2 plan

Source: two owner answers relayed by the coordinator in this session on 2026-12-03 (chat messages to the worker). Not yet written on issue 706 by this worker, because only the coordinator writes to issues.

First answer (final): the dashboard does NOT read Orca directly; it reads the sweep report. Q1 = option (a), the sweep's JSON plus additive keys, saved as a file beside the report that the observer reads. Q2 = yes. Q3 = yes. This reverses ruling D1 on issue 409.

Second answer (verbatim from the coordinator): "Owner answers (via coordinator) for 706. Q4: option A, a scheduled job. Checked local config: crontab runs only 'superclaude sweep ledger' every 30 minutes; 'sweep run' is not scheduled. Chosen cadence: run 'superclaude sweep run' every 10 minutes from cron (same flock pattern as the ledger job), and set the stale limit (--sweep-max-age) to 20 minutes, two intervals. Validation: one sweep run on this host took 47 seconds, well under the interval; WC-16 caps the coordinator's own sweeps at one per 5 minutes and the coordinator sweeps about every 11 minutes, so a 10-minute schedule keeps the report fresher than either. The owner notes a coordinator is always running. Note: that run classed all 201 sessions as 'could not determine'; do not fix it here, mention it in the pull request. Q5: unchanged (say the view cannot open sessions). Q6 and Q7: include both recommendation text and watcher state, read-only, but collapsed by default: each item shows a short line and can be expanded and collapsed by keyboard navigation in the dashboard (a collapsible section), never all shown at once by default. Build every remaining task with these answers, then /sc:pr-submit --monitor 3."

| Question | Answer | Effect |
|---|---|---|
| Q1 data source | (a) the sweep's version 1 JSON plus additive keys, saved as a file | the join, the sweep group and the export rules are built |
| Q2 may the observer read one local file | yes | the reader exists (stage 1) |
| Q3 dimensions as JSON keys | yes | `detail.dimensions` exists (stage 1) |
| Q4 who runs the sweep and how often | a scheduled job: `superclaude sweep run` every 10 minutes, `flock -n`; stale limit 20 minutes (1200 seconds) | `--sweep-max-age` defaults to 1200 seconds; the guide gives the cron line; no crontab is edited by this change |
| Q5 opening a session | unchanged: the view says it cannot open sessions | one line in the row detail |
| Q6 and Q7 recommendation text, watcher state, read-only boundary | include both, read-only, collapsed by default, expand and collapse by keyboard | two collapsible items in the row detail; read-only means no action path, no new Orca command, stable ids only |

Third answer (verbatim from the coordinator, 2026-12-03, on the file-count problem a review found: the reader gives up above 5000 files and a 10-minute schedule writes 288 files a day): "Coordinator, owner decision on the file-count blocker: do NOT raise the limit. Use current file plus history. (1) After each successful run the sweep writes a fixed latest.json in full to a temp file and swaps it in atomically (rename), so the dashboard never reads a half file. (2) The dashboard reader reads latest.json directly and no longer scans the folder for the newest file. (3) The sweep keeps 1 hour of timestamped report history and deletes its own reports older than that after each successful run; make the retention a single constant so it can be raised later for debugging. The never-overwrite rule for timestamped reports stays. PR 1151 is already MERGED (16:04), so the reader change goes into the stage 2 PR. Update the plan, run one more re-review (owner-approved extra cycle); if it passes with no blocker, build all tasks and open the stage 2 PR with /sc:pr-submit --monitor 3. If a blocker remains, stop and report."

| Third answer | Effect |
|---|---|
| current file plus history | Task 1 (sweep writes `latest.json` by rename, trims its own reports older than one constant, 3600 seconds) and Task 2 (the reader reads `latest.json` directly, the folder scan and the 5000-file limit are removed) |

Planner's reading, not an owner answer: "recommendation text" is the sweep's own "next inspection" sentence per rule; "watcher state" is the ask relay's last complete scan and its overdue flag from the sweep file. The owner can redirect either.
