# Own-port end-to-end proof for Muse Ember 1.1 (pull request 1260 follow-up)

Run: 2026-12-10, about 2:18 PM US Central. This adds to `e2e-proof.md`, which proved Muse Ember 1.0 on 2026-12-09.

Reason: the pull request owner asked to use `muse-ember-1.1` instead of `muse-ember-1.0` in Tier 4.

## What was run
- A private copy of the live Coder env file (`/etc/aidev02/aienv.d/defaults.sh`) with one line changed in the copy only:
  `T4Model04=muse-ember-1.1` (the live file still says `muse-ember-1.0`; no Coder file was changed).
- `models.py tier-resolve tier4`, `models.py model-resolve muse-ember-1.1`, with the packaged `ccsession-models.json`.
- ccsession's own gateway proxy on its own port (not 4078), one small request to `claude-gw-muse-ember-1.1`
  with the key supplied through a curl config on standard input, never in a command line, file or log.

## Results
tier-resolve tier4:
```
PROFILE_MODEL=claude-gw-tier4[1m]
PROFILE_CONTEXT=500000
PROFILE_LABEL=Tier 4: gpt-6-luna, muse-ember-1.1, claude-haiku-5-5, grok-4.7
```
model-resolve muse-ember-1.1:
```
PROFILE_MODEL=muse-ember-1.1
PROFILE_CONTEXT=1000000
PROFILE_LABEL=muse-ember-1.1 (T4Model04)
```
One call to `claude-gw-muse-ember-1.1` through the own-port proxy: HTTP 200, response `model` = `muse-ember-1.1`,
stop reason `max_tokens` (the 16-token limit was used up before any text; this is not an error).
Proxy log lines:
```
REQUEST alias=claude-gw-muse-ember-1.1 -> real=muse-ember-1.1
RESPONSE backend served model=muse-ember-1.1
TIER tier4: T4Model04 -> muse-ember-1.1; answered status=200 count=0
```
Key occurrences in the proxy log and the response file: 0. The shared proxy (pid 1646) was not contacted and kept running.
Temporary files were removed.

## Second check: the live Coder env, still on Ember 1.0, with this branch's packaged data (about 2:35 PM US Central)
- `T4Model04=muse-ember-1.0` (live file read unchanged).
- `tier-resolve tier4`: `Tier 4: gpt-6-luna, muse-ember-1.0, claude-haiku-5-5, grok-4.7`, window 500000.
- `model-resolve muse-ember-1.0`: window 1000000, source `T4Model04`.
- `model-resolve muse-ember-1.1` (a named launch, in no live tier): window 1000000, source `not in any tier; 1M list`.
- Picker listing on an own-port proxy in show-all mode: `claude-gw-muse-ember-1.0[1m]` with display name "Muse Ember 1.0".
Result: a workspace that has not yet moved to 1.1 keeps working with the new data, and 1.1 can already be launched by name.

## What this does not show
- The live workspace env still sets `T4Model04=muse-ember-1.0`. Until the Coder defaults change, ccsession in a real
  workspace still starts Ember 1.0 in Tier 4. That change is in the Coder repository and is not part of this pull request.

PROOF: PASS
