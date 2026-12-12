# Own-port end-to-end proof (Task 12)
Run (UTC): 2026-12-09T03:59:30Z
Task 2 data version: 2026-12-09.1
pgrep local-gateway-alias-proxy.py before: [1624 ]
CCSESSION_GATEWAY_URL: set, not port 4078 (value not recorded)

## Coder defaults re-read (grep -nE 'T4Model04|T4_WINDOW' /etc/aidev02/aienv.d/defaults.sh)
```
72:export T4_WINDOW=500000
81:export T4Model04=muse-ember-1.0
82:export T4Model04_WINDOW=1000000
```

## models.py (no CCSESSION_MODELS_REFRESH, cache dir /tmp/ember-proof.RjpQxzrS is private to this run)
tier-resolve tier4:
```
PROFILE_MODEL=claude-gw-tier4[1m]
PROFILE_CONTEXT=500000
PROFILE_COMPACT_WINDOW=500000
PROFILE_REQUIRES_SHIM=1
PROFILE_LABEL=Tier 4: gpt-6-luna, muse-ember-1.0, claude-haiku-5-5, grok-4.7
```
model-resolve muse-ember-1.0:
```
PROFILE_MODEL=muse-ember-1.0
PROFILE_CONTEXT=1000000
PROFILE_COMPACT_WINDOW=1000000
PROFILE_REQUIRES_SHIM=1
PROFILE_LABEL=muse-ember-1.0 (T4Model04)
```
status (first line):
```
Model data version: 2026-12-09.1 (bundled)
```

## Own proxy on port 45627
proxy pid: 3023393 (own pid; killed at the end)
health JSON (own port only):
```
{"service":"ccsession-gateway-alias-proxy","upstream":"<redacted gateway url>","port":45627,"model_data":"2026-12-09.1","show_all":false,"settings":"f1a0df87e369dfa0","code":"8f2cf70f6aba26f8","pid":3023393,"active":0,"tier_mode":true,"tiers":{"tier0":["claude-fable-5-1","gpt-6-astra"],"tier1a":["claude-opus-5-5","claude-sonnet-5-5"],"tier1b":["claude-sonnet-5-5","gpt-6.1-sol","muse-wonder-full-1.0"],"tier2":["gpt-6.1-sol","glm-5.3","grok-4.7","Qwen3.8-max","muse-wonder-1.0","muse-spark-1.3"],"tier2b":["gpt-6.1-terra","glm-5.3","Qwen3.8-max","muse-wonder-1.0"],"tier3":["glm-5.3","Qwen3.8-max"],"tier4":["gpt-6-luna","muse-ember-1.0","claude-haiku-5-5","grok-4.7"]}}
```
health tiers.tier4: ["gpt-6-luna","muse-ember-1.0","claude-haiku-5-5","grok-4.7"]

## One completion call to claude-gw-muse-ember-1.0 (key sent through stdin, never printed)
HTTP status: 200
response model field: muse-ember-1.0
proxy log lines kept in ./artifacts/proxy-log-redacted.txt:
```
2026-12-09T03:59:31 REQUEST alias=claude-gw-muse-ember-1.0 -> real=muse-ember-1.0
2026-12-09T03:59:33 RESPONSE backend served model=muse-ember-1.0
2026-12-09T03:59:33 TIER tier4: T4Model04 -> muse-ember-1.0; answered status=200 count=0
```

key value occurrences in the proxy log, this file and the artifacts folder: 0
request count to port 4078 by this proof: 0 (own port only)

pgrep local-gateway-alias-proxy.py after: [1624 ]

PROOF: PASS
