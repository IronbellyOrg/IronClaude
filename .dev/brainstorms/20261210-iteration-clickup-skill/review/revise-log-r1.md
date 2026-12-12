# Revision log r1: owner answers and reuse review items 2 to 7

Brief: review/revise-brief-r1.md. Single editor. Files edited: design-spec.md, design-checks/added-by-design.json, design-checks/check_design_vs_requirements.py (only where a check needs it).

## Backups

- review/design-spec-before-r1.md (copy of design-spec.md before this revision)
- review/added-by-design-before-r1.json
- review/check_design_vs_requirements-before-r1.py
- Baseline check before any edit: `Result: PASS`.

## Verification reads

All read on 11 December 2026 (the dates in the design stay as written by the brief: 11 December 2026).

- Reuse review `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/reuse-review-clickup-skill-result.md`, read whole (sections 2.1, 2.3, 2.5, 3, 5, 6 as the brief names).
- `D/result.md`, the six questions of its section 3.
- The design, read whole before any edit.
- `~/.claude/skills/agent-work-report-protocol/scripts/clickup.py` (433 lines), read lines 1 to 310 and every `call(` line: header line 12 "shapes VERIFIED live 2026-10-30 against workspace 14226392"; `call()` lines 57 to 89 (waits for `X-RateLimit-Reset` when `X-RateLimit-Remaining` is 0, lines 72 and 73, and on a 429, lines 76 to 78; retries only a GET after a 5xx or network error, line 65; comment lines 63 and 64 say a 429 is retried for every method); `wait_for_reset()` lines 92 to 97 (reset minus now plus 1 second, 60 when unreadable, between 1 and 65); `finished()` lines 100 and 101 (`date_closed` set or `status.type` in `done`, `closed`); `member_names()` lines 118 to 124 (`GET /v2/team` members); `sweep()` lines 127 to 136 (`last_page` flag decides, a short page only when the flag is absent); `comments_since()` lines 139 to 151 (newest first, 25 per page, `start` and `start_id`); fields `top_level_parent`, `parent` line 232, `status` line 251, `creator` line 256 and 309; line 301 comment (448 done tasks came back as open); line 302 `include_closed=false&subtasks=true`, line 304 `include_closed=true&subtasks=true`; its only POSTs open a chat channel and send a chat message, lines 395 to 403 read (line 400 the channel, line 402 the message). No `GET /task/{id}` and no `GET /list/{id}` call exists in that file.
- `~/.claude/skills/agent-work-report-protocol/scripts/common.py`: line 17 reads the skill's `config.json` at import time (why the parity test loads `clickup.py` with a stand-in `common`).
- `scripts/merged_pr_log.py` lines 530 to 569: `make_clickup_put()` lines 540 to 562, a PUT-only client, timeout 60, no retry, `raise ... from None`. Confirmed as the third client.
- `src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py` lines 70 to 209: `request()` lines 104 to 133, `_retry_after` lines 97 to 101, the page loop and empty-page stop lines 184 to 206.
- `src/superclaude/cli/issue_watch/record.py`: `FileStore.lock()` line 456, an exclusive `flock` at line 478, released line 492.
- Planning design (current text, revisions up to 3g in its review line): `worker` verb line 461; library list lines 466 to 476 (`lib/gh.py` line 470 with `set_approved()`, `lib/state.py` line 471 with `slug()`); pointer files line 503; guard preflight lines 507 to 514; install hashes line 516; run lock lines 49 and 423 ("one exclusive run lock, moved only by `--take-over`", kind not stated); config pointer DV8 line 246; result block "one root key, exactly nine keys" line 789 (no WC-4 contract written by the planning skill); D23 and DV10 (lines 55 and 74: the review loop runs on `superclaude review`); `clickup_skill` and `publish_skill` config rows (section 6). The design's existing PLAN-DESIGN line citations are of revision 3e; the current planning text has moved lines (for example the preflight is now lines 507 to 514, not 475 to 482). New text of this revision cites the planning design by section and paragraph name where it can; the old citations were left as they are (out of scope, noted below).
- `brainstorm/merged-requirements.md`: `test_worker_preflight_parity.py` is a REQ name (lines 584 and 698 region), and `lib/worker.py` is a REQ name; both must stay accounted for by the check.
- Planning check script `20261209-iteration-planning-skill/design-checks/check_design_vs_requirements.py` read whole, for the `removed_templates` pattern.

## Changes per section

A line-diff against `review/design-spec-before-r1.md` shows changes in the header and sections 2, 4 to 19; sections 1 and 3 are unchanged, and the 19 headings are unchanged. File length 1,297 to 1,334 lines.

- **Header, review state (line 7).** One sentence added: revision r1 applied (owner's working assumptions, reuse review items 2 to 7), log and backup paths, needs its own small independent review, none done yet. It names sections 4, 5, 13, 14, 15 and 19, plus "the lines of sections 2, 6 to 12 and 16 to 18 that name the same things".
- **Section 2.** D10 last column: Q2 decided (marker). D11 rewritten: worker named by `text_worker`, guard not named, preflight and pointer called through the planning `worker` verb found by `planning_scripts`. D19: C-0 read half first, write half on hold (Q5); the Why line notes the reads the work report script records. Departures intro: 35 departures, R group added, DV-D1 and DV-D3 withdrawn and keep their ids. DV-D1 and DV-D3 rewritten as "withdrawn by revision r1" with the reason. DV-D2: the removed parity test replaced by "calls I-1's `worker` verb with the change of section 15". New DV-R1 to DV-R6.
- **Section 4.** "Not added" corrected: no hook script named; the "nothing here is shared with a second skill" claim replaced by the three existing clients and pointers to section 14 and Q7. `allowed-tools` row: the agent comes from the `texts --prepare` line. Router rules: start the worker after `texts --prepare` printed `ok`. `refs/read.md`: paging to `last_page` or an empty page, when a task counts as closed. `refs/texts.md`: the call to the planning `worker` verb. Library table: `lib/texts.py` calls the planning verb (test `test_texts.py` with a fake driver; parity test removed); `lib/config.py` holds `DEFAULTS`. The "imports nothing" paragraph: call versus documented copy, parity tests `test_request_parity.py`, `test_gh_read.py`, `test_config.py`.
- **Section 5.** Tree: the pointer line no longer names the pointer folder. New paragraph "Why the locks of other IronClaude code are not reused" (item 7). 5.2: `live/clickup-<n>.json` holds `date_closed`, `closed` and the creator id (verified field); the pointer-file row now says the planning verb writes and removes it. 5.4: `changes.json` example uses `Closed` with the marker and UNVERIFIED note; `handmade.json` `creator_id` is a verified field, example value 95355439 (William's user id, invented example); `facts.json` `roster` from `GET /team`, example roster of the three people, statuses `["to do", "Closed"]`.
- **Section 6.** S0 row checks the planning driver and the roster; S1 pages until `last_page` or an empty page; S3 row calls the planning verb, the agent from `text_worker`. S0 order step (3) checks the `text_worker` agent and the `planning_scripts` driver; step (8) adds `GET /team`.
- **Section 7.** Comment reads verified (create still UNVERIFIED, C-0 write half). Recovery line: Q2 decided (marker); round trip in C-0's write half. Reconcile pages to `last_page` or an empty page. `recreate`: the closed listing is recorded by the report script. Crash table: "shows the task closed (section 8)". Receipt: Q3 decided (marker); `record.md` names the receipt to copy.
- **Section 8.** New paragraph "When a task counts as closed" (`status.type` `closed` or `done`, or `date_closed`; never by listing; `status_closed` is only the written word). Reassign needs C-0's write half. Placeholder listing in C-0's read half.
- **Section 9.** "Open" by the rule of section 8; the creator is a verified field.
- **Section 10.** Rollover row: the creator shown without "once readable".
- **Section 11.** Rate-limit row waits on `X-RateLimit-Reset` then `Retry-After`; page cap with `last_page`; worker and not-installed rows name the planning verb, `text_worker` and `planning_scripts`; code table rows for `E-CLK-NEEDS-PLAN-SKILL`, `E-CLK-PAGE-CAP`, `E-CLK-WORKER-STALLED` updated. Code count stays 31.
- **Section 12.6.** "Still missing" names the `worker` verb change request instead of the shared pointer fields; Q1 decided (marker). The proposed planning paragraph: the guard-test case is for a pointer the planning verb wrote for a step.
- **Section 13.** 13.2: `status_closed` value `Closed` with the marker and UNVERIFIED note (and what a missing word does); `max_pages` counts with `last_page`; `writes.reassign` needs C-0's write half; two new rows `text_worker` and `planning_scripts`, plus a paragraph: defaults held once in `DEFAULTS`. 13.4: roster read live (recorded read). 13.6: loader refuses a bad `text_worker` or `planning_scripts`; S0 refuses a user id not on the roster; new row for `E-CLK-NEEDS-PLAN-SKILL`. 13.7: `status_closed` `"Closed"`, the two new fields at their defaults, one sentence after the example.
- **Section 14.** "Nothing is imported" points to the new subsection. Verb table: `texts` prints the agent name and calls the planning verb; `finish` calls its cleanup form. Library table: `Client` gains `now`, `get_members`; `clickup_api` gains `env_without_token()`; `lib/texts.py` loses `pointer`, `preflight`, `install_hashes` and gains `worker_step`; `lib/config.py` gains `DEFAULTS`. Rule 4 rewritten with the `X-RateLimit-Reset` wait, `X-RateLimit-Remaining`, and the note that the report script retries a POST on a 429 only for chat, not a task create (the stricter rule kept). Answer table: two new rows (`X-RateLimit-Remaining: 0`; `last_page`), the 429 row names the wait. `list_tasks`, `get_members`, `get_comments` and the closed rule described; Context7 sentence trimmed to what stays UNVERIFIED. `data/api-surface.json` paragraph lists the reads verified from the report script with its file and lines. `lib/gh_read.py` is a documented copy. Fake transport: rate-limit headers and `now`. New subsection "Pieces taken from the planning skill, and copies that stay" (table of seven pieces, item 1 not adopted with its one-sentence reason) and "The other ClickUp clients".
- **Section 15.** Worker paragraph: agent from `text_worker`, driver from `planning_scripts`, `subagent_type` from the `texts --prepare` line. "The pointer file" and "The preflight" replaced by "The call to the planning skill's `worker` verb" (token removed from the child's environment through `env_without_token()`) and "What the planning design must expose (a change request)". `texts --check` rows "install unchanged" and "the job ran" now read the verb's end mode. "What is mirrored" replaced by "Nothing of the planning skill's worker code is copied". New paragraph "No reviewer loop, and why `texts --check` stops at two tries" (item 6).
- **Section 16.** Protocol test scans for the planning names outside `DEFAULTS`. `test_clickup_api.py` rate-limit, `last_page`, closed-rule and `get_members` cases. `test_request_parity.py` widened to the report script's `call()`. `test_gh_read.py` and `test_config.py` parity cases; `test_config.py` the two new fields. `test_intake.py` new `E-CLK-NEEDS-PLAN-SKILL` and roster cases. `test_rollover_rules.py` a done-type item reads closed. `test_texts.py` fake planning driver cases. `test_live_smoke.py` read and write halves. `test_api_facts.py` evidence on verified rows. Row `test_worker_preflight_parity.py` removed. `test_finish.py` calls the cleanup form.
- **Section 17.** R4, R5 and R11 rows name the parameters instead of fixed paths; R24 Q6 decided (marker); "What is copied" names the report script's facts and says the worker pieces are called, not copied.
- **Section 18.** Intro: facts recorded by C-0 or the report script; C-0 split. C-0 row split into a read half (no write) and a write half (on hold, Q5). C-1, C-2, C-3, C-4 "starts after" columns updated (markers for Q1, Q2, Q4). Shipping C-0: read probe first, write probe after Q5.
- **Section 19.** Questions block rewritten: Q1 to Q4 and Q6 decided with the marker, Research and Overview kept, an "Effect" line and where each is used; Q5 on hold with what each answer does; new Q7 (owner choice, shared `superclaude clickup` command group, recommendation not for v1). UNVERIFIED table: first row no longer lists the four recorded reads; new rows for `Closed` and for the `worker` verb change; the guard row points to the change request and the planning guard test. Risks 1, 2, 4, 5, 7, 10, 11 updated. Follow-up candidate row 1 updated. Last paragraph: next step is a plan for C-0's read half, which needs no answer.

## New names and ids

- Departures: DV-R1 (owner working assumptions), DV-R2 (C-0 split), DV-R3 (call the planning `worker` verb; parameters), DV-R4 (where shared pieces live), DV-R5 (recorded read facts; `last_page`; `X-RateLimit-Reset`; closed by `status.type` or `date_closed`), DV-R6 (three other clients; widened parity; Q7). DV-D1 and DV-D3 withdrawn, ids kept.
- Owner question: Q7 (not needed for version 1).
- Team-file fields: `text_worker` (default `iterplan-worker`, pattern `^[a-z][a-z0-9-]{0,63}$`), `planning_scripts` (default `sc-iteration-plan-protocol/scripts/iterplan.py`, pattern `^[a-z][a-z0-9-]{0,63}/scripts/[a-z][a-z0-9_]{0,63}\.py$`).
- Library names: constant `DEFAULTS` (`lib/config.py`); functions `worker_step` (`lib/texts.py`, modes `prepare`, `end`, `cleanup`), `env_without_token` and `Client.get_members` (`lib/clickup_api.py`); `Client` parameter `now`. Removed: `pointer`, `preflight`, `install_hashes` from `lib/texts.py`.
- Test file removed: `test_worker_preflight_parity.py` (a REQ name). No test file added. No error code, library module, data file or flag added or removed.
- Check files: `added-by-design.json` gains `config_keys` and `removed_test_files`; `check_design_vs_requirements.py` gains a `removed` argument for `compare` (used for test files) and one new check row.

## Choices and deviations

- **Planning lock kind (item 7).** The brief says the planning side's and the watcher's lock is a `flock`. Verified: the watcher's is (`record.py` line 478); the planning design names an exclusive `run.lock` moved only by `--take-over` and does not say which kind. The design says that, instead of calling the planning lock a `flock`.
- **"C-0 then records only the write facts" (item 4).** Read as: C-0 drops the four reads the report script records, but still has reads no file records (`GET /task/{id}`, `GET /list/{id}` statuses, the Department value read back, the not-found and hidden answers, the two `gh api` reads), because that script makes no `GET /task/{id}` or `GET /list/{id}` call (checked). Those stay in C-0's read half; only writes are in the write half.
- **Read facts cited.** The task fields are verified in the team task listing's answer (the report script reads them there), not in `GET /task/{id}`. The creator field is at line 256 (and 309) inside the 230 to 262 range the brief gives.
- **`planning_scripts` value.** Chosen as a path inside one skill folder (`<skill folder>/scripts/<file>.py`), resolved under `~/.claude/skills/` first and the project `.claude/skills/` second; the pattern itself refuses an absolute path, `..` and a source-tree path. Simplest form that names both the folder and the driver in one field.
- **The planning verb.** The change request reuses the existing `worker` verb (adding a step name, a caller's run folder, an end mode and a cleanup form) rather than asking for a new verb. `finish` calls a cleanup form (only removes left pointers) instead of the full end mode, so it does not re-check hashes after S3 already passed.
- **Token in the child process.** The planning driver is run with the token removed from its environment through `lib/clickup_api.py` `env_without_token()`, so the token variable is still named in one file only. Added because the subprocess would otherwise inherit the token; not asked by the brief, but required by the design's own token rule.
- **Agent name in the session.** `texts --prepare` prints `agent=<text_worker>`, so the router text names no agent.
- **GitHub reader (item 3).** Kept as a documented copy with parity cases in the existing `test_gh_read.py` (no new test file): calling `lib/gh.py` would need an import across skill folders or a second planning change request, and that module also holds `set_approved()`, a GitHub write this skill must never reach.
- **WC-4 writer (item 3).** The reuse review says the planning skill writes the same keys; the planning design (section 12, "The result block", line 789) shows it writes no WC-4 contract and prints a nine-key block. So nothing is taken and no parity test is named.
- **`slug()` and the run folder (item 3).** Kept in this skill without a parity test: the iteration key is computed once and stored, never compared with a planning folder name, and the planning design states no slug rule.
- **Config pointer loader (item 3).** Kept as a documented copy with parity cases in `test_config.py`.
- **Item 6.** The two-try cap is kept; the reasons hold (no person in the text step; a second failure stops and `--resume` reruns S3; the owner reads every text). The future review engine goes through a team-file parameter "the way the planning skill reaches other skills through `clickup_skill` and `publish_skill`": the planning design itself calls `superclaude review` directly (D23) and has no review-engine parameter, so the wording does not claim one.
- **Item 5 parity test.** The report script cannot be imported plainly (its `common.py` reads that skill's `config.json` at import, line 17), and it is not in this repository; the cases load the installed copy with a stand-in `common` and skip with the reason when absent. `merged_pr_log.py` is not compared (PUT only, no shared read behavior).
- **Departures for items 6 and 7.** Not given DV-R ids: both add reasons and change no behavior.
- **Q4 wording.** `Closed` is written with a capital C as given. Whether the live status compare is case-sensitive is not decided here (not asked).
- **Review-state sentence.** The brief's list of sections (4, 5, 13, 14, 15, 19) is kept, with the other changed sections named, because the diff shows changes in 2 and 6 to 18 as well.
- **Pronouns.** Clay's yes is written as "Clay's own yes" or "the owner's own yes", not with a pronoun.
- **Out of scope, noticed, not changed.** (1) Many existing PLAN-DESIGN line citations refer to revision 3e; the current planning text has moved lines (for example the preflight is now at lines 507 to 514, not 475 to 482; the library list at 466 to 476, not 437 to 446). New text cites by section and paragraph name. (2) Line 7 still says "A second independent review follows", although `review/review-2.md` exists and passed. (3) S0 refuses a `status_closed` word the target list lacks (13.6), which the earlier follow-up candidate M-13 already flags as stopping even C-1 runs; unchanged.

## Final check output

`cd D && uv run --no-project python design-checks/check_design_vs_requirements.py "$PWD"` (exit 0):

```text
| sections 1 to 19 in order | PASS | ['1', ..., '19'] |
| first line is Status: complete | PASS |  |
| codes: every REQ name is in the design and the design adds none unlisted | PASS | REQ 31 design 31; missing []; unlisted additions [] |
| lib_modules: every REQ name is in the design and the design adds none unlisted | PASS | REQ 11 design 12; missing []; unlisted additions [] |
| test_files: every REQ name is in the design and the design adds none unlisted | PASS | REQ 29 design 43; removed on purpose ['test_worker_preflight_parity']; missing []; unlisted additions [] |
| removed test files: each is a REQ name and none is still a row of section 16's test table | PASS | removed ['test_worker_preflight_parity']; section 16 rows 25; not in REQ []; still a row [] |
| data_files: ... | PASS | REQ 4 design 4 |
| flags: ... | PASS | REQ 14 design 14 |
| steps S0 to S9 all named | PASS |  |
| names 1dfj1yrxh1d, 1dfj1yrxh1e, 1dfj1yrxh1f, 901715162567, CLICKUP_API_TOKEN, clickup_skill, state_root, E-CLK-UNMAPPED-MATCH, test_inv001_fresh_state_root | PASS (each) |  |
| every name of added-by-design.json appears in the design | PASS | [] |
| no em or en dash | PASS |  |
| no placeholder marker | PASS |  |
| Grounding line present | PASS |  |
| departures section has rows | PASS |  |

Result: PASS
```

The full table is in `design-checks/result.md`. Negative test of the new check: in a temporary copy (made under `/tmp` and removed after), a section 16 row `test_worker_preflight_parity.py` put back gives `removed test files ... | FAIL | ... still a row ['test_worker_preflight_parity']` and `Result: FAIL`. Epic lines: the same 8 lines before and after (`grep -i epic`), only the `changes.json` example line changed (its status word); this skill's check script has no epic rule.

# Addendum r2

Brief: `review/revise-brief-r2.md` (wins over r1 where they disagree). Backups before r2: `review/design-spec-before-r2.md`, `review/added-by-design-before-r2.json`, `review/check_design_vs_requirements-before-r2.py`. Where this addendum contradicts the r1 sections of this log above (the "working assumption" markers, Q5 on hold, Q6 decided, "the task stays, closed, never deleted"), this addendum is the current state; the r1 sections are left as the record of what r1 did.

## Verification reads (r2)

- `/tmp/it4-clickup-build.py` (178 lines), read whole: the fixed line `GATHER` (line 13); `clean()` (106 to 108); `link_lines()` (114 and 115: `- {short repo} #{num}: {clean title} - {url}`, sorted by short repo name and number); `task_description()` (117 to 122: what-and-why, blank, GATHER, blank, `GitHub issue(s) (<n>):`, the links, blank, `Acceptance criteria:`, `- <line>` per hand-written line, `- Time for this work is logged on this task`); `feature_description()` (124 to 131: what-and-why, blank, `<n> GitHub issues in this feature (<person> <n>, ...). Each person has their own task below so time is tracked per person.`, blank, `Acceptance criteria:`, `- Every task below is closed`, `- Anything left over is written on its GitHub issue`; no time line); names (145 and 151); tags (133 and 134). Every task's first hand-written acceptance line is "Each linked issue is finished and closed, or has a short comment saying what is left and why" except two (Clay's D task, "Both linked issues ...", and Clay's E task, another line).
- `/tmp/it4-clickup-push.py` (38 lines), read whole: the create body (lines 16 to 20: `name`, `markdown_description`, `status` `to do`, `priority` 2, `tags`, `due_date`, `assignees`, `custom_fields` Department; `parent` for a subtask).
- `/home/coder/workspaces/IronFlow/.dev/onboarding-doc-20260831/clickup/ironclaude-iteration-4-20261210-preview.md`, lines 1 to 50 read: the feature item (lines 7 to 15) and Ryan's task (17 to 46) confirm the layout above, `Assignee: <full name>` per task, and acceptance lines with no final full stop. The `.json` file was not opened: the build script that wrote it (read whole) gives its shape.
- Planning design section 9 (lines 530 to 545): class B templates use the marker `{{NAME}}`, and "Each template uses only its class's marker"; this design's section 4 says the same and that class B has no Status line.
- `brainstorm/merged-requirements.md`: `DELETE` is forbidden in REQ sections 1 (line 97), 3 (214), 4 (298), 10 (595), 12 (655, "the task is then closed, never deleted") and 13 (679, 684); the item text is described in section 3 (line 219).

## Changes per section (r2)

A line-diff against `review/design-spec-before-r2.md` shows r2 changes in the header and sections 1, 2, 4 to 8 and 10 to 19 (sections 3 and 9 unchanged by r2). File length 1,334 to 1,435 lines.

- **Header (line 7).** The r1 sentence rewritten: revision r1 now includes Clay's own answers (Q1 to Q5, Q5 with the deletion exception, Q6 unanswered), the deletion exception and the two item templates, and awaits one small independent review.
- **Section 1.** "What it never does": deletes nothing except the probe's one scratch task after the `probe-delete` line; the scratch list joins the lists it may touch. Will Not bullet: "Delete anything in ClickUp, except the one scratch task of the build's first probe after the owner's own `probe-delete` line, or touch logged time." RC7: the rest comes from two item templates.
- **Section 2.** D8 rewritten (one `DELETE` only, through the probe cleanup's entry). D10: the probe item key `["probe", <probe run id>]`; the recovery line in the place the templates fix; Q2 answered by Clay. D11: scripts fill the two item templates. D19: C-0's write half with the owner's yes at the time, and the deletion. Departures count 37; DV-R1 rewritten (Clay's answers); DV-R2 rewritten (no "on hold"); new DV-R7 (the one `DELETE`, five conditions) and DV-R8 (item templates).
- **Section 4.** Layout tree and template table gain `item-parent.md`, `item-subtask.md` and `probe-results.md`, with a count ("Fourteen templates in all: two class A, one class P and eleven class B"). `refs/approve.md` names the fourth line. `data/vocabulary.json` gains `deleted-probe`, the item kind `probe`, the `op` word `delete`, the approval kind `probe-delete` and the priority words; `data/error-codes.json` 32 codes; `refs/errors.md` 32. Library table: `lib/journal.py` owns the probe journal; `lib/texts.py` renders only by filling the templates; its seam names `test_item_templates.py`.
- **Section 5.** 5.1: `_probe/` in the tree and a paragraph "The probe's record" (never an iteration, never in a search scope, its ids count as mapped, never drift); `writer.lock` covers the probe. 5.2: four rows for the probe journal and the probe run's `state.json`, `results.md`, `approvals.tsv`. 5.4: `action` `probe:<step>`; `intent` with `op: delete` (probe only); new event `deleted-probe`; the state rule; a `probe` item never in a mapping; `approvals.tsv` kinds; `preview.json` `name` and `markdown_description` are the template rendering; the Q4 markers.
- **Section 6.** S4 fills the two item templates.
- **Section 7.** New idempotency row for the probe's one `DELETE`; the reconcile never reads the probe journal and the scratch list is out of scope; the pre-create search counts probe ids as mapped, with a new test case; the Q2 and Q3 markers.
- **Section 8.** "Never done to an old item" gains a sentence that the rollover never deletes and the one `DELETE` is the probe's.
- **Section 10.** Intro: four approval kinds. 10.1 heading "The four lines" and a new row `probe-delete`. 10.2: the probe's machine value and owner file, and the projection's kinds. 10.3: the channel rule for `probe-delete` (chat or relay, never dashboard, an agent or a file; approver is the team file's `approver`); `ruling approve --run` takes a probe run folder and refuses lines of the wrong kind there. 10.4: a bullet on the probe line's timing and refusals. 10.5: the probe `results.md` approval-lines block. 10.6: a `Probe delete` row; no `apply` allow-list holds a `DELETE`.
- **Section 11.** 32 codes (11 intro, 11.3 heading, counting note); a new failure row "A `DELETE` that is not the one allowed"; code row `E-CLK-DELETE-REFUSED`; `E-CLK-APPROVAL-REFUSED`, `E-CLK-APPROVAL-STALE` and `E-CLK-NOT-APPROVED` also cover the probe.
- **Section 12.6.** The Q1 marker.
- **Section 13.** The Q4 markers (13.2, 13.7); `item_prefix` row: the name patterns are line 1 of the templates.
- **Section 14.** Verb table: `probe` read and write halves, new row `probe --cleanup`, `ruling approve` with a probe run folder. Library: `delete_task`, `probe_task`, `render(..., template) -> dict`, the four approval kinds. Rule 1 rewritten ("A closed method set, with one `DELETE`"; write entries arrive per increment instead of widening `METHODS`); rule 2 the probe's entries; rule 3 covers `DELETE`; answer table rows changed and a paragraph on how a `DELETE` answers (UNVERIFIED until recorded). `data/api-surface.json`: the `DELETE` row stays UNVERIFIED; `test_api_facts.py` holds back no probe call.
- **Section 15.** The render paragraph replaced by "The two item templates" (both files given exactly), "The parts of a rendering" (head lines 1 to 3, description from line 5) and a marker table, with `render`'s refusal of a drifted template and the place of the Sync reference line. `texts --check`: the counts row reads the feature's person counts; the form row requires acceptance lines starting `- ` with no final full stop.
- **Section 16.** Protocol test: the fourteen templates and the class B marker rule; `test_clickup_api.py`: `DELETE` cases; `test_no_delete_no_time.py` rewritten (one function holds `DELETE`, five paired negatives, the scratch-list refusal); `test_inv001_fresh_state_root.py` case 6; `test_approvals.py` `probe-delete` cases; new row `test_item_templates.py`; `test_preview_iteration4.py` renderings and fixed lines; `test_live_smoke.py` the cleanup.
- **Section 17.** R20 32 codes; R24 no longer rests on Q6.
- **Section 18.** Intro: the write half runs with the owner's yes at the time and ends with the deletion; C-0 write half row rebuilt (builds, starts after, accepted when, writes: the deletion after the `probe-delete` line); C-1 builds the two templates, `render` and `test_item_templates.py`, its verbs pass no write entry, acceptance (3) to (5); C-2 and C-3 name allow-list entries instead of `METHODS`; Shipping C-0 unchanged in substance.
- **Section 19.** Coverage row 3 names the one `DELETE`. The questions block rewritten: Q1 to Q4 answered yes by Clay on 11 December 2026; Q5 answered yes with the deletion exception; Q6 not answered, nothing built on it; Q7 kept. UNVERIFIED table gains a row for the `DELETE` answer. Risks: new risk 2 (the one `DELETE` reaching real work), the others renumbered 3 to 12 (Q3's "risk 2 below" became "risk 3 below"); risk 1 names allow-list entries; risk 12 the deletion. Last paragraph: the exception named, and the write half follows with the owner's yes.

## New names (r2)

- Approval kind `probe-delete`; its line `approved ap-<probe run id>-probe-delete-<code>`; probe run id `icu-probe-<yyyymmdd-hhmm>`.
- Error code `E-CLK-DELETE-REFUSED` (the only new code; 32 in all).
- Journal event and state `deleted-probe`; item kind `probe`; item key `["probe", <probe run id>]`; `op` word `delete` (probe journal only); action `probe:<step>`.
- Folder `<state_root>/_probe/` with `journal.jsonl` and `runs/<probe run id>/` (`state.json`, `results.md`, `approvals.tsv`).
- Templates `templates/build/item-parent.md`, `templates/build/item-subtask.md`, `templates/build/probe-results.md`.
- Test file `test_item_templates.py` (owned by C-1).
- Verb form `probe --cleanup --run <probe run dir>`; `probe` write-half flags `--by`, `--channel`, `--relayed-by`, `--at`.
- Library: `Client.delete_task`, `journal.probe_task`; `render(item, block, facts, template) -> dict`.
- Departures DV-R7 and DV-R8.
- Check files: `added-by-design.json` gains `codes: ["E-CLK-DELETE-REFUSED"]`, `test_item_templates`, and the keys `templates`, `journal_states`, `approval_kinds`; the check script gains the check "added templates are rows of section 4's template table".

## Choices and deviations (r2)

- **Template markers.** The brief says the fill markers use `{{RF_PLACEHOLDER:<name>}}`, and also to verify how the other class B templates are described and mirror that. The planning design (section 9) and this design (section 4) give class B the marker `{{NAME}}` and say each template uses only its class's marker; `{{RF_PLACEHOLDER:...}}` is the class A marker. The item templates are class B, so they use `{{NAME}}` markers and no Status line. If the owner wants `{{RF_PLACEHOLDER:...}}` there, the class rule changes too.
- **Sync reference placement.** Kept where Q2 and the design put it, just before a task's time line; written as its own paragraph (blank lines around it), because a line written directly under a list item joins that item in markdown and could lose its own line on a round trip. A feature item has no time line in the Iteration 4 layout, so its Sync reference line is its last paragraph. This keeps the brief's feature layout (no time line) over the earlier design's added feature time line "Time is logged on the person tasks below."
- **Real wording adopted.** The task's fixed acceptance line is the real "Each linked issue is finished and closed, or has a short comment saying what is left and why" (it replaces the earlier design's "Each linked issue is closed, or carries a short comment ..."); bullets with no final full stop; the feature count line replaces the earlier per-task lines; the feature has no "All instructions" line. `{{ISSUES_WORD}}` makes the feature count line read "1 GitHub issue" for one issue, where the build script always wrote "issues"; plural cases match the real wording.
- **Head lines.** The template's first three lines (a `### ` name line and one fields line in words) are what `preview.md` prints and ClickUp does not get; the description is line 5 to the end. The fields line avoids a line starting "Status:" so the class B "no Status line" rule holds. `{{PERSON}}` is used for both the name and the assignee (the planning config has one `name`), where the real preview printed the full name after "Assignee:".
- **One new code only.** `E-CLK-DELETE-REFUSED`; a missing, stale or refused `probe-delete` line reuses `E-CLK-NOT-APPROVED`, `E-CLK-APPROVAL-STALE` and `E-CLK-APPROVAL-REFUSED` (the brief allowed choosing "exactly what you need, no more"). The brief's example `E-CLK-PROBE-NOT-CONFIRMED` is therefore not added.
- **Scratch list refusal before any create.** Added so the scratch list can never be the target list or a mapped list; refused with `E-CLK-DELETE-REFUSED`, because that list could not hold the one allowed `DELETE`.
- **`probe-results.md`.** Added as a class B template because the `probe-delete` digest binds "the probe results file the owner read" and every owner file of this design comes from a template with one approval-lines block.
- **`METHODS` and the increments.** The earlier text had "C-1 ships `METHODS = ("GET",)`; C-2 adds `POST`; C-3 adds `PUT`", which already clashed with C-0's write probes coming before C-1. With `DELETE` added to `METHODS` as the brief says, the per-increment control moved to the allow-list entries: C-0's probe passes its own entries, C-1's verbs none, C-2 the push's `POST` entries, C-3 the `PUT` and comment entries; only `probe --cleanup` ever passes a `DELETE` entry. Rule 1 of section 14, C-1, C-2, C-3, risk 1 and `test_clickup_api.py` say this now.
- **Q6.** R24 in section 17 no longer says a maintainer builds it; it says the rule allows only a maintainer's pull request and who builds is Q6, not answered. No increment depends on Q6.
- **Probe approver.** A probe run has no planning run, so its `probe-delete` line must come from the team file's `approver` (Clay, for IronClaude).
- **Pronouns.** Clay's confirmation is written as "Clay's own words" or "the owner's own words", not with a pronoun. Older text in section 8 (line 645 area, Leandro's and William's stories) still uses "his" and "himself"; not changed (out of scope).
- **Edits without a fresh Read.** The marker replacements of part A were done with exact-string replacements across the file after a grep listed every occurrence, then checked by a second grep (none left); every other edit followed a Read of its lines.

## Final check output (r2)

`cd D && uv run --no-project python design-checks/check_design_vs_requirements.py "$PWD"` (exit 0):

```text
| sections 1 to 19 in order | PASS | ['1', ..., '19'] |
| first line is Status: complete | PASS |  |
| codes: every REQ name is in the design and the design adds none unlisted | PASS | REQ 31 design 32; missing []; unlisted additions [] |
| lib_modules: every REQ name is in the design and the design adds none unlisted | PASS | REQ 11 design 12; missing []; unlisted additions [] |
| test_files: every REQ name is in the design and the design adds none unlisted | PASS | REQ 29 design 44; removed on purpose ['test_worker_preflight_parity']; missing []; unlisted additions [] |
| removed test files: each is a REQ name and none is still a row of section 16's test table | PASS | removed ['test_worker_preflight_parity']; section 16 rows 26; not in REQ []; still a row [] |
| added templates are rows of section 4's template table | PASS | section 4 template rows 12; added ['item-parent.md', 'item-subtask.md', 'probe-results.md']; missing [] |
| data_files: ... | PASS | REQ 4 design 4 |
| flags: ... | PASS | REQ 14 design 14 |
| steps S0 to S9 all named | PASS |  |
| names (the nine fixed tokens) | PASS (each) |  |
| every name of added-by-design.json appears in the design | PASS | [] |
| no em or en dash | PASS |  |
| no placeholder marker | PASS |  |
| Grounding line present | PASS |  |
| departures section has rows | PASS |  |

Result: PASS
```

Negative test of the new template check: in a temporary copy under `/tmp` (removed after), the row of `probe-results.md` taken out of section 4 gives `added templates are rows of section 4's template table | FAIL | ... missing ['probe-results.md']` and `Result: FAIL`. No em or en dash in the design, the log or the JSON. Epic lines: 8 before r2 and 8 after (`grep -ci epic`). `result.md` was not edited, as the brief says; it still describes the earlier state (31 codes, six questions open).
