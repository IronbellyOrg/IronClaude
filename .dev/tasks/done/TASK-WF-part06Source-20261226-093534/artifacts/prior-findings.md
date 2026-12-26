review: 2 of 4

## In plain words

Background: this is the second review of the build plan for part 06 of issue 1765 (three small faults of the swarm command line). The first review found one blocking fault. A separate planned test, "the script gives the same answer as the command's own check", already passed today for five of its six environments, so the plan's proof that new tests fail first could not be produced.
What each answer does: No answer needed.
Risks: the fault is repaired and I found no new blocking fault. One small note remains: the command that saves test evidence still names the old, archived plan. Everything here comes from reading; I ran no test or command.

## Evidence block

Taken from `/home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/reflect/rereview-TASK-WF-part06Source-20261226-0935/diff-w.txt`.

BEFORE (baseline)

```text
< slug: TASK-WF-part06Source-20261226-084437
< Write the tests first, in `tests/swarm/test_t2_env_contract.py`. Each test runs the script with `bash` in a clean environment (`env` holds only the listed variables and a `PATH` whose first entry is a temporary folder). That folder holds a stand-in `uv` and a stand-in `python3`, both small shell scripts that start the test's own Python (`sys.executable`): the stand-in `uv` answers `--version` and passes the arguments after `run python` on. The key in every case is a made-up marker value.
< - Same verdict: for each environment above, the script exits 0 exactly when `read_env(env)` returns without raising (one parametrized test).
< - The key: in every case above, the marker value of the key appears neither in the standard output nor in the error output.
< - Package cannot be imported: with stand-ins that start Python with `-S` (no installed packages are loaded), the script exits 1, does not print "environment ready", and the output says the environment contract could not be checked. Fails today (the script never imports the package).
```

AFTER (candidate)

```text
> slug: TASK-WF-part06Source-20261226-093121
> Write the tests first, in `tests/swarm/test_t2_env_contract.py`. Each test runs the script with `bash` in a clean environment (`env` holds only the listed variables and a `PATH` whose first entry is a temporary folder). That folder holds a stand-in `uv` and a stand-in `python3`, both small shell scripts that start the test's own Python (`sys.executable`): the stand-in `uv` answers `--version` and passes the arguments after `run python` on. The key is a made-up marker value in every case except blank credentials, whose key holds only spaces (review finding F1).
> - Each of the six environment cases above also asserts that the script exits 0 exactly when `read_env(env)` returns without raising and, except blank credentials, that the marker value of the key appears neither in the standard output nor in the error output; neither check is a separate test (review finding F1).
> - Package cannot be imported: with stand-ins that start Python with `-S` (no installed packages are loaded), the script exits 1, does not print "environment ready", the output says the environment contract could not be checked, and the marker value appears in neither output (review finding F1). Fails today (the script never imports the package).
```

## Prior blocking finding F1: resolved

The separate same-answer test and the separate key test are gone, and their checks now sit inside the six environment cases (candidate line 133). No new test case now passes before the change without being named.

The repair matches what was asked:
- All six cases check that the script's answer equals the command's own check.
- The five cases that set the made-up key, and the package case (line 134), check that the key is not printed.
- The blank-credentials case has a key made of spaces and no key check, and line 125 names that exception.
- The acceptance line (line 137) still names three cases that pass today.

I traced each case against today's `scripts/swarm_env_readiness.sh` and against `read_env` (the command's own check, `src/superclaude/cli/swarm/transports/openai_compat.py` lines 241 to 301; it skips some models at lines 201 to 203).

| Case (plan line) | What the script does today | Result of the planned checks today | Matches the plan |
|---|---|---|---|
| Skipped models only (127) | Counts the skipped model and says ready | Same-answer check fails; key check passes | Fails, as stated |
| Sparse slots (128) | Reports 3 models, exits 0 | Same-answer and key checks pass; model count check fails | Fails, as stated |
| Enough models (129) | Exits 0, no sentence on what "ready" covers | Same-answer and key checks pass; sentence check fails | Fails, as stated |
| Blank credentials (130) | Exits 1, names `T2ProxyKey` | Passes; no key check | Passes, as stated |
| White-space slots (131) | Exits 1 | Passes | Passes, as stated |
| Missing address (132) | Exits 1, names `T2ProxyUrl` | Passes | Passes, as stated |
| Package cannot be imported (134) | Exits 1 because the dependency checks fail; no "could not be checked" text | Key check passes; message check fails | Fails, as stated |

That gives four failing and three passing cases, which agrees with line 137. The script never prints the key value today (lines 144 to 148), so the added key checks change no case's before-state.

The source's acceptance check ("Its verdict equals that of read_env() for the same environment. It never prints the key") is still tested in substance. The answer is compared in all six environments, and the key is checked wherever there is a real marker that could leak. The package case rightly has no same-answer check, because the test process can import `read_env` while the script cannot.

No other line of the plan still points to a separate same-answer or key test. I searched for "Same verdict", "same-verdict", "The key:", "parametrized" and "verdict"; the only hits are Task 3 (line 101) and unrelated wording (lines 114 and 154). The changed sentence about the key agrees with every case and with line 22 ("a made-up key value and never a real one").

## New findings

**N1 (Note, origin=unchanged).** Candidate line 24 still passes `--owner TASK-WF-part06Source-20261226-084437` to the command that saves test evidence. It depends on the changed line `slug: TASK-WF-part06Source-20261226-093121` (line 6), because 084437 is now the archived plan. The owner value only names the git-ignored folder that holds the raw test output (`src/superclaude/cli/evidence/spool.py` line 132), so that output lands under the old plan's name. No check or deliverable rests on it. The fix, if wanted, is to use the 093121 name.

## Follow-up candidates

None. As instructed, I did not recheck the medium findings and notes of review 1.

## What I covered

- The three changed places: the plan's name line, the sentence about the key, and the test list of Task 4.
- The prior finding F1 and the plan lines that depend on the changes.
- The source requirements, the readiness script, `read_env` and its helpers, the existing test file `tests/swarm/test_t2_env_contract.py`, and how the evidence command uses the owner value.
- Self-check: all four AFTER lines were found in the candidate and all five BEFORE lines in the baseline.
- Not done: I ran no command or test and did not recompute the three file hashes.
- Delivery: sending this to `team-lead` was blocked by the launch-level guard hook, so it is returned only as this reply.

verdict: PASS
scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"id": "N1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "--owner TASK-WF-part06Source-20261226-084437 -- <the pytest command>", "anchor2": "slug: TASK-WF-part06Source-20261226-093121", "refs": [], "claim": "The raw test output of this plan is stored in a folder named after the archived plan instead of this one."}
```
