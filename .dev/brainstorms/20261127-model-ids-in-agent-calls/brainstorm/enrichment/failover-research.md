# Failover research: how the ccsession proxy decides which model serves a request

Date of research: 2026-11-27. Read-only. Sources: IronbellyOrg/IronClaude and IronbellyOrg/Coder issues and PRs read with gh, and the proxy code in this worktree.
Proxy file: /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py (called "the proxy" below; line numbers are from a re-read on 2026-11-27 and are about 12 lines later than the numbers in the brief for the request walk).

## (a) Out-of-usage error versus other server errors

Source: proxy file, `SWITCH_RULES` lines 396-414, `_forward_tier` lines 827-1016, `model_failed` lines 482-502, constants lines 123-126.

Three kinds of failure, decided in `_forward_tier` per model, in list order:

1. Out of usage (a reply that matches `SWITCH_RULES`, for example 429 "are cooling down", 429 usage credits, 503 auth_unavailable, 402, 529 or "overloaded", unknown provider, outdated Grok login). The request moves to the next model at once, and the failing model is parked with `cool_down()` for the gateway's `Retry-After`, else `COOLDOWN_SECONDS` = 3600 seconds (lines 909-935, 123, 475-479). A gateway `Retry-After` is capped at 7 days (`MAX_COOLDOWN`, line 146).
2. Other server errors (status 408, 429, 500, 502, 503, 504 that do not match the rules, plus an error reply cut off part way). They are counted per model, shared across every request and session of that proxy process (`_failures`, line 100). Lines 938-949: while the count is below `FAILS_BEFORE_SWITCH` (default 3) the error goes back to Claude Code unchanged, so Claude Code's own retry tries the same model again. The third consecutive failure parks the model and the same request moves to the next model.
3. The request's own fault (other 4xx, or "too large"): returned unchanged, never counted, never parked (line 973).

Park length for repeated server errors: 5 minutes first (`PARK_SECONDS` 300), doubling each time (10, 20, 40) up to 60 minutes (`PARK_MAX_SECONDS` 3600); a success clears the count and the growing length (lines 497-508). A streamed request with no first byte in 5 minutes (`FIRST_BYTE_TIMEOUT` 300) switches at once and parks with the same growing length (lines 858-876).
A gateway that cannot be reached is returned as 502 with no switch (lines 853-857).

Two more per-request skips with no park (added after the original #392 spec):
- A model that rejects an image with `allowed values: ['text']` is skipped for that request, not parked (lines 419-422, 961-966). FINISHED, see #737.
- A model that rejects the default effort with "always engages in thinking" is skipped for that request, not parked (lines 423-426, 967-972). FINISHED, see #517.
The skip of too-small windows is at lines 845-846 and the skip of parked models at 847-848.

Status of this rule: FINISHED. Evidence: issue 392 CLOSED 2026-11-10, fixed by PR 481 "fix(ccsession): retry server errors then switch, including named models (#392)" merged 2026-11-10; the rule text is in the issue 392 body ("The 3rd failure in a row parks the model and sends the same request on to the next model. The first park lasts 5 minutes") and in README.md lines 633-648 of the ccsession-tag folder.
Note from issue 488 (comment of 2026-11-12): a first 429 goes back to Claude Code, it is not an immediate retry on the next model; owner accepted this as is, no Terra-specific rule.

## (b) How a named id is resolved, and why it is not a pin

Source: proxy file lines 440-457 (`named_fallback`) and 706-711 (caller); README.md lines 654-660 in the ccsession-tag folder.

- A request whose `model` is not a tier alias goes to `named_fallback(model)` after the `[1m]` suffix is stripped (line 707).
- `named_fallback` looks through every tier the person's role may use (`curation()["tiers"]`, line 443). For each tier that lists the model it records (position, tier number, tier letter). It takes the best result: lowest list position first, ties to the higher tier (the sort key is `(position, int(tier number), letter)`, lines 448 and 452; the issue 392 table says "Tier 0 above 1a above 1b above 2 above 3 above 4").
- It then builds a list with the requested model first, then that tier's other models in their listed order, with the tier window set to the requested model's own window (lines 453-457).
- That list goes through the same `_forward_tier` walk as a tier request (line 710). So the requested model is tried first (skipped while parked), and the failover rules in (a) apply, and the failure counts and parks are shared with tier requests (README line 656-657).
- It is NOT a pin. A named id means "this model first, then the rest of its best tier". Examples from issue 392: GLM-5.3 falls back inside Tier 2 to GPT-6.1 Sol, Grok 4.7, Qwen3.8 Max, Muse Wonder, Muse Spark; Claude Opus 5.5 falls back inside Tier 1a to Claude Sonnet 5.5.
- A model that is in no tier the role may use goes through `_proxy` unchanged with no failover (line 711, README line 658). Outside tier mode there is no fallback either.
- A backup whose window is smaller than the requested model's window is skipped (lines 845-846).
- Not verified: whether the fallback table in the issue 392 body still matches today's `ccsession-models.json` (tiers changed with #488 and #523). The code decides at run time from the json, so the table is an example only. UNVERIFIED for today's lists.

Status: FINISHED. Evidence: issue 392 section C ("A request that names one model"), PR 481 merged 2026-11-10. Issue 915 (OPEN, filed 2026-11-27) repeats the same statement: "A named ID is not a pin."

## (c) Does any setting turn failover off?

Searched: the whole proxy file for env reads (`CCSESSION_*`, `GW_PROXY_*`, "DISABLE", "FAILOVER", "NO_FAILOVER", "PIN"); all of `src/superclaude` for case-insensitive failover on/off or pin switches (no match); the ccsession-tag folder for every `CCSESSION_`/`GW_PROXY_` variable, `README.md`, `ccsession.env.example`, `models.py`.

Env variables found: CCSESSION_DIR, CCSESSION_MANAGED_SETTINGS_DIR, CCSESSION_MODELS_URL, CCSESSION_MODELS_VERBOSE, CCSESSION_SHOW_ALL_MODELS, CCSESSION_TIERS, CCSESSION_COOLDOWN_SECONDS, CCSESSION_FAILS_BEFORE_SWITCH, CCSESSION_PARK_SECONDS, CCSESSION_PARK_MAX_SECONDS, CCSESSION_FIRST_BYTE_TIMEOUT, GW_PROXY_PORT, GW_PROXY_UPSTREAM, GW_PROXY_LOGFILE.

Answer: no setting turns failover off for a named id or a tier id while the session is in tier mode. The only switch that removes failover is `CCSESSION_TIERS=0`, which turns tier mode off for the whole launch (models.py line 481; README lines 665 and 749). That is a mode change (profiles instead of tiers), not a per-call option, and the README says a named model outside tier mode "keeps plain forwarding with no fallback" (README line 658).
Tuning only: `CCSESSION_FAILS_BEFORE_SWITCH` (default 3, minimum 1, line 124) makes the switch happen sooner; it cannot disable switching. These are read when the proxy starts (README lines 667-670).
Also relevant: a model that is in no tier the role may use gets no failover (line 711), which is a consequence of role access, not a switch.
The Coder repo was only searched for "failover" by title (3 hits, none about an off switch). The Coder env defaults file itself was not read here; UNVERIFIED that no off switch lives there.

## (d) The log line that records the served model, and whether anything joins it to a run id

Source: proxy file `audit()` lines 151-179, `_stream` lines 1018-1048, `_forward_tier` lines 877-886, request line 697. Re-read 2026-11-27.

- Line 1048 writes `RESPONSE backend served model=<id>`. The id is the first `"model":"..."` string found in the first 8192 bytes of the reply the gateway streamed back (regex at line 1035, limit at line 1033). So it is the model name the backend reports about itself, not the proxy's own choice. If no `"model"` field appears in those bytes, nothing is logged (`if served:`, line 1047). It is written after the reply has been forwarded (comment line 1046).
- A second line, at lines 884-886, is `TIER <tier>: <slot> -> <model>; answered status=<n> count=0`. This one is the proxy's own record of which model it forwarded to and got a non-error reply from. For a named id the `<tier>` in this line is the tier that `named_fallback` chose, not the id that was asked for.
- Failure and switch lines (lines 933-935, 940-946, 950-952, 962-964, 968-970) record kind, count, park end time and the gateway's error message with credentials redacted.
- Requested model: only a tier-alias request writes `REQUEST alias=<claude-gw-...> -> real=<id>` (line 697). That line records the alias to real id map, and for a tier alias it is the tier's alias, not the model the walk ended on. A named id request has no line that says "requested X" under its own name. UNVERIFIED by a live run; this is from reading the code.
- Where it goes: stderr (`[proxy] ` prefix, line 163) and the file `${XDG_CACHE_HOME:-~/.cache}/ccsession/proxy.log` (default, lines 90-94), overridable with `GW_PROXY_LOGFILE`. The file rotates at 5 MB with one old copy `proxy.log.1` (line 172). The ccsession-tag README (lines 671) confirms the default path. Each line starts with an ISO timestamp to the second (line 161). The log has no key, token, header or body (docstring line 152, redaction lines 154-159).
- Join to a run id: NOT FOUND. `audit()` takes only a message string; no session id, agent id, ccsession id or run id is passed in or added (grep of the proxy file for session, run id found only comments). One shim process serves every session on its port, so a log line cannot be told apart by session except by timestamp and by the model names. UNVERIFIED that no other tool outside this folder does the join. A search of the repo found `proxy.log` mentioned only in tests, CHANGELOG, issue notes and eval-workspace scripts under `.dev/`; I did not open those scripts.
- Issue 489's backlog review (2026-11-24) proposes the join as future work: "recording requested alias, return code and answering model from proxy logs", not authorized or built. NOT STARTED.
- Issue 392 (CLOSED, PR 481) required the log ("Every failure, its kind, the model's count, each park with its end time, each switch and the model that answered are logged"). FINISHED for the log itself. It did not require a run id.

## (e) What issue 546 enforces

Issue 546, title "Enforce the requested model: a pre-event hook that rejects any launch whose model breaks the defined rules (v1), after an Opus misuse incident". State: CLOSED, not planned, closed 2026-11-24T14:15:27Z (gh `stateReason` NOT_PLANNED). Its follow-up 551 "Model-policy hook v1: design decisions, restrictions it would impose" was also closed not planned on 2026-11-17T07:27:05Z with the comment "the model-policy hook effort is dropped for now and will not be built at this time. ... Reopen to resume."

What it was meant to enforce (from the 546 body and comments): a pre-event hook that checks a launch (`claude --model <id>`, the Agent `model` parameter) against a standing rule, so that the most expensive tier (Opus) is used only for blind scoring and judging. The incident: about 4.2 million Opus output tokens spent on stages that were not scoring. It is a policy on which requested model may be launched. It is not a failover protocol and does not decide which model serves a request. The 2026-11-14 comment found a second case where a command's own review step picked Opus through a nested skill, which a launch-only check would not see.
Status: NOT STARTED and dropped (no hook on master per the 2026-11-17 status review: "origin/master has no model-policy hook"). Not a verified current fact after 2026-11-24 beyond the closure; I did not re-check master for a hook.
How it changes which model serves a named id: it does not today. If it had shipped it would only have refused certain requested ids before the proxy sees them.
Related, still open: issue 915 and 916 (named ids in agent calls and agents) and the existing test `tests/skills/test_model_alias_policy.py` (per issue 915 text, not re-read here) are the live restrictions on which ids an agent may name.

## (f) What Coder issues 445, 477 and 494 changed

Coder repo is read-only here. All three are CLOSED.

- Coder 445, "[Bug]: ccsession defaults to opus", CLOSED 2026-11-04T20:05:04Z. Body: "Tier 1 is default for some users. Solution: determine where tier 1 is set as default and change to tier 1b". Not a failover change. It changed which tier is the default start tier for some users (to Tier 1b). The comment thread was empty (no comments returned); the fix itself is UNVERIFIED from this issue alone. IronClaude issue 407 (CLOSED) is the matching IronClaude-side bug, title "Users who should default to Tier 1b are defaulting to GPT 6.1 Sol"; not read in detail.
- Coder 477, "[FEATURE] Workspace listener, monitor registration and secure prompt routing for every Coder workspace", CLOSED 2026-11-21T12:37:44Z. Body is about a listener that lets a watcher route an approved issue command to a workspace's orchestrator. It has nothing to do with tier access, tier contents or failover. Its only comment says "Ensure this aligns with Orchestrator and TUI Panel". It is not relevant to model serving; I could not see why it was in the list (possibly a wrong number).
- Coder 494, "[FEATURE] ccsession tiers: add Tier 2b, rewrite Tier 3, add Claude Haiku 5.5 to Tier 4 in the central AI env defaults (IronClaude#488)", CLOSED 2026-11-12T19:47:27Z. This one changed tier contents and access, all in `templates/VSCode-AIDev02/image/aienv.d/defaults.sh` (owner decisions in its comments):
  - Tier 2b is new, label "Tier 2b", picker id `claude-gw-tier2b[1m]`, models in failover order: gpt-6.1-terra, glm-5.3, Qwen3.8-max, muse-wonder-1.0 (Grok removed by a later owner decision; the exact final slot table is in the issue and was not re-read in full, so this list is partly UNVERIFIED).
  - Tier 3 is the rewritten tier with GLM 5.3 first and Qwen 3.8 as backup (issue 737's check confirms `T3Model01=glm-5.3`, then `T3Model02=Qwen3.8-max`). Grok 4.7 moved to Tier 4 (owner decision 2026-11-11, per issue 488 comment). Windows set to 900000 for Tiers 2b, 3, 4 (Tier 4 window later stated as 500000 for Grok, per the same comment trail; the final table is in the issue).
  - Tier 4 gets Claude Haiku 5.5.
  - Access: members get Tier 2b. Member rule became `*=tier2:tier2,tier2b,tier3,tier4` (closing comment: "Members now get Tiers 2, 2b, 3 and 4").
  - Rollout: Coder PR 495 (release 20261110-1, slots and windows) and PR 502 (release 20261112-1, member rule), distributed to 8 running workspaces on 2026-11-12. Old Tier 3 slots T3Model04 to T3Model06 kept on purpose.
  - Caveat from the issue: a workspace on an older model list that names a tier its list does not define stops the launch ("<tier> is not a defined tier").
- Also found by search: Coder 503 (muse-ember-1.0 in Tier 4, CLOSED 2026-11-12) and Coder 510 (Tier 5a/5b/5c for the review panel, CLOSED 2026-11-18). IronClaude 523 (add muse-ember-1.0 to Tier 4 in ccsession data) is CLOSED 2026-11-24 per gh, but only its 2026-11-17 and 2026-11-24 review comments were read, not the closing PR. Whether the data change shipped is UNVERIFIED.
- Coder 432 mentions failover in a search (OPEN, "Micro-first: 47 open owner questions"); not read, not relevant by title.

Effect on named ids: tier contents decide the fallback list of a named id, because `named_fallback` uses the best tier by list position. Tier access (the member rule) decides which tiers count for a given person (proxy lines 443 and 706-711).

## Other items read

- IronClaude 384, CLOSED 2026-11-05: alias mapping inside a ccsession workspace opus = tier1a, sonnet = tier1b, haiku = tier2; outside plain opus, sonnet, haiku. This is how `model: sonnet` in an agent file reaches the proxy as a tier or a named id. The detailed fixes after the close (accuracy check "out_of_date") were not followed up.
- IronClaude 488, CLOSED 2026-11-17: the tier layout and the owner rule that a 429 does not jump at once (see (a)).
- IronClaude 489, OPEN: eval-framework panel tiers; asks for a live probe recording requested alias, return code and answering model from proxy logs. NOT STARTED per its 2026-11-17 review ("The live probe of each alias ... has not been run").
- IronClaude 516, which gh reports as a MERGED pull request (PR 516, merged 2026-11-12): gives `issue-worker-t3` `effort: low` so tier 3 stops answering HTTP 400. A workaround, superseded in effect by PR 865 below.
- IronClaude 523 (above), 551 (above).
- IronClaude 737, CLOSED 2026-11-23 by PR 738 (merged 2026-11-23): a text-only model that rejects an image no longer blocks the walk, and is not parked.
- IronClaude 517, CLOSED 2026-11-26: fixed by PR 865 (merged 2026-11-26, "move to the next model when one rejects the thinking effort"); closing comment says the model is skipped for that one request with no cooldown and "checked live on 2026-11-26". The gateway-side fix is not planned.
- IronClaude 901 (OPEN): "Coordinator pokes agents stuck or halted on API errors with a retry message"; a coordinator behavior, not proxy failover; not read.
- IronClaude 710 (CLOSED): CPA Manager quota data for routing to chosen keys; not read; not part of the proxy walk by title.
- IronClaude 915 and 916 (OPEN, 2026-11-27): the brainstorm's own issues; 915 says whether a ccsession id can ride on an Agent-call `model` parameter is UNVERIFIED.

## (g) Summary table

| Item | Status | Evidence | How it changes which model serves a named id |
|---|---|---|---|
| Server-error failover: retry, third failure parks, growing 5 to 60 minute park | FINISHED | Issue 392 CLOSED 2026-11-10; PR 481 merged 2026-11-10; proxy lines 482-502, 938-949 | A named id is tried first; after 3 consecutive failures it is parked and the request moves to the next model of its best tier |
| Out-of-usage switch list (immediate switch, 1 hour or Retry-After park) | FINISHED | Proxy lines 396-414 and 909-937; issue 392 table A | Named id switches at once on a matching error |
| Named id resolves through `named_fallback` (best tier position, ties to higher tier), not a pin | FINISHED | Issue 392 section C; proxy lines 440-457 and 706-711; README lines 654-660 | The requested model goes first, then the rest of its best tier, within the tiers the role may use |
| Image rejection skips the model without parking | FINISHED | Issue 737 CLOSED 2026-11-23; PR 738 merged 2026-11-23; proxy lines 961-966 | A text-only named model is skipped for that request and the next model answers |
| Thinking effort rejection skips the model without parking | FINISHED | Issue 517 CLOSED 2026-11-26; PR 865 merged 2026-11-26; proxy lines 967-972 | A named GLM at default effort can be answered by another model in its tier |
| Setting that turns failover off | NOT FOUND (only `CCSESSION_TIERS=0` turns tier mode off) | README lines 665 and 749; models.py line 481; no failover switch found in the proxy | A named id cannot be pinned through any setting found |
| Served model logged (`RESPONSE backend served model=`) and `TIER ... answered` | FINISHED | Proxy lines 1048 and 884-886; issue 392 section D | After the fact only, in a shared log file; the walk is not changed |
| Requested versus served record joined to a run id | NOT STARTED, UNVERIFIED | No run id in `audit()`; issue 489 review 2026-11-24 lists the recording as future work | None; today the join can only be by timestamp |
| Model-policy hook (546, 551) | NOT STARTED, dropped | 546 CLOSED not planned 2026-11-24; 551 CLOSED not planned 2026-11-17 | None; it would have restricted launch ids, not changed failover |
| Tier layout 2b, 3, 4 and member access (IronClaude 488; Coder 494) | FINISHED | 488 CLOSED 2026-11-17; Coder 494 CLOSED 2026-11-12; Coder PR 495 and 502 | Changes the fallback list a named id falls into |
| Coder 445 default tier fix | FINISHED, UNVERIFIED detail | Coder 445 CLOSED 2026-11-04; body says default should be Tier 1b | Changes which tier a user starts on, not failover |
| Coder 477 | FINISHED, not relevant | Coder 477 CLOSED 2026-11-21; listener and routing for watcher | None |
| Muse Ember in Tier 4 (IronClaude 523) | UNVERIFIED | 523 CLOSED 2026-11-24 per gh; closing PR not read | If shipped it adds a model to Tier 4 fallback lists |
| Agent calls accept ccsession ids (915) and agents refactor (916) | NOT STARTED | Issues 915 and 916 OPEN, filed 2026-11-27 | Would allow naming an id in an agent call; failover for it is the named-id rule above |

One-line answer: a named id such as `claude-gw-glm-5.3` is "this model first, then the rest of its best tier", with a 3-failure park rule, an immediate switch on out-of-usage errors, and no per-call way to turn that off. A tier id walks its own list the same way. The proxy logs the answering model but does not join it to any run id.
