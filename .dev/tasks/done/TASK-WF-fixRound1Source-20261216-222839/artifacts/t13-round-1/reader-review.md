# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/review.md
Status: complete
## Findings
- R1 | Medium | "`superclaude review ledger verdict --ledger <ledger>`, which prints PASS, REVISE or ESCALATE." | refs/review.md:13 | src/superclaude/cli/review/ledger_cmd.py:13,94-109 and src/superclaude/cli/review/ledger.py:398-407 | The command prints one JSON object (`{"brief_ids": [...], "decision": "PASS|REVISE|ESCALATE", "round": n, "verdict": "PASS|REVISE"}`), not the bare word. It also exits 0 for PASS, 10 for REVISE and 11 for ESCALATE (`EXIT_BY_DECISION`), so a non-PASS decision ends with a non-zero exit that is not a failure. No step of the session rests on the exact print format, so I graded it Medium. The exit codes 10 and 11 are the part a session would react to.
## Checked
Read in full: refs/review.md (19 lines). Compared every sentence to the code and data below.

- `scripts/iterplan.py`:
  - `_prepare_qa_args` and `_prepare_qa` (1854-1996). Flags are `--target`, `--root` and `--rebuild`. The verb registers one reviewer worker. From round 2 it writes `qa/<target>-fixmap-<n>.md`. It writes `qa/candidate-<target>-r<n>.md` and the stub `qa/<target>-r<n>.md`. It exits 5 with `E-ITER-REVIEW-CAP` through `QaRefused`. For the plan target it refuses a stale plan with `E-ITER-LIVE-STALE`, exit 4.
  - A second `prepare qa` for the same round resets the wave and gives a worker id with an `-r<k>` suffix, which is the replacement reviewer. `--rebuild` is needed once a worker has started the stub (`state.check_overwrite`, `worker_started`).
  - `_check_qa` (2010-2094). It judges the report, and a second failed reviewer on the stub stalls.
  - `_worker_args` and `_worker` (790-899). `--wave`, `--end-check`, `--root`, `--id`, `--prompt` and `--stub` all exist.
  - `_brief`, `_refusal`, `_approve` and `_apply` (2100-2413). `brief`, `ruling approve` and `apply --approved` all call `review.refuse_while_blocking`. `_refusal` maps exit 5 to a wait. `ruling approve` defers nothing, and its docstring says the session defers the accepted rows. `apply` raises the wait only with `--approved`.
  - `register` (156-167). No wave-order gate in dispatch, so `live` and `plan-writes` (registered at wave 10) can run before the wave 9 review.
- `scripts/lib/qa.py`:
  - `TARGET_WAVE` is `{links: 4, plan: 9}`.
  - `CAP` is 3 and `check_cap` handles the cap or an ESCALATE decision, with the DECISION NEEDED wait line naming the open blocking rows or "nothing blocking open".
  - `fix_lines` and `fixmap_text` match the sentence about rows a ruling answers. It names rows as `<target>:L<n>` in a ruling source.
  - `loop_hash` covers the config slice and the facts files, so a team-file or facts change starts a new ledger.
  - The file names `qa/<target>-<hash12>.ledger.json`, `qa/candidate-<target>-r<n>.md` and `qa/<target>-r<n>.md` match.
- `scripts/lib/review.py`:
  - `refuse_while_blocking` (399-411) raises `E-ITER-REVIEW-CAP`, exit 5, for Safety, Data-loss, Missing-requirement and unreadable rows. Those rows are never accepted.
  - `open_decision_rows` and `acceptance_problems` (351-386) allow `accept-findings` only for open Decision rows, only at the escalate state, in the form `<target>:<id>`.
  - The module docstring says the session runs `merge`, `ledger verdict`, `revise` and `defer`.
- `scripts/lib/state.py`, `scripts/lib/workers.py`, `scripts/lib/rulings.py`: the overwrite refusal, `reset_wave`, `worker_ids_for` and the ruling `source` field.
- `data/error-codes.json`: `E-ITER-REVIEW-CAP` has wave "4, 9, 10, 11" and exit 5, and its text agrees with the doc.
- CLI help from `uv run superclaude review ...`, plus `src/superclaude/cli/review/ledger_cmd.py` and `merge_cmd.py`:
  - `ledger revise` takes `--ledger`, `--old`, `--new` and `--fixmap`.
  - `merge` takes `--ledger`, `--doc`, `--round`, `--report` (REVIEWER_ID=PATH) and `--out`.
  - `ledger verdict` takes `--ledger`.
  - `ledger defer` takes `--ledger`, `--lid` and `--reason`.
- Cross-refs: `refs/cards.md` has the `## The worker loop` section, with the end check and a replacement step. `refs/approve.md` has `live` and `plan-writes` as steps 1 and 2 and the `accept-findings` approval line.

I conclude no other sentence disagrees because each flag, file name, exit code, error code, verb and ordering claim in the file was matched to a code line above. The text is also accurate about who may accept which rows and when `defer` runs.

Not findings, left out on purpose: the doc does not list `publish-prep` among the verbs that share the blocking-row wait, and it does not mention that the plan target needs `build map` first. Both are missing detail, not errors.
## Counts
blocking=0 medium=1 note=0
