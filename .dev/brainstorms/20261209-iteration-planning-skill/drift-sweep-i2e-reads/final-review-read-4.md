sha256 of the file the reader was given: b9b588728518cc1d35fb18050a9bb945af19f91079df6292f72897eb3c861423
reader prompt: ./artifacts/reader-prompts/final-review-read-4.md

TO: team-lead
Fresh read 4 of refs/review.md against the code: I found no A (text states something wrong) and no O (text omits a condition) defect. Four N notes, a long list of what held, and what I did not read are below.

DISAGREEMENTS (A and O): none.

NOTES (N, wording only)
N1. Line 10: "a claim that is empty or longer than the claim length". lib/review.py:126-131 also refuses a claim that is not a string and one that is only whitespace. The text's "empty" covers the whitespace case loosely. No condition a reader would act on changes.
N2. Line 10: "no finding is anchored in that row's text". lib/review.py:184-196 tests whether the span of a finding's anchor or anchor2 overlaps the span of the row's anchor or anchor2 in the candidate. If the row's own anchors are not found in the candidate, any open or regressed prior line fails. The text's "anchored in that row's text" describes this correctly in substance.
N3. Line 10: "a candidate hash ... differs from the candidate now". lib/review.py:214 compares the stub's hash with the file qa/candidate-<target>-r<n>.md on disk (state.sha256_file(run.p(cand_rel))). It does not re-join the candidate from the current inputs. The text's own term "candidate" means that file (line 7), so this is accurate. A reader could misread "now" as a recompute.
N4. Line 7: "the check that every part of the candidate exists". qa.py:146-180 candidate_parts also checks, for links, that every link report reads Status: complete. The text gives that rule in the same step, so nothing is missing.

WHAT HELD (compared, no disagreement)
Opening and line 7 (prepare qa):
- Target waves 4 and 9: qa.py:26. Cap of 3: qa.py:27, ledger.py:63, merge_cmd.py:64-70. "the driver only reads it" and "never creates the ledger": iterplan.py:1872-1874.
- The plan staleness list, in full: qa.py:62-81 (no ok plan-writes receipt, or apply-plan.tsv missing; a changed file in the receipt's input_hashes; no live read, or the newest one not in input_hashes; apply-plan.tsv hash differs from output_hashes). The receipt's inputs are plan/map.json, rulings.tsv and live/<newest>.json (iterplan.py:1836-1840). E-ITER-LIVE-STALE exit 4: iterplan.py:1905-1910.
- The order of checks in _qa_round (iterplan.py:1896-1917): cap, plan staleness (plan only), candidate parts, guard preflight, overwrite check.
- Links candidate: the "no link reports" refusal comes first, then "not complete", then the missing link-dependencies.tsv, all exit 1 (qa.py:156-180, iterplan.py:1885-1886). Plan candidate: PLAN.md, with apply-plan.tsv already stopped by the staleness check (qa.py:146-155).
- Preflight failure is E-ITER-WORKER-STALLED exit 4 (iterplan.py:1913-1914, workers.py:47-48).
- Install baseline compare: workers.py:250-263, state.py:663-705. It covers scripts, data, templates, agent, guard and config, and is skipped when no baseline is recorded (state.py:689-690). A difference writes state["stopped"], raises exit 4, and hold() calls refuse_if_stopped for every later verb (state.py:192).
- Stub overwrite refusal: state.py:640-660 (a started or filled row, unless --rebuild).
- Result line ledger= and round=: iterplan.py:1983-1996.
- Fixmap: n >= 2 only, one applied line per open or regressed row whose `<target>:L<n>` is in the source of a ruling in force (iterplan.py:1921-1929, qa.py:191-210, rulings.py:82-101).
- Cap check: qa.py:120-140, exit 5, runs before the plan staleness check. Open rows are blocking and status open, regressed or resolved_check (qa.py:111-117). ledger revise sets resolved_check (ledger.py:369).

Step 2 and step 5 commands:
- ledger revise options --ledger, --old, --new, --fixmap: ledger_cmd.py:36-61.
- merge options --ledger, --doc, --round, --report ID=PATH, --out: merge_cmd.py:21-70.
- verdict exits 0, 10, 11: ledger_cmd.py:13, 94-109.
- defer options --ledger, --lid, --reason: ledger_cmd.py:74-91. defer has no category check: ledger.py:385-395.

Step 3 (workers):
- A replacement is a second worker id on the same stub. register_worker marks started or filled rows of the stub as replaced (workers.py:371-393) and is allowed once per stub (workers.py:371-374).
- A rerun of prepare qa runs reset_wave when the wave holds any worker row (iterplan.py:1963-1965). reset_wave abandons started and filled rows, drops the start record, and start_wave records it again (workers.py:619-633, 235-275). Link slice workers are wave 4 (iterplan.py:1283, 1353).
- With a replaced row on the stub, registration stalls with E-ITER-WORKER-STALLED exit 4. This happens after the candidate, live files, stub and prompt are rewritten (iterplan.py:1917-1959 comes before 1966; workers.py:371-374).
- end-check stalls only when a replaced row exists for the failing stub, otherwise exit 1 (iterplan.py:851-868, workers.py:589-596).
- end-check's whole-wave stops: no start record is a stall (workers.py:479-481). An install difference, a changed driver-written file or a new file is OVERWRITE-REFUSED exit 4 (workers.py:496-536).
- check qa stalls on a failed report when two or more worker ids have ever held the stub, in any state, with no look at a replaced row (iterplan.py:2054-2060, workers.py:636-642). With one id it exits 1.
- A prepare qa rerun abandons rows rather than marking them replaced, so no replaced row appears. abandon_started (--take-over) also does not create one (workers.py:599-616). That matches the text's two paths and the cards contrast (iterplan.py:1071-1107 has no replacement logic).

Step 4 (check qa):
- The three exit-1 refusals (no round, missing stub or candidate, loop hash changed): iterplan.py:2019-2044.
- The report problems: review.py:157-197 (fill marker, heading at levels 1-6 in any case, fenced findings-v1 block, closed block, JSON line, JSON object), review.py:105-142 (id pattern and duplicates, severity, blocking bool, category, always-blocking, claim, anchor and anchor2 as one line of 12-200 characters found in the candidate; anchor2 null counts as absent), review.py:174-196 (prior row, status, open or regressed overlap), review.py:209-222 (stub hashes; plan hash for plan only), iterplan.py:2052 (status line).
- Only a pass flips to Status: complete (iterplan.py:2073-2081).

Counting and states:
- Strictest member category, row with no members at its own category, and the unreadable cases (review.py:233-264). The ranking safety 0, data-loss 1, missing-requirement 2, unreadable 3, other 9 (review.py:24-30).
- Blocked, stale, pass and accepted-at-cap states: review.py:294-320. The stale test is made only when the last verdict is PASS and no strict row stands (review.py:312-318). status_word never shows PASS for accepted-at-cap (review.py:332-335).

Loop hash and ledger name:
- Plan: config slice at wave 10, live/plan-facts.tsv, keys.tsv. Links: config slice at wave 4, keys.tsv, issues.tsv, parents.tsv, blocked-by.tsv (qa.py:89-103). Rulings are not in it, so a ruling keeps the ledger.

Cap wait, brief and ruling approve:
- refuse_while_blocking: E-ITER-REVIEW-CAP exit 5, names formatted `<target>:<id> (<category>, <status>)`, both targets (review.py:390-411). Called by brief (iterplan.py:2144), ruling approve (iterplan.py:2294) and apply --approved (apply.py:85).
- brief order: map exists, live or plan staleness, strict rows, review state (iterplan.py:2127-2164). The review-state messages are at 2152-2158.
- ruling approve order: approver, relay name, --at, line format, run, plan code, staleness, token checks, strict rows, review state, approval-brief plan code (iterplan.py:2242-2319). Token rules and E-ITER-APPROVAL-REFUSED exit 4 are in review.py:365-386 and iterplan.py:2287-2293. In state escalate, every open Decision row must be named (iterplan.py:2300-2308). A token that names a links row is accepted if that review is in escalate (review.py:372-386). brief lists only plan Decision rows (brief.py:272-281).
- The plan code is compared in ruling approve only. brief builds it from the plan as it is now (iterplan.py:2181).

Ends when:
- Wave 4: state.py:809-827. Wave 9: state.py:846-847 with review.py:323-326. The G5 and G10 labelling matches the ledger_gate docstring (review.py:324) and the G8 label on wave 7 (iterplan.py:1656).

NOT VERIFIED OR NOT READ
- The contents of refs/cards.md ("The worker loop" section), refs/approve.md and refs/links.md. I checked only the code behaviour the text attributes to them.
- vocabulary.json config_first_wave, so "a team file key that feeds a wave up to wave 4 or wave 10" is checked only through config_slice (state.py:296-314).
- The prompt, check lists and qa-reads.json templates. The guard hook script. keys.py, tables.py, panel.py, panel_cmd.py and the findings.py parse (grepped only; the review verbs in the text do not rely on it).
- Whether the real superclaude review CLI is installed with the same files as the checkout.
-----

--- final message of the reader ---
| Status | Result |
|---|---|
| DONE | I read `refs/review.md` against the code. I found no A (text states something wrong) and no O (text omits a condition) defects. I sent the full report to team-lead. |
| NEXT | None. |

**What I found:** Every row and sentence of `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/refs/review.md` matched the code. That covers the order of checks in `prepare qa`, every refusal and exit code, the worker stall rules, the `check qa` rejection list, the row counting, the cap wait for `brief` and `ruling approve`, and the end conditions of waves 4 and 9.

**Four wording notes (N):** none changes anything a reader would act on.
- **Claim check:** `check_finding` also refuses a claim that is not a string and one that is only whitespace.
- **Prior line check:** the code tests whether a finding's anchor overlaps the row's anchor in the candidate, which the text's "anchored in that row's text" describes loosely.
- **Candidate hash:** the check compares the stub's hash with the candidate file on disk, not a re-joined candidate.
- **Candidate parts:** the check that every part exists also covers the Status: complete rule for link reports, which the text states in the same step.

**Not read or not verified:**
- I did not open `refs/cards.md`, `refs/approve.md` or `refs/links.md`.
- I did not read `vocabulary.json`, so the wave numbers behind a config key are checked only through `config_slice`.
- I did not read the prompt and check-list templates or the guard hook script.
- I only grepped `findings.py`, `keys.py` and `tables.py`, and did not read `panel.py` or `panel_cmd.py`.