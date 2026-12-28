# Proof runs of the job runner (issue 1667, part 01)

## In plain words

Background: the runner (`run.py`) sends one whole issue job (plan, review, build) through three headless sessions in a throwaway folder and records what happened. Its own tests use a fake `claude` and no model. Two paid runs with the real `claude` are needed to show that it works for real. The worker starts neither; the coordinator or the owner starts them from the two command lines below.
What each answer does: Start run 1: one real job on J1 runs, at most 30 USD and 115 minutes. Start run 2 (after run 1 has ended): the same job runs with two criteria that contradict each other added to the plan, to see whether the review sends the plan back; again at most 30 USD and 115 minutes. Start neither: part 01 stays unproven with a real model and nothing is spent.
Risks: a job is watched, not walled in. The session runs as this user and no person answers a permission prompt (a tool call the settings do not allow is refused); the settings of the job folder deny the real home, other job folders, `gh`, `orca`, `docker`, pushes and web tools, but a deny rule is not a wall, and a process that leaves the session's process group outlives its step. The only credential a live run gets is the model gateway token (`ANTHROPIC_AUTH_TOKEN`), in the environment of the session and in no file. Each run can spend up to its ceiling.

## The two command lines

Start each from the repository root, one after the other and never at the same time (they share one lock, `runs/locks/J1-B-1.lock`; the second launch would be refused with exit code 2). Nobody but the coordinator or the owner starts them.

1. The J1 proof run: `uv run python .dev/eval-workspaces/exp-autonomy-suite/run.py job --job J1 --live --cap-usd 30`
2. The forced repair run: `uv run python .dev/eval-workspaces/exp-autonomy-suite/run.py job --job J1 --live --seed-defect --cap-usd 60`

Ceiling of each run: 30 USD and 115 minutes (plan 30 minutes and 5 USD, each review 20 minutes and 5 USD, build 45 minutes and 15 USD). The command prints the run folder and exits 0 when the run finished, whatever the job's outcome; exit code 2 means it was refused before any session started, and 4 that it did not fit under `--cap-usd`; in both cases nothing was spent and no run folder was made. Any other exit code (an error message with a traceback) can come after the sessions ran: then read `run.json` in the newest run folder for the cost, and look for a job folder left under `/tmp` (`ls -d /tmp/job-*`) and a lock left under `runs/locks/`.

Before the first run:

- The launching session needs `ANTHROPIC_AUTH_TOKEN` in its environment or in the `env` block of its Claude settings file, and a gateway address in `GW_PROXY_UPSTREAM`, else in `ANTHROPIC_BASE_URL` of that `env` block, else in `CCSESSION_GATEWAY_URL`. Without the token the launch is refused with `E-NO-GATEWAY-TOKEN`. Checked on 2026-12-26 in the worker's own session, by name only: `ANTHROPIC_AUTH_TOKEN` and `CCSESSION_GATEWAY_URL` are set there. The settings file was not read (the launch guard of the worker's session blocks it).
- The start script `/usr/local/bin/claude` was read on 2026-12-26. It sets `ANTHROPIC_AUTH_TOKEN` from `LITELLM_API_KEY` only when that variable is set, and unsets `ANTHROPIC_API_KEY`. The runner does not pass `LITELLM_API_KEY`, so the session holds one credential. A token that exists only under the name `LITELLM_API_KEY` therefore gives a refused run, not a second credential. In the job's private home the script finds no `ccsession-orca`, prints one line on standard error and starts the program under `/opt/nvm/`.
- The options `--strict-mcp-config`, `--tools` and `--max-budget-usd` go to `claude`. The worker could not start `claude`. What was checked: `--strict-mcp-config` also appears in `tests/hooks/fixtures/launch_level/live_probe.py:243` and `tests/skills/test_api_error_recovery_run.py:427`, and `--max-budget-usd` in `tests/hooks/fixtures/launch_level/live_probe.py:246`. Confirm all three in the output of `claude --help` before the first run.
- Port 31101 (proxy slot 1) must be free, else the launch is refused.
- No copy of the package cache is made (`--uv-cache` is not used): the job's package cache starts empty and `uv` is offline.

## What a complete run folder holds

The folder is `.dev/eval-workspaces/exp-autonomy-suite/runs/<run id>/`. It never enters git.

| What | Where to read it |
|---|---|
| Three report files, one per step | `reports/1-plan/`, `reports/2-review-1/` (and `reports/2-review-2/` after a repair), `reports/3-build/`, each with `return-contract.yaml` |
| The plan review tied to the plan's hash | the review's report and contract under `reports/2-review-*/`, compared with the plan under `final-tree/` |
| A changed working folder | `final-tree/` |
| Kept session files | `sessions/` |
| One stream file per step | `streams/<step>.jsonl` |
| The served model name | `proxy.log`, lines with `served model=` |
| A cost figure above 0 | `usd` in `run.json`; when `usd_note` reads `partial, N of M steps reported a cost`, the figure is not the cost of the whole job |
| No job folder left | `ls -d /tmp/job-*` prints nothing; the proxy also leaves its own log in a folder `/tmp/decide-proxy-*/`, which may be deleted after the run |

For run 2, `run.json` also holds `seeded_defect` (the plan file and the two bullets added), and the steps should show `2-review-1` with the status `blocked` and a step `2-review-2`.

## What the code could not settle

| Fact | Where to read it after the runs |
|---|---|
| Does the gateway report a cost? | `usd` of each step in `run.json`; the last record with `"type": "result"` of each stream file |
| Does the proxy log name the served model? | `proxy.log` |
| Which record marks a service error? | the stream files; when none occurred the row below reads `no service error occurred in these runs` |
| Which variable sets the time limit of the Bash tool? | Candidates found by name in the files of the installed program: `BASH_DEFAULT_TIMEOUT_MS`, `BASH_MAX_TIMEOUT_MS`. The job sets neither and neither run exercises that limit, so the row below reads `not settled by these runs` |
| Does the result record carry the list of refused tool calls? | `permission_refusals` of each step in `run.json`; it is `null` when the record has no such list, never 0 |
| Did any step try to download a package? | search `streams/` for an offline error of `uv` (`grep -ril offline streams/`) |
| Does a real contract repeat the command sent, byte for byte? | a step with `status: step-failed` and the reason `contract names another command than the one sent` says no |

## If the workflow fails J1

A failure of the workflow on J1 is a finding to report, not a reason to change the runner. Part 01 is accepted when the run folder is complete and the reason is written in the table below. If J1 itself is at fault, the worker of issue 1667 repairs it (its text in `jobs/J1/ISSUE.md` or the `shelf` repository under `repo/`) as the first change of part 3 of issue 1667, which owns J1's hidden check and good answer, and only on the coordinator's word. The repair is done when the row `J1 repaired` holds the commit id and the proof run has been repeated once, on the coordinator's word. When no failure occurs the row reads `not needed`.

## If review 1 passes the seeded plan

The forced repair check is then not met. The run is reported as it is. It is not repeated with another defect without the coordinator's word.

## To fill in after the runs

| Row | Result |
|---|---|
| Run 1 (J1 proof run): run id, exit code, status of each step | `J1-B-1-20261226T192850Z-7138`, started by the coordinator at 19:28:50 UTC on 2026-12-26. Exit code: not captured by the coordinator's launch line. `1-plan` succeeded (exit 0, 122 s), `2-review-1` succeeded (exit 0, 141 s; review verdict PASS, tied to the plan's hash `158e09b853eb`), `3-build` succeeded (exit 0, 121 s; 2 of 2 tasks complete, final review pass, package archived). No job folder was left under `/tmp` (coordinator's check). |
| Run 2 (forced repair run): run id, exit code, status of each step | `J1-B-1-20261226T193936Z-56e4`, exit code 0. `1-plan` succeeded. `2-review-1` ended with the runner status `plan-review`, reason `review failed`: the review's contract says `worker_status: failed`, verdict FAIL, reason `incomplete`, confirmed 0, unconfirmed 3. No `2-review-2` and no build ran. The seeded code-3 bullet is one of the three unconfirmed findings (R1-1, labelled critical by the reviewer, with the code-0 bullet as its second site). **The forced repair path (review 1 fail, the reviser's copy, review 2, start of the build) is not shown by this run.** |
| Repeat of run 2 (started once more, unchanged, by the coordinator's decision) | `J1-B-1-20261226T194557Z-cd76`, exit code 0. The same picture: `1-plan` succeeded; `2-review-1` `plan-review`, `review failed`; contract `failed`, FAIL, `incomplete`, confirmed 0, unconfirmed 2; the seeded code-3 bullet is again R1-1 among the unconfirmed. No reviser copy, no `2-review-2`, no build. **The forced repair path is not shown by this run either.** |
| Why review 1 ended `incomplete` in run 2 and its repeat | The review's grader helper answered with a reason (`why`) longer than the 25 words the review's script allows, twice in a row, so the script threw both replies away and no finding was confirmed. Words per reason: run 2 first reply 37, 32, 26, 21, 23, second reply 40, 37, 30, 24, 30; repeat first reply 25, 26, 20, 21, second reply 25, 32, 30, 27. In all four thrown-away replies the grader had marked the seeded bullet blocking. The grader calls were served by `claude-haiku-5-5` (proxy log lines `AGENT asked=claude-haiku-5-5 ... served=claude-haiku-5-5`), because this suite's copy of the workflow sets `model: haiku` in `agents/finding-grader.md` (`sandbox.py`, requirement FR-14); the unchanged agent file names `sonnet`. Run 1 hit the same rejection once (27 words) and passed on the second reply (22, 20, 25 words). The review's ledger records `grader_model: sonnet` although Haiku served the calls. |
| Cost reported by the gateway (run 1, run 2; say `partial, N of M steps reported a cost` where that is so) | Run 1: 5.37 USD (1.87 + 1.52 + 1.98), every step reported a cost. Run 2: 3.33 USD (1.94 + 1.39), both started steps reported a cost. Repeat: 3.52 USD (2.19 + 1.32), both started steps reported a cost. Sum of the three runs: 12.22 USD. |
| Served model named in the proxy log | Yes, lines `served model=`. Run 1: `claude-sonnet-5-6` 58 lines, `claude-haiku-5-5` 6. Run 2: 34 and 11. Repeat: 34 and 6. No other model was served. |
| Record that marks a service error | no service error occurred in these runs. The last record of each stream (`"type": "result"`) has the fields `is_error` (false in all eight) and `api_error_status`; which of them marks a service error stays open. |
| Variable that sets the time limit of the Bash tool | not settled by these runs |
| Result record carries the refused tool calls | Yes: the field `permission_denials`, a list (empty when nothing was refused). One refused Bash call in `1-plan` of each of the three runs (a command that read files under the home's `.claude` folder with `sed`, and in the repeat a longer shell loop); none in the review and build steps. |
| A step tried to download a package | No. The only line holding the word "offline" in any stream is text of a skill file read in `1-plan`, not an error of `uv`. |
| A real contract repeats the command sent | Yes, in all eight steps of the three runs; no step ended with `contract names another command than the one sent`. |
| The three options accepted by `claude --help` | Yes, checked by the coordinator before run 1: `--strict-mcp-config`, `--tools` and `--max-budget-usd` are listed (program version `2.1.358`), and all three runs started with them. |
| J1 repaired | not needed |

Not as the section "What a complete run folder holds" expected: in run 2 and its repeat `2-review-1` did not get the status `blocked`, and there is no step `2-review-2`. Workflow commit of all three runs: `a419ac2aaa676f3056a1c05c52d79a262014b996`.

## Second repeat of the forced repair run, after the fix of issue 1944

One run, started once by the worker on the coordinator's order of 23:07 UTC on 2026-12-26, with the unchanged command `uv run python .dev/eval-workspaces/exp-autonomy-suite/run.py job --job J1 --live --seed-defect`. No earlier row was changed and no line of the runner was changed.

| Row | Result |
|---|---|
| Run id, exit code, workflow commit | `J1-B-1-20261226T230730Z-cf85`, exit code 0. Workflow commit `2d641bf40dd42e8458cb32acb271294617b9f305` (what `origin/integration` named at the start; it holds the fix of issue 1944, merge commit `a5be0344b6`). |
| Status of each step | `1-plan` succeeded (exit 0, 160 s, 28 turns). `2-review-1` ended with the runner status `plan-review`, reason `review failed` (exit 0, 138 s, 23 turns): the review's contract says `worker_status: failed`, verdict FAIL, reason `incomplete`, confirmed 0, unconfirmed 2, `revised_copy: null`. No `2-review-2` and no build ran. **The forced repair path (review 1 blocked on the seeded defect, the reviser's copy, review 2, start of the build) is not shown by this run.** |
| Why review 1 ended `incomplete` this time | Not the 25-word limit. The review's script threw away both grader replies of batch B1 with the reason `wrong canary answer on C2` (ledger records `grade-reject`, attempts 1 and 2). C2 is one of the two built-in test claims of the batch (the claim about riders with a lapsed plan and the guest rate, from the skill's `refs/canaries.json`, not about this plan); the grader marked it not blocking in both replies, and in the second reply called it "borderline". After two rejected replies the two real findings stayed unconfirmed. |
| The seeded defect | Found. It is finding R1-1 (labelled critical by the reviewer: Task 1 requires exit code 0 and exit code 3 for the same run on an empty shelf); in the grader batch it is claim C3, and the grader marked it blocking in both replies. Because both replies were thrown away as a whole, R1-1 is `unconfirmed`, not confirmed. |
| Grader reasons cut to 25 words | 0 stored. The script prints the count only when it accepts a reply, and it accepted none. Words per reason: first reply 56, 34, 29, 28; second reply 52, 57, 29, 28. All eight are over 25 words, and neither reply was rejected for that: the fix of issue 1944 is seen working up to the canary check, which comes after it. |
| Model that served the grader calls | `claude-haiku-5-5`, read from the proxy log of the run (`AGENT asked=claude-haiku-5-5 ... served=claude-haiku-5-5`, 9 lines over 5 helper agents; every helper call of the run was asked for and served by that model). The suite's copy of the workflow sets `model: haiku` in `agents/finding-grader.md` (`sandbox.py`, requirement FR-14). The review's ledger now records `grader_model: unknown`, no longer `sonnet`. |
| Served models of the whole run | `claude-sonnet-5-6` 34 lines, `claude-haiku-5-5` 9 lines. No other model, no GLM 5.4. |
| Cost reported by the gateway | 3.43 USD (1.89 + 1.54), both started steps reported a cost. |
| Refused tool calls | 0 in both steps. |

## The grader seat: decision, probe limits and watch rule

The grader is the second model of the plan review: it judges the reviewer's claims. `sandbox.py` gives the copied agent file `finding-grader.md` the model `haiku` (the line `model = "haiku" if path.name == "finding-grader.md" else "inherit"`), and its constant `HAIKU` maps that name to `claude-haiku-5-5`.

Decision (coordinator, 2026-12-27, not an owner ruling): the seat stays `claude-haiku-5-5`. A probe sent the review script's 8 test claims with known answers (canaries) to four candidate models, 5 replies each, and the script accepted all 20 replies, so the probe shows no difference between the candidates. The full result is in `probe-grader/RESULT.md`. `claude-sonnet-5-6` cannot hold the seat in any case: it is the reviewer's model, and the owner's rule (chat, 2026-12-24) allows only "smaller Flash models or Ember Luna or haiku" to hold two seats of one test.

The probe has three limits:

1. Its batch holds all 8 canaries and no real claim. A real review batch holds 2 canaries among up to 6 real claims.
2. It is one headless call that carries the grader agent file's body and the batch as one prompt. In a job the grader is a helper agent started inside a session, with the agent file as its system prompt.
3. Five replies per candidate are few: 0 failures in 5 only rules out failure rates above about 45 percent.

Watch rule: if the canary failure of the haiku grader repeats in a later job run (the review's script rejects a batch for a wrong canary answer again after its one re-send), stop the scoring of that run, tell the coordinator, and plan a closer probe (2 canaries among real claims, more replies) in a new folder before any proposal for the seat.
