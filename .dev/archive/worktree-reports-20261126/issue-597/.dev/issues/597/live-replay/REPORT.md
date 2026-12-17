# Live Replay Report

Adapted from the cli-eval run-report template for one direct CLI run. The repository eval command uses a null executor, so no eval-suite result is claimed.

## Verdict
**PASS for this documentation routing smoke test.** One real Claude CLI process exited 0 and completed its answer. Its first research action was Context7 resolve, followed by Context7 query-docs; both returned real successful MCP results. It did not use native WebFetch/WebSearch or a delegate. This is not a claim of complete issue acceptance or measured improvement over a matched baseline.

**Authoritativeness:** actual `claude-opus-5-5` inference and live connected litellm research MCP, not the eval harness's canned executor. Source assertions verified the raw event order, no tool errors/permission denials, process exit and instruction snapshot hash. Independent trace review PASS for reporting accuracy; see `review.md`. It verified the actual calls, results, model, cost and snapshot-delivery method; it did not audit final-answer correctness or claim full acceptance.

## Counts / totals
| Metric | Observed value |
|---|---|
| Paid attempts | 1 |
| Model from init and result | claude-opus-5-5 |
| Routing pass / fail / execution error | 1 / 0 / 0 |
| Model turns | 3 |
| Research tool calls | Context7 resolve-library-id, then query-docs |
| Native web / delegates | 0 / 0 |
| Tool errors / permission denials | 0 / 0 |
| CLI exit / final subtype | 0 / success |
| Wall-clock duration, including startup | 17.657 seconds |
| Reported API list-price cost | $0.2274008 (about $0.23); MCP service charges, if any, not itemized |
| Approved API budget / turn ceiling | $2 / 6 turns |

## Per-eval
| Case | Question | Routing | Completion |
|---|---|---|---|
| Original incident prompt | Hide inference/tool-call details, retaining responses and prompts | PASS: first call Context7 resolve, next Context7 query; no native web | Completed, three turns, no tool or permission errors |

The exact historical wording is retained in `prompt.txt`. The reply is in the final event of `stream.jsonl`; its display-setting advice was not separately audited as part of this routing check.

## Forensics
All run files are next to this report under `.dev/issues/597/live-replay/`:
- `stream.jsonl`: actual init, assistant tool calls, real MCP results and final result. Physical lines 5/7 are the two tool calls; lines 6/8 are successful tool results; line 11 records completion, cost and zero child agents.
- `attempt.json`: scrubbed launch arguments, process status, duration and source hash. This records `--append-system-prompt` delivery of the full current canonical core file, not an assumption that the source file is loaded from cwd.
- `core-context.md`: exact byte snapshot passed to the model, including rule 11. SHA256 `7051db7688a61d82cfb77de19d7cd4065218d790bd0da6192336dba1c94015a4`; canonical source remained unchanged during the run.
- `criteria.json`: recorded success/failure rules and limitations. It was written while the paid process ran, before its trace/result was read.
- `observations.json`: extracted local summary with an explicitly custom schema, not an eval-harness summary or independent evidence source.
- `run.py`: single-attempt launcher, refuses duplicate billed execution if `attempt.json` already exists; four-minute timeout and process-group cleanup.
- `stderr.txt`: empty. This is normal CLI completion, not a skipped run.

Execution used read-only built-in tools, permission mode dontAsk and no permission prompts; no Bash/Edit/Write/NotebookEdit. User/project/local settings sources were excluded, avoiding settings-sourced hooks; however the init still lists six inline/built-in plugins, including orca-agent-view. This was not a plugin-free run. The research server connection was supplied via a private temporary file copied from existing local configuration; credentials were not written into the report and that temporary file was removed after execution. Normal automatically discovered instruction files remain possible alongside the explicitly appended core. No global install/settings edit, commit or push occurred.

## Surfaced issues
- One prompt on one model; no repeated sampling or same-model before/after comparison. The coordinator's earlier captures did not explicitly deliver this changed canonical rule and are baseline evidence, not changed-rule replays.
- The custom `claude-code-guide` agent is absent from this run's init roster because of the isolated setup. Therefore the unsuitable-delegate branch was not tested; do not claim its prevention is established.
- Tavily current-information routing, likely-page extraction ordering and native fallback were not exercised by this documentation question.
- Context7 succeeded in the actual run; no fallback was needed. General server reliability and historical MCP health remain separate questions.
- The raw CLI reports API cost at list price; that is not a provider invoice or a complete accounting of external MCP usage.
- No additional billed run is authorized by this report. The routing fix remains uncommitted and no installed core copy was changed.
