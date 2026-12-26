review: 3 of 4

## In plain words

Background: this is the re-review of the revised build plan for sub-issue 1812 (a resumed `superclaude swarm run` must keep the job file's own settings, and the file's proxy variable names and model names must be used).
What each answer does: No answer needed. The verdict is PASS.
Risks: the findings were checked by reading only, and no test was run. The medium findings from the previous review are still to be handled in the later pass.

| Status | Result |
|---|---|
| DONE | All three earlier blocking findings are resolved. One new minor wording note. |
| NEXT | Run the planned pass that repairs the earlier medium findings, then its one final review. |

## Evidence block

Source: `/tmp/ironclaude-1812b-reflect/c2-diff.txt`. Long lines are cut to the changed part, and `[...]` marks a cut.

### BEFORE (baseline)

```text
< slug: TASK-WF-subIssue1812OfIs-20261225-133044
< [...] are the executor's gate before the single commit (rule R3 of the source).
< [...] This is the one code change in this plan that the sub-issue text does not name.
< [...] tests/swarm/test_inv_suite.py` after the change, with every test passing.
< [...] the builder receives no variable names and reads `T2ProxyUrl`, and the network-error test fails because the answer holds the marker; the direct builder test and the old-record test pass, and the log says so.
< [...] tests/swarm/test_battle_resume_20261120.py` after the change, with every test passing.
< [...] the job record holds names only, the missing-variable error holds names only, and a network error is saved by its class name. [...]
< [...] three environment slots holding other model names (so that today the resume builds its transports): the command exits with a code other than 0 [...]
< [...] and the resume tests fail because the record's names are passed; the three tests marked above pass, and the log says so.
< [...] tests/cli/reflect/test_fallback_slot_factory.py` after the change, with every test passing.
< [...] with every test passing or skipped for a missing tmux.
< [...] The one change the sub-issue text does not name: a network error is now saved by its class name, not its text, and why (Task 5).
< [...] the schema version reaches the side file, while the built-in recipes still write `1.0` into the final text (Task 4).
```

### AFTER (candidate)

```text
> slug: TASK-WF-subIssue1812OfIs-20261225-141143
> [...] Every test command runs with `T2ProxyKey` unset (`env -u T2ProxyKey`), so that no live test sends a request (F1).
> [...] This change and the name-shape refusal of Task 5 (finding F3) are the two code changes in this plan that the sub-issue text does not name.
> [...] tests/swarm/test_inv_suite.py` after the change, with no failure and only the skips the test files declare (F1).
> [...] right after the `_coerce_jobspec` call, raise `PreflightError` when `transport.base_url_env` or `transport.api_key_env` does not fully match `[A-Za-z_][A-Za-z0-9_]*`. The message names the field and never holds the value [...]
> [...] Name shape (F3), once for each of the two fields holding `sk-marker-value`: [...] the same job through the helper `_refused_before_launch` (a `--detached` run) is refused and its output does not hold the value.
> [...] and the name-shape tests fail because the job is accepted (F3); the direct builder test and the old-record test pass, and the log says so.
> [...] tests/swarm/test_tmux_detached.py` (the last file for F3) after the change, with no failure and only the skips the test files declare (F1).
> [...] the job record and the missing-variable error hold only text shaped like a variable name (F3), and a network error is saved by its class name. [...]
> [...] and the send step (`superclaude.cli.swarm.dispatch.dispatch_wave1`) patched by a recording stand-in (F2): the command exits with a code other than 0 [...]
> [...] the two old-record resume tests fail because the record's names are passed, and the third resume test fails because today nothing refuses the resume (F2); the three tests marked above pass, and the log says so.
> [...] tests/cli/reflect/test_fallback_slot_factory.py` after the change, with no failure and only the skips the test files declare (F1).
> [...] tests/swarm/test_tmux_detached.py tests/swarm/test_resume_context.py` after the change, with no failure and only the skips the test files declare (F1).
> [...] The two changes the sub-issue text does not name, and why (Task 5): a network error is now saved by its class name, not its text; a job whose proxy variable field is not shaped like a variable name is now refused (F3).
> [...] a key made only of letters, digits and underscores passes the name-shape check, so it is still saved and printed as if it were a name (F3).
```

Self-check: each quoted AFTER segment was found in the candidate and each quoted BEFORE segment in the baseline, using a fixed-text search (special characters escaped). The roles are not swapped.

## Prior blocking findings

**F1, pass criteria that could not be met: resolved.**
- The four criteria (candidate lines 117, 173, 201 and 230) now ask for no failure and only the skips the test files declare.
- Line 25 runs every test with the proxy key unset, so both live tests skip (`tests/swarm/test_openai_compat.py:627-637`, `tests/swarm/test_e2e_real_proxy.py:76`).
- Lines 80 and 144 still say "every test passing". The files they name have no skip marker, so those criteria can be met.

**F2, wrong fail reason and no stand-in for the send step: resolved.**
- Line 197 adds the stand-in. The patch takes effect because the resume function imports the send step each time it is called (`commands.py:2667`, called at 2908).
- Line 200 gives the third test its own reason, which matches today's code. The builder ignores the record's names, the three environment slots satisfy three workers, and nothing refuses (`commands.py:2856-2865`).

**F3, a key in a variable-name field would be saved and printed: resolved.**
- Line 157 refuses the value before anything is written. The check sits right after `preflight.py:1733`, and both writes come later (lines 1881-1885 and 1937).
- The background run's first check (`commands.py:1340-1347`) runs before the job file is staged (lines 1359-1366), and line 169 tests it. The test helper (`test_tmux_detached.py:673-685`) asserts exit 1, no launch and no new file.
- Both run paths print only the rule, the field and the message (`commands.py:1442-1446`).
- Lines 27, 249 and 252 make the three text corrections the finding asked for.

## New findings

**N1, minor, caused by a changed line, not blocking.** Line 174 says the job record and the missing-variable error "hold only text shaped like a variable name". Read literally that is too wide: the record holds much else, and the error also carries a fixed hint sentence. What is meant is the variable-name fields. The check itself (no variable's value is written under the output folder) does not change.

## Follow-up candidates

None new. The previous review's medium findings (F4 to F7) stay with the later pass. Line 200's claim that the two old-record tests fail today holds only once F4 is repaired (real model names and an unfinished worker). I did not re-grade it.

## What I covered

- **Surface:** the changed lines against the baseline, plus F1 to F3.
- **Dependencies checked:**
  - Skip markers in `tests/swarm` and `tests/cli/reflect`.
  - Existing test values for the two variable-name fields: those passing through the first checks already have the accepted shape.
  - `docs/swarm` mentions of those two fields: none found.
  - Callers of the first checks: only the two `swarm run` paths, so the reflect command is unaffected.
- **Not done:** I ran no commands or tests and did not edit the candidate or start another review. Unchanged text was read only as context.
- **Delivery:** my attempt to message the team lead was blocked by the launch-level guard hook, so this reply is the only copy of the report.

## Verdict

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

verdict: PASS

## Findings block

```findings-v1
{"id": "N1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the job record and the missing-variable error hold only text shaped like a variable name (F3)", "refs": ["F3"], "claim": "The reason given in this acceptance criterion is worded too widely, since it means only the variable-name fields, though the check itself is unchanged."}
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
{"prior": "F3", "status": "resolved"}
```
