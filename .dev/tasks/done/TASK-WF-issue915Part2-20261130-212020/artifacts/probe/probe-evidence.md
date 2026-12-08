# Issue 915 part 2: route probe evidence (2026-11-30)

Raw data beside this file: `smoke-results.json` / `smoke-results.md` (child session), `smoke-proxy-window.log` (proxy log 21:17:44 to 21:18:32 UTC, unfiltered, shared with other sessions).

## Fact 1: a per-call model id is refused at run time

Agent call with `model: "claude-gw-tier2"` (parent session, 21:11 UTC) returned `InputValidationError ... Invalid option: expected one of "sonnet"|"opus"|"haiku"|"fable"`. The earlier run only read the schema; this is a real refusal. Per-call ids stay alias-only.

## Fact 2: a session started after the agent files exist can use tier ids and named ids

- Two scratch agent files written into the existing `.claude/agents/` of a RUNNING session were not found (`Agent type 'issue915-probe-tier' not found`). CORRECTION (21:26): this first reading ("files made mid-session never load") was too strong. The same running session listed the new types at its next turn (`in-session-sol1m.md`), so the observed rule is "not callable in the turn that wrote the file, listed from the next turn". Whether this was also the cause of the earlier pilot's not-found results was not established.
- Six scratch files were written before a FRESH terminal Claude session was started with `orca agent launch --surface terminal`. All six were discovered and each returned its receipt on a call with no `model` argument: `base` (`sonnet`), `tier` (`claude-gw-tier2`), `sol` (`claude-gw-gpt-6.1-sol`), `terra` (`claude-gw-gpt-6.1-terra`), `wonder` (`claude-gw-muse-wonder-1.0`), `ember` (`claude-gw-muse-ember-1.0`).

## Fact 3: what the proxy log shows (attribution is by time order, not by request id)

| Type | Proxy lines in its window | Reading |
|---|---|---|
| tier | 21:17:57 `TIER tier2: T2Model01 -> gpt-6.1-sol`, served `gpt-6.1-sol` | tier request served by the first model of tier 2 |
| sol | 21:18:03 `REQUEST alias=claude-gw-gpt-6.1-sol -> real=gpt-6.1-sol`; 21:18:04 served `gpt-6.1-sol` | named id served as requested |
| terra | 21:18:10 `REQUEST ... -> real=gpt-6.1-terra`; 21:18:11 served `gpt-6.1-terra` | served as requested |
| wonder | 21:18:17 `REQUEST ... -> real=muse-wonder-1.0`; 21:18:18 served `muse-wonder-1.0` (`T2bModel04`) | served as requested |
| ember | 21:18:25 `REQUEST ... -> real=muse-ember-1.0`; 21:18:27 served `muse-ember-1.0`, no `TIER` line | a model in NO tier is forwarded as sent and the gateway served it, for this user |
| base | only `claude-sonnet-5-5` lines, same as the session's own traffic | cannot be told apart from background calls |

Limits: the log has no request id, the file is shared by every session on the machine (other sessions' lines, including `claude-opus-5-5`, sit in the same seconds), so each row is "consistent in time", not proof. Only the REQUEST line makes a named call recognisable; the baseline alias and tier calls have no unique mark. This is why the pilot below runs one call at a time and counts a call only when its named REQUEST line and a matching served line are both present.

## Consequence for the route

- Agent file with a literal id + a session that started after the file exists + `Agent(subagent_type=...)` with no `model` is the supported route. Nothing is built into the proxy or launcher.
- "Same way for humans, skills and agents" = all of them select the same agent type; the file must exist before the session starts.
- The Ember result answers the open question "does the gateway accept a model in no allowed tier": yes for this user on 2026-11-30 (single observation).
