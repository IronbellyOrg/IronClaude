68452cbaa9f8fd5c73a867995def0b3aa666af9e
Review one task for spec compliance.

Task brief: 
## Task 12: Run the own-port end-to-end proof and write the evidence

Covers: REQ-08, REQ-09, COR-1, COR-2, COR-3, COR-4, COR-5

Depends on: Task 2

Produce ./artifacts/e2e-proof.md and ./artifacts/proxy-log-redacted.txt by running the proof below. Set T=$(mktemp -d). Record the sorted output of pgrep -f '[l]ocal-gateway-alias-proxy.py' before. Stop and write BLOCKED if CCSESSION_GATEWAY_URL is unset or points at 127.0.0.1:4078 (ANTHROPIC_BASE_URL and CCSESSION_SHIM_URL are the shared shim on 4078 and are never the upstream). Re-read /etc/aidev02/aienv.d/defaults.sh with grep -nE 'T4Model04|T4_WINDOW' and record that T4Model04=muse-ember-1.0, T4Model04_WINDOW=1000000 and T4_WINDOW=500000 are present. With XDG_CACHE_HOME=$T and AIDEV_AI_DEFAULTS_PATH=/etc/aidev02/aienv.d/defaults.sh (no CCSESSION_MODELS_REFRESH), run uv run python src/superclaude/skills/ccsession-tag/models.py tier-resolve tier4, model-resolve muse-ember-1.0 and status. Ask the OS for a free port (bind port 0; stop if it is 4078) and start the proxy in the background with the worktree interpreter itself, .venv/bin/python src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py (not uv run, so the recorded pid is the proxy process and not a wrapper), with GW_PROXY_PORT, GW_PROXY_UPSTREAM="$CCSESSION_GATEWAY_URL", CCSESSION_DIR set to the worktree folder src/superclaude/skills/ccsession-tag, XDG_CACHE_HOME=$T, AIDEV_AI_DEFAULTS_PATH as above and GW_PROXY_LOGFILE=$T/proxy.log; record its PID. GET http://127.0.0.1:PORT/__ccsession_shim (own port only). Make ONE completion call to claude-gw-muse-ember-1.0 on the own port at /v1/messages with max_tokens 64 and the prompt "Reply OK.", sending the key as an x-api-key header read from LITELLM_API_KEY through stdin (curl -H @-), so it never appears in arguments or output; if the gateway answers 401, retry once with ANTHROPIC_AUTH_TOKEN the same way. Read the proxy log only after curl returns. A call that returns HTTP 200 with the right model but whose log has no "TIER tier4:" line is not a pass: read the log once more after two seconds, and if the line is still missing record that in the proof file and treat the proof as failed. Retry a failed call once; on a second failure list the gateway model ids (count of muse-ember-1.0 only), set the worktree comment with orca worktree set --worktree active --comment "BLOCKED: <reason>", clean up and stop (no commit, no PR). Always kill only the recorded PID, remove $T, and record pgrep before and after (only the own pid may appear and disappear).

Acceptance criteria (ids T12.AC1 to T12.AC3):
- T12.AC1: ./artifacts/e2e-proof.md records: the defaults re-read lines; tier-resolve printing PROFILE_CONTEXT=500000 and PROFILE_LABEL=Tier 4: gpt-6-luna, muse-ember-1.0, claude-haiku-5-5, grok-4.7; model-resolve printing PROFILE_CONTEXT=1000000 and PROFILE_LABEL=muse-ember-1.0 (T4Model04); status printing Model data version: <version from Task 2> (bundled); the health JSON showing model_data equal to that version and tiers.tier4 in the four-model order; HTTP status 200 and the response model field muse-ember-1.0 for the one completion call; and a final line PROOF: PASS or PROOF: FAIL.
- T12.AC2: ./artifacts/proxy-log-redacted.txt holds the REQUEST alias=claude-gw-muse-ember-1.0 -> real=muse-ember-1.0 line, a "RESPONSE backend served model=muse-ember-1.0" line and a "TIER tier4:" line with "muse-ember-1.0; answered status=200". grep -cF of the key value against the log and against every file under ./artifacts/ counts 0 (checked with the key read through stdin, not printed).
- T12.AC3: pgrep before and after show the same pids apart from the own proxy; no request was sent to port 4078.
Global constraints: 
## Constraints

- The requirements are REQ-01 to REQ-14 and the corrections COR-1 to COR-5 in ./source.md. Each task has a Covers line naming the ids it delivers. Where a requirement and a correction differ, the correction wins: no CCSESSION_MODELS_REFRESH on the models.py commands; compare pgrep output for local-gateway-alias-proxy.py before and after; key from LITELLM_API_KEY through stdin with one retry using ANTHROPIC_AUTH_TOKEN on HTTP 401; max_tokens 64 in the completion call; read the proxy log only after curl returns.
- "./artifacts/" in this plan always means the artifacts folder of this package (the package folder under .dev/tasks/ that holds this plan). It is staged with git add .dev/tasks like the rest of the package.
- The folder .dev/brainstorms/20261208-ember-tier4-model-tiers-v5/ (the long requirements and design files) is local and untracked; it is never committed and the pull request text never depends on it. ./source.md carries every requirement the tasks need.
- Line numbers below are as of commit 8ba750f63 and may drift. Re-read a file before editing it.
- No code change: models.py, local-gateway-alias-proxy.py and ccsession are not edited. No other tier, window or model changes. GPT-6.2 Sol and GPT-6.2 Astra stay unplaced. Do not write suggested tier changes or recommendations to remove or replace a model.
- Nothing under ~/.claude is written, the Coder repo is not changed, and port 4078 (the shared proxy) is never contacted. Nothing under .claude/ is edited by hand (it is gitignored output of make sync-dev); never stage .claude/. Stage named paths plus git add .dev/tasks.
- A key or token is never printed, passed as a command argument, or saved in a file or log. Keys go in through stdin.
- Write plain English. No em dashes and no en dashes in any file this plan writes. A quote copied from a web page into the evidence file keeps its words but any dash character in it is replaced by a plain hyphen and the row notes "normalized".
- Date rule: the work started on 2026-12-08 UTC and ran past midnight. The ccsession data version is the UTC date on which Task 2 runs (date -u +%F) plus .1, and later tasks call it "the Task 2 version". Wherever this plan writes a date for "when Ember joined Tier 4", use the date part of that same version. If the run crosses UTC midnight again between Task 2 and commit 1, the Task 2 version stands; it only has to be higher than the versions already published.
- The baseline full-suite run on the clean HEAD (8ba750f63) had 19 failed and 11 errors (30 ids, listed in ./artifacts/baseline-summary.txt after Task 1). "No test that passed before may fail" is measured against the tests that passed in that run. The baseline ran without the gitignored .claude/ copies; later full runs have them (made by make sync-dev in Task 13), and the compare report lists any id that changes result because of that.
- The installed copy of MODEL-TIERS.md under ~/.claude changed during the work (23:22:36Z on 2026-12-08) and is a cross-check only; ./artifacts/earlier-read-values.csv holds the numbers read from it before it changed. Every number written to the repo comes from a fresh Artificial Analysis page read.
- Host-state preconditions, checked where used and never assumed: /etc/aidev02/aienv.d/defaults.sh holds T4Model04, T4Model04_WINDOW and T4_WINDOW; CCSESSION_GATEWAY_URL is set and is not the shared shim on 4078; LITELLM_API_KEY is set; the gateway serves muse-ember-1.0; the Artificial Analysis pages show Intelligence Index v5.0.2. Each failure has a stop path in the task that needs it (BLOCKED comment, no PR).
- Accepted risk: no test guards MODEL-TIERS.md (only tests/unit/test_cli_install.py:168 mentions its name), so the table checker of Task 22 is the only gate for Part A numbers.
- Commit order is fixed: commit 1 is Part B (Tasks 2 to 13), commit 2 is Part A (Tasks 14 to 27). The pull request is opened only with /sc:pr-submit --monitor 3 against base integration on IronbellyOrg/IronClaude, never merged, and only if the proof in Task 12 passed.
Start sha: 68452cbaa9f8fd5c73a867995def0b3aa666af9e
Diff against the start snapshot: 
Reviewed tree: 5174d19b81510a9fe732d561fdf95a78f4b99b9b   (start tree: 68452cbaa9f8fd5c73a867995def0b3aa666af9e)
== files changed since the start snapshot (git diff --name-status, untracked files included) ==
A	.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/e2e-proof.md
A	.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/proxy-log-redacted.txt

--- A .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/e2e-proof.md (2516 bytes)
+++ b/.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/e2e-proof.md
@@ -0,0 +1,59 @@
+# Own-port end-to-end proof (Task 12)
+Run (UTC): 2026-12-09T03:59:30Z
+Task 2 data version: 2026-12-09.1
+pgrep local-gateway-alias-proxy.py before: [1624 ]
+CCSESSION_GATEWAY_URL: set, not port 4078 (value not recorded)
+
+## Coder defaults re-read (grep -nE 'T4Model04|T4_WINDOW' /etc/aidev02/aienv.d/defaults.sh)
+```
+72:export T4_WINDOW=500000
+81:export T4Model04=muse-ember-1.0
+82:export T4Model04_WINDOW=1000000
+```
+
+## models.py (no CCSESSION_MODELS_REFRESH, cache dir /tmp/ember-proof.RjpQxzrS is private to this run)
+tier-resolve tier4:
+```
+PROFILE_MODEL=claude-gw-tier4[1m]
+PROFILE_CONTEXT=500000
+PROFILE_COMPACT_WINDOW=500000
+PROFILE_REQUIRES_SHIM=1
+PROFILE_LABEL=Tier 4: gpt-6-luna, muse-ember-1.0, claude-haiku-5-5, grok-4.7
+```
+model-resolve muse-ember-1.0:
+```
+PROFILE_MODEL=muse-ember-1.0
+PROFILE_CONTEXT=1000000
+PROFILE_COMPACT_WINDOW=1000000
+PROFILE_REQUIRES_SHIM=1
+PROFILE_LABEL=muse-ember-1.0 (T4Model04)
+```
+status (first line):
+```
+Model data version: 2026-12-09.1 (bundled)
+```
+
+## Own proxy on port 45627
+proxy pid: 3023393 (own pid; killed at the end)
+health JSON (own port only):
+```
+{"service":"ccsession-gateway-alias-proxy","upstream":"<redacted gateway url>","port":45627,"model_data":"2026-12-09.1","show_all":false,"settings":"f1a0df87e369dfa0","code":"8f2cf70f6aba26f8","pid":3023393,"active":0,"tier_mode":true,"tiers":{"tier0":["claude-fable-5-1","gpt-6-astra"],"tier1a":["claude-opus-5-5","claude-sonnet-5-5"],"tier1b":["claude-sonnet-5-5","gpt-6.1-sol","muse-wonder-full-1.0"],"tier2":["gpt-6.1-sol","glm-5.3","grok-4.7","Qwen3.8-max","muse-wonder-1.0","muse-spark-1.3"],"tier2b":["gpt-6.1-terra","glm-5.3","Qwen3.8-max","muse-wonder-1.0"],"tier3":["glm-5.3","Qwen3.8-max"],"tier4":["gpt-6-luna","muse-ember-1.0","claude-haiku-5-5","grok-4.7"]}}
+```
+health tiers.tier4: ["gpt-6-luna","muse-ember-1.0","claude-haiku-5-5","grok-4.7"]
+
+## One completion call to claude-gw-muse-ember-1.0 (key sent through stdin, never printed)
+HTTP status: 200
+response model field: muse-ember-1.0
+proxy log lines kept in ./artifacts/proxy-log-redacted.txt:
+```
+2026-12-09T03:59:31 REQUEST alias=claude-gw-muse-ember-1.0 -> real=muse-ember-1.0
+2026-12-09T03:59:33 RESPONSE backend served model=muse-ember-1.0
+2026-12-09T03:59:33 TIER tier4: T4Model04 -> muse-ember-1.0; answered status=200 count=0
+```
+
+key value occurrences in the proxy log, this file and the artifacts folder: 0
+request count to port 4078 by this proof: 0 (own port only)
+
+pgrep local-gateway-alias-proxy.py after: [1624 ]
+
+PROOF: PASS
--- A .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/proxy-log-redacted.txt (236 bytes)
+++ b/.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/proxy-log-redacted.txt
@@ -0,0 +1,3 @@
+2026-12-09T03:59:31 REQUEST alias=claude-gw-muse-ember-1.0 -> real=muse-ember-1.0
+2026-12-09T03:59:33 RESPONSE backend served model=muse-ember-1.0
+2026-12-09T03:59:33 TIER tier4: T4Model04 -> muse-ember-1.0; answered status=200 count=0
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
