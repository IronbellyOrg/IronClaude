# Task 31: route-proof result (2026-12-23)

Status: passed. The release minimum is met (assembler's first model, summarizers, one `ra` and two `rb` models all pass).

The coordinator ran the calls (the worker made none), under the owner's OD-8 words in `owner-od8.md`. Session model: `gpt-6.1-terra`. Log times carry no zone and match UTC.

Proxy logs, in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1402/live-probe/`:

- `t31-proxy.log`: first run, seven agents, 09:29:48 to 09:31:50.
- `t31c-proxy.log`: Haiku with the real agent file, 09:42:08 to 09:42:23.

| Model | probe_id | Calls | Passes | Evidence (log lines of `RESPONSE backend served model=`) |
|---|---|---|---|---|
| claude-haiku-5-5 | t31c | 3 | 3 | `t31c-proxy.log` 4, 9, 14: served `claude-haiku-5-5` |
| muse-ember-1.1 | t31 | 3 | 3 | `t31-proxy.log` 32, 38, 44: served `muse-ember-1.1` |
| muse-wonder-1.0 | t31 | 3 | 3 | `t31-proxy.log` 50, 56, 59, 62, 65, 68, 74, 77: served `muse-wonder-1.0` |
| muse-spark-1.3 | t31 | 3 | 3 | `t31-proxy.log` 83, 89, 95: served `muse-spark-1.3` |
| gpt-6-luna | t31 | 3 | 3 | `t31-proxy.log` 101, 107, 113: served `gpt-6-luna` |
| gpt-6.1-sol | t31 | 3 | 3 | `t31-proxy.log` 119, 125, 131: served `gpt-6.1-sol` |
| grok-4.7 | t31 | 3 | 3 | `t31-proxy.log` requests 136, 142, 146 (`real=grok-4.7`), responses 137, 143, 149 served `grok-4.7-build` |

`gpt-6.1-terra` is eval-only and was not probed; it stays `passed: false`.

## Notes on the readings

- **grok-4.7.** The log says `served model=grok-4.7-build`, not `grok-4.7`. It is counted by the request line and its answered response, as the coordinator directed. This is a departure from the task's rule (`served model=<that id>`). The eval code compares the two names and treats them as different models (`handoff/eval/probes.py`, `evidence.same_model`): settle this before Task 32.
- **muse-wonder-1.0.** Eight log lines for three calls: two calls used tools against the prompt, so each took more than one request. The coordinator reports 3 of 3 calls.
- **claude-haiku-5-5.** A Claude model has no request line with an alias in these logs; the served and tier lines are the evidence. The first run got 0 of 3: the agent file said `model: claude-gw-claude-haiku-5-5`, an alias that does not exist (`unknown provider` in that run's `session.json`; its log shows unknown-alias warnings). The file and the launch id in the run records were fixed to `claude-haiku-5-5`, then the real agent file got 3 of 3.
- **Departure from Task 29.** Plan lines 493 and 496 say every agent file's `model:` is the gateway prefix plus the model id. For Haiku it is now the bare id, as the coordinator directed after the probe, because the prefixed name cannot be served.
- **Open rule test.** `model: claude-haiku-5-5` fails `tests/skills/test_model_alias_policy.py::test_frontmatter_model_is_an_alias_when_present`, so the second acceptance criterion of Task 29 (plan line 497) no longer holds. Later on 2026-12-23 the owner approved one exception line (q-9eeef0), for the study only; the merge waits for the slot name (`plan-changes.md`, "Merge conditions").
- The roles file `version` stays `1.0.0`: the task says to change nothing but `route_proof`.

## Haiku by family name (probe `t31h`, 2026-12-25)

The shipped Haiku agent now asks for `claude-gw-current-claude-haiku`. The coordinator ran 3 calls in a session started from the checkout: 3 of 3 lines in `/home/coder/.cache/ccsession/proxy.log` (00:19:14, 00:19:17, 00:19:20 UTC) read `asked=claude-gw-current-claude-haiku served=claude-haiku-5-5`. The roles entry of `claude-haiku-5-5` cites this probe; the `t31c` row above proved the exact name the study measured.

## Coordinator ruling on the Grok name (q-7c2c03, 2026-12-23)

Count it as Grok. The eval accepts exactly the pair requested `grok-4.7`, served `grok-4.7-build`, in the handoff eval only; `evidence.same_model` is unchanged; records keep the served name; the eval report names the pair; put in before the study is locked. Coordinator's checked facts: the model server lists one Grok 4.7 entry (`claude-gw-grok-4.7`), and this machine's session records read `grok-4.7-build` 5317 times against 185 times `grok-4.7`. Precedent: `.dev/eval-workspaces/tasklist-review-panel/20261111-a1/probe/probe.json` line 104 (`treated as match`, panel study of 2026-11-11). This settles the "settle this before Task 32" note above.
