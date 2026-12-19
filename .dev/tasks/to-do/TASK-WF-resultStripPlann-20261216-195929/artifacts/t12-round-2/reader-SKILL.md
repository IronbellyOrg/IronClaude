# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
Status: complete
## Findings
- R1 | Medium | "`templates/record.md` `templates/card-file.md` `templates/buckets.md` `templates/links-report.md` `templates/qa-report.md` | stub-first run files a worker or the session fills in place" | SKILL.md:70 | scripts/lib/intake.py:602-616 (`record_stub` fills every placeholder of `templates/record.md`), scripts/lib/intake.py:636 (`write_new_run` writes it at intake); scripts/lib/closeout.py:478-490 (`close` flips its first line) | `record.md` is the one file in this row that no worker and no session fills in place: the driver fills all its placeholders when `intake` makes the run, then only appends log lines (`state.append_record`) and `status --final` flips its first line. The other four templates (card-file, buckets, links-report, qa-report) are filled by workers, as the row says.

## Checked
Read SKILL.md in full (all 178 lines) and compared every code-decided sentence with the code and data.

Error table (38 rows): the code list and order in SKILL.md match `data/error-codes.json` exactly (38 codes, same order, checked with jq and diff). I compared each Behavior cell and Scenario cell with the `when`, `effect` and `exit` fields of `data/error-codes.json` and with the raising code:
- `scripts/iterplan.py`: `_main` (exit codes, `E-ITER-USAGE` for usage and key or table refusals, exit 1 for those), `_intake` (`E-ITER-CONFIG-INVALID` without `--amend`, the branch-role wait), `_brief` (REVIEW-STALE, LIVE-STALE, approval wait), `_approve` (NOT-APPROVER, APPROVAL-REFUSED, APPROVAL-STALE, REVIEW-STALE, LIVE-STALE), `_apply`, `_ready_check`, `_assign` (NO-OWNER), `_live` (LIVE-DRIFT, LIVE-STALE), `_plan_writes`, `_prepare_qa`, `_check_qa`, `_worker`, `_status` (`--stop`, `--final`), `not_built`.
- `scripts/lib/closeout.py`: `NO_BLOCK` (only NOT-A-PERSON-SESSION and USAGE print no block), `WAIT_CODES` (the exit-5 codes ROLE-UNRESOLVED and REVIEW-CAP print no block), the nine block keys and the three outcomes, `close`, `check_lock`.
- `scripts/lib/state.py`: `open_run`, `create_run`, `hold`, `create_lock`, `check_overwrite`, the installed-file stop, `next_wave`, `quiet_status`.
- `scripts/lib/workers.py`: `stalled`, `start_wave`, `register_worker`, `end_check`, `failed_jobs_stall`, `WORKER_WAVES`.
- `scripts/lib/gh.py`: REPO-REFUSED sites, `read` (GH-READ after three tries), `approved_refusals` and `set_approved` (WRITER, NOT-APPROVED, KIND-NOT-APPROVED, WRITE-FAILED).
- `scripts/lib/intake.py`: GH-AUTH, WRITER, REPO-UNREADABLE, REPO-RENAMED, PROJECT-FIELD, NO-ITERATION, NO-REVIEW-ENGINE, `wait_text`.
- `scripts/lib/apply.py`: `approval_row`, `check_approved`, `verdict`, `approved_run`, `EXECUTED`.
- `scripts/lib/qa.py` (`check_cap`, `PLAN_STALE`, `TARGET_WAVE`), `scripts/lib/review.py` (`refuse_while_blocking`, `acceptance_problems`), `scripts/lib/live.py` (`stale_reason`), `scripts/lib/themes.py` (CYCLE, THEME-TOO-LARGE, size limit = `link_slice_size` 24 in `data/thresholds.json`), `scripts/lib/branches.py`, `scripts/lib/rulings.py`, `scripts/lib/config.py`, `scripts/lib/keys.py`, `scripts/lib/tables.py`, `scripts/lib/writeplan.py` (writable Status values `""` and `Backlog`, `move` and `assignee-remove` exceptions).
- Grep shows no code raises NOT-A-PERSON-SESSION, ROUTE-MISSING, HAND-EDIT or HAND-EDIT-UNVERIFIED, as the three "no code raises it" cells and the NOT-A-PERSON cell say. WRITER's "writer who is not the approver fails the `Approved` row of `apply`" matches `approved_refusals` and the data. RUN-NOT-FOUND's "Stop" agrees with the code: it is not in `NO_BLOCK`, so `status --stop` prints a block for it (the data `effect` calls it a "usage stop" but then says the block still prints).

Other sections:
- Inputs table and terms: verb forms, `--take-over` (`worker --take-over --run`), `--amend` (`intake --run ... --amend`), `--refresh` not built (`pull --refresh`, wave R), `dir=` and `run=` keys, `~` handling (`state.Run`, guard script line 198), `--root` default `.`, `--session` and `ITERPLAN_SESSION`, all match `iterplan.py` and `state.py`.
- Rules, waits and return contract: output line shape, exit 0 and 5, one `DECISION NEEDED:` line for each of the three built waits (intake, `check_cap` and `refuse_while_blocking`, `_brief`), stub first line and who flips it, `ruling add` and `ruling approve`, one replacement worker then WORKER-STALLED, `subagent_type: iterplan-worker` with no `model` (agent file), `status --final` releasing the lock so a closed run cannot be resumed (`hold` gives RUN-LOCKED), all match.
- Files table: all listed paths exist and every file in the skill folder is listed (29 lib files, 6 data files, 4+2 prompt files, 5+6 template files, 12 refs); waves 8 and 12 unbuilt (`vocabulary.json` `unbuilt_waves` [8,12]); `data/qa-reads.json` and `data/release-pieces.json` are read by `qa.py`, `gh.py`, `writeplan.py`, `readycheck.py`, `intake.py`; every template is read by a script.
- Waves table and the live/plan-writes-before-wave-9 sentence match `TARGET_WAVE`, `_qa_round` (needs `apply-plan.tsv` and `PLAN.md`) and the verbs' wave numbers.
- Will Do and Will Not Do match the command file and the code (`publish_skill` and `clickup_skill` are config fields; no `--unattended` flag exists; the gh wrapper refuses any argument holding `orca`).
No other sentence disagrees with the code or data.

## Counts
blocking=0 medium=1 note=0
