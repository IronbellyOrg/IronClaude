review: external (coordinator), of TASK-WF-part04Source-20261227-071941

Source of the findings: the coordinator's message msg_670f77f58a0a of 2026-12-27, answering msg_673aaf576adc. The coordinator's verdict is FAIL. The measurements below the first finding were made by the worker.

## Findings

**F27, Blocking (Safety): the single pattern of the second check is too slow on long repeated "gh >" text** (plan lines 35 and 36). The hook is killed after 5 s and a killed hook lets the command run. The coordinator's temporary copy, given 65,000 characters of "echo gh >gh >..." followed by "; git push --force origin master", was killed at 5 s; the guard of today refuses it in 3.3 s.
Fix: match in two steps (first `gh` plus the redirection or brace, then search only the rest for `auth`), and add a timed test.
Worker measurement on the same text, the added check alone: one pattern 2.8 s; the two-step form with a first plain test that the text holds both `gh` and `auth` 0.002 s to 0.064 s on six long made-up texts.

**F28, Blocking (Missing): three documents would still state guard version 8**: `docs/developer-guide/branch-protection.md:133`, `docs/developer-guide/release-pipeline.md:56`, `docs/user-guide/freshness-hooks.md:63`.
Fix: add them to the files that change and to the version search.

**F29, Blocking (Missing): three guard test files are not run**: `tests/hooks/test_launch_level_guard_worker.py`, `tests/hooks/test_launch_level_guard_speed.py`, `tests/cli/test_install_hooks.py`, the speed test above all.
Fix: add all three to the test run of Task 2.

## Findings block

```findings-v1
{"id":"F27","severity":"CRITICAL","blocking":true,"category":"safety","anchor":"(^|[^[:alnum:]_.-])gh[[:space:]]*([0-9]*[<>]|&>|[{]).*[[:space:]<>{},]auth","refs":[],"claim":"The one-pattern second check can push the hook past its 5 second limit, and a killed hook lets the command run."}
{"id":"F28","severity":"MAJOR","blocking":true,"category":"missing-requirement","anchor":"Only these files change outside this package:","refs":[],"claim":"Three documents would keep stating guard version 8."}
{"id":"F29","severity":"MAJOR","blocking":true,"category":"missing-requirement","anchor":"tests/hooks/test_launch_level_guard_l2_tokens.py -q -p no:cacheprovider","refs":[],"claim":"The worker, speed and install-hooks guard tests are not run."}
```
