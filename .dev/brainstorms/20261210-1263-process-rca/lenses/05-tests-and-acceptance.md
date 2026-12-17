# Lens 05: tests and acceptance (issue 1263 process RCA)

Tags: [V] VERIFIED (opened or run by me), [I] INFERRED, [U] UNVERIFIED, [M] MISSING. Line numbers cite `origin/integration` (8ba750f63) unless noted. Test files read at HEAD 199aa3860 were checked against integration with `git diff --stat`: no difference in `tests/asks`, `tests/sweep/test_ledger_input.py`, `tests/sweep/test_project_scope.py`.

## 1. Stage and scope

The stage is the tests written under issues 980, 755 and 1094, the suites that served as gates, and the rules and skills that tell an author which tests to write.

- `tests/asks/test_asks.py`: the only test file for `src/superclaude/cli/asks/`; 32 test functions [V].
- Paid suite: `tests/paid/{harness,test_terminal_asks_real,test_harness}.py`; marker `paid_real`, skipped without two switches (`pyproject.toml:149`) [V].
- Wording pins: `tests/skills/test_worker_contract.py` (`RULE_PHRASES["run-rule"]`, 8 phrases, lines 710-723 at HEAD) and `tests/skills/test_run_use_procedure.py` [V].
- Producer-side tests: `tests/sweep/test_ledger_input.py`, `tests/sweep/test_project_scope.py` [V].
- Policy text: `src/superclaude/core/RULES.md:87`, `docs/developer-guide/testing-debugging.md`, `src/superclaude/commands/{test,validate-tests}.md`, the `tdd` command backups in `~/.claude/commands/sc/`, `src/superclaude/core/HOW-WE-WORK.md:128`, `.github/workflows/test.yml:47` [V].

## 2. Evidence reviewed

`tests/asks/test_asks.py` (most of it); `src/superclaude/cli/asks/{relay,commands,net}.py`; `src/superclaude/cli/sweep/{commands,probes,scope}.py` (Run binding and ledger fallback); `tests/paid/harness.py:396,515-565`; `tests/paid/test_harness.py:336`; the enrichment files; a scratch replay (6b). Not read in full: the T11 review prompt, the PR #1257 results file [U].

## 3. What this stage should have caught, and why that is fair

- Issue 980 asked for "a real, paid end-to-end suite" (issue body `## Test plan`; enrichment 1.1) [V]. The command that fails is the automation's own command line (`net.py:21-24`, `PROMPT` = "Run: superclaude asks relay --send ...", no `--run`) [V].
- The producer's multi-Run output was pinned a week before the consumer existed: `tests/sweep/test_ledger_input.py:110-117` asserts that an unbound sweep returns `scope.runs == [RUN, RUN2]`; `test_project_scope.py:438` and `:460` pin two Runs and zero Runs (commits `f71fed3a8`, 2026-11-26, and `7c581a897`, 2026-12-03) [V]. `relay.single_run` (`relay.py:127-131`) returns None for anything but exactly one Run [V]. The consumer's input shape was therefore documented by tests, and nothing connected the two.
- 755's debate assigned INV-003 (a restart may leave the coordinator bound to no Run) to "the phrase-pinned test plus a disposable restart test" (enrichment 2.2) [V].

## 4. What it actually checked

| Case | What exists |
|---|---|
| Zero Runs in scope | None. `payload_of` hard-codes `"runs": [RUN]` (`test_asks.py:53`); literals at 88, 262, 266 are one Run [V]. |
| Several Runs | One test, lines 334-344, asserts `failed[0]["reason"] == "no single Run to send to"` as the expected result [V]. |
| Real CLI entry | None. Only `install-net --dry-run` (503-514) and "needs a mode" (517-521) invoke the group [V]. |
| Fresh process, no binding | None. `run_sweep()` with no Run is pinned as argv only: `"--run" not in seen["argv"]` (534-535), with a fake subprocess returning exit 1 [V]. |
| Real automation command line | `grep 'PROMPT\|net.PRECHECK'` over the file: no hit [V]. `FakeOrca` (384-403) checks flags only (413-420) [V]. |
| Real sweep JSON into the relay | Lines 538-607 build one result by hand with `runs=(RUN,)` and call `run_sweep(RUN)` with the subprocess faked [V]. |
| Paid suite | Every relay command passes `--run {run_id}` (`harness.py:515-518, 536-539, 553-558`); the comment at 396 says the shell is deliberately unbound; `install_real_net` (561-) replaces the precheck and the whole prompt, and its docstring lists `--run` among "three test-only changes" [V]. |
| Restart / fresh coordinator session (755) | The run-use test restarted the Orca runtime with plain-shell workers; Claude agent workers "not tested" (result file Notes, per enrichment 3.4) [V via enrichment]. No test starts a Claude session with no binding [M: searched `fresh|unbound|not bound` in the procedure]. |

These cases had to appear as inputs of `send`/`check` in `test_asks.py`, in a CLI-level test of `relay_command`, and in paid case C5. Several projects appear only as the ask filter (59-89), with the scope fixed [V].

## 5. Why it missed (causal chain)

1. The file's docstring states the design: "Every test uses a fake sweep, a fake sender and a fake Orca runner" (`test_asks.py:3-4`) [V]. The sweep fake is `lambda: (payload, "")`, so the producer's variable output (the Run count) became a constant chosen by the test author [V].
2. The constant is one Run. The one deviation (334-344) turned the failure branch into a passing, "expected" outcome. A green test certified that the string exists, not that production avoids it [V for the test; I for the reading].
3. Nothing ran the CLI wiring (`commands.py:38-62`), so `functools.partial(relay.run_sweep, None)` (the production default) never met a sweep that answers "no binding" [V].
4. The paid suite was the only real run, and it supplied the one value production lacks. It ran a different automation: its own prompt, isolated HOME, `--run` appended. The disclosure sits in a docstring (`harness.py:561-566`) while `test_terminal_asks_real.py:1-8` says the suite proves "the real relay path" [V]. C5 passed on 2026-12-08 per the PR #1257 body [V via enrichment 3.3], which makes it green for a command production does not run [I].
5. The gate did not name the relay tests. T11's AC3 ran `uv run pytest tests/sweep tests/skills/test_worker_contract.py -q`, not `tests/asks` (tasklist lines 148-150) [V via enrichment 2.1]. Review compares the diff to the task's own AC (`sc-implement-protocol/refs/qa.md:9`) [V], so the omission was invisible to it.
6. Wording tests cannot fail on an omission. `run-rule` checks 8 substrings (`test_worker_contract.py:710-723`); `test_rule_check_fails_when_rule_removed` proves only that the checker notices a deleted phrase [V]. `WORKER-CONTRACT.md:103` names no lookup of "the project's existing Run", so a pin on the words that exist stays green [V]. Augment made a related remark on PR 977 (outcome clauses not pinned, `test_worker_contract.py:593`) [V via enrichment 4.2]. `test_run_use_procedure.py` checks headings, required strings and row shape of a markdown file [V]; the PASS behind it was a manual run [V via enrichment].
7. No policy asks for state coverage. `RULES.md:87` ("No Mock Objects") governs delivered code [V]. `/sc:test` runs existing tests (`test.md:20-35`) [V]. `sc:validate-tests` checks tier-classification YAML [V]. `/sc:tdd` generates technical design documents (`HOW-WE-WORK.md:63`), so no skill means test-first [V]. The only red-first rule covers small fixes in the troubleshoot route (`HOW-WE-WORK.md:128`) [V]. No test-policy text on fresh sessions, unbound state or failure scenarios in `docs/developer-guide` [M]. CI runs `pytest -n auto` (`test.yml:47`) with `paid_real` skipped [V].

## 6. Deficient characteristics

Never asked: binding state (zero, one, several Runs) as a test input; a producer-consumer contract (the fake was not built from the producer's tests); a test of the exact production command line as a fresh process; a test policy that a fake of a variable producer needs one case per documented output shape.

Asked and answered wrongly: "what if several Runs?" was answered by asserting the failure message as correct (`test_asks.py:334-344`); "does the real automation work?" by a modified automation disclosed only in a docstring (`harness.py:561-566`); "does the coordinator rebind after a restart?" by a runtime restart with plain shells; "is the rule kept?" by "are these 8 phrases kept?".

## 6b. Smallest test that fails today, and the replay

What the missing test class is: a state-matrix test of the production command, run as a fresh process, over the binding states the producer documents (zero, one, several Runs).

Pseudo-test (report only; no file created):

```
def test_unbound_fresh_process_delivers_the_ask(ledger_runs):   # params: [R1], [R1, R2], []
    env: no Orca binding; ORCA_CLI_COMMAND = fake `orca` (run-current -> "No Run is bound to this
         terminal."; worker-list -> one project worker per ledger Run; send -> recorded)
    state: run-ledger.json with ledger_runs tied to the project; marker transcript
           tests/sweep/fixtures/synthetic-ask-c1-marker.jsonl under HOME/.claude/projects/<key>
    cmd = the command inside net.PROMPT        # read from the constant
    result = subprocess.run(cmd, cwd=project, env=env)
    assert result.returncode == 0 and exactly one recorded send addressed to the project's Run
```

Cheaper form (about 8 lines, `test_asks.py` style): feed `relay.send` the payload shape that `test_ledger_input.py:110-117` already pins (`scope.runs == [RUN, RUN2]`, then `[]`) and assert `out["failed"] == []`. It fails today with the 1263 string. Which Run the send must reach in the several-Run case is what the spec never said; the fixture has to designate it (for example, the only Run with an open coordinator), so writing the test forces that question [I].

Replay (ran in a scratch directory under `/tmp`, removed on exit; repository untouched) [V]. Source trees came from `git archive` of `49014b66e` and of `origin/integration`; command `superclaude asks relay --send` in a scratch git project, `env` with a fake `orca` on `ORCA_CLI_COMMAND`, a hand-built `run-ledger.json`, and the repository's own marker transcript fixture:

| Source | Ledger Runs tied to the project | Exit | Sends | Summary |
|---|---|---|---|---|
| 49014b66e | 1 | 0 | 1 | relayed 1 |
| 49014b66e | 2 | 1 | 0 | failed: "no single Run to send to" |
| origin/integration | 1 | 0 | 1 | relayed 1 |
| origin/integration | 2 | 1 | 0 | same failure |
| origin/integration | 0 | 1 | 0 | same failure |

The zero-Run case was not run at 49014b66e [U] (same `single_run` body, `git show` per enrichment 5.1 [V]). Limits: the fake `orca` row shape follows `probes._list_row_path` and is not checked against live Orca [U]; a host with no ledger file makes the sweep exit before the relay (`sweep/commands.py:548-560` raises BindingError) and was not run [I]. One Run in the ledger passes even when unbound, which is why every one-Run fixture in the suite stays green [V].

## 7. Refactor proposals (ranked)

1. **Unattended command: AC runs its exact production string as a fresh process over the binding states.** Change: add a rule to `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` (near line 18, which bars a verification-only task, so the check must sit inside the implementing task): a task that adds a command named in an automation, launch prompt or contract carries an AC that runs the string read from that constant, with a fake Orca, for zero, one and several Runs. Cost: one reusable fake-orca fixture (`tests/sweep` has `env.orca.respond`) and a few AC lines. REPLAY TEST: run the 6b table's two-Run row against `49014b66e` as a three-way parametrized pytest case; it exits 1 and fails. Risk: the fake can drift from real Orca; reuse the captured no-binding fixture (`test_probes_allowlist.py:905`).
2. **Consumer tests take the producer's real output.** Change: replace `payload_of` (`test_asks.py:44-56`) by a builder that calls the sweep test environment with N ledger Runs (`test_ledger_input.py:110`), and add a line to `docs/developer-guide/contributing-code.md`: a fake of a variable producer needs one case per output shape its tests pin. Cost: about one hour. REPLAY TEST: at `49014b66e` with N=2 and N=0, `relay.send` returns a failed row, so the case fails. Risk: couples two test files (the intent).
3. **Free paid-suite fidelity check.** Change: a test in `tests/paid/test_harness.py` diffs the argv of `install_real_net` against `net.create_args` and the command in `net.PROMPT`, and asserts the difference equals `{name, precheck, prompt}` plus a reviewed list; an altered token production lacks (`--run`) must be named in the PR body's "Not proven live" section (as PR #1111 had). Cost: about 30 lines. REPLAY TEST: at integration the diff contains `--run`, so the test fails until the list names it. Risk: documents the gap rather than closing it.
4. **Reviewer question on wording versus behaviour.** Change: in `sc-implement-protocol/refs/qa.md` add: "Does a test exercise the behaviour the rule is for, or only its wording? For each input state of the unit's real callers (zero, one, many; fresh, restarted), name the test or say none." Cost: one checklist line plus model cost per review. REPLAY TEST: re-run the T11 review prompt (`.dev/tasks/done/TASK-WF-planTheFixForIss-20261202-181322/artifacts/retries/T11/prompt-1-1.md`) with the question and check that it lists `scope.runs` of length 0 and 2 as untested; a model run, not deterministic [I]. Risk: generic answers; a checklist without evidence gives false comfort (research-light, item 5).

## 8. Open questions and what I could not verify

- Whether the failing host had two or more ledger Runs in scope (1263 reports 92 host Runs; unverified there) [U]. The replay shows the two-Run and zero-Run branches fail, not that production hit them.
- Whether the fake `orca` shape matches live Orca for `run-current` and `worker-list` [U].
- Whether the 1263 fix worker already added a CLI-level test [U].
- What the T11 reviewer received besides the AC [U].
- Whether the PR #1257 C5 run used `harness.py` as on integration (its line numbers differ from HEAD) [U].
