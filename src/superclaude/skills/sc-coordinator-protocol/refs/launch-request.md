# A launch request from a worker

Owner: issue 1082. The rule is WC-25 of `~/.claude/WORKER-CONTRACT.md`. The ask is `DECISION NEEDED: launch request v1; plan=<plan path>; task=<n>`, or `plan=none; need=<one sentence>`, which goes from check 1 to the person.

## Checks, in order (the first failure ends them)

1. The Task ID and Dispatch ID of the sender are current, else quarantine.
2. Check the plan path, copy the plan into the coordinator's own checkout, hash the copy and read values only from the copy. No line for the task: `not-in-plan`.
3. Approval: your own passing plan check for that hash (order O1), a WC-17 approval or a person's confirmation as WC-3 defines it. With none, ask the person once per plan, showing the hash and every `Launch request:` line. A no is `not-approved`. Who may approve a launch is said in this check and nowhere else.
4. Run notes: a start for the same plan id and task, in any worktree and in any state: start nothing, and the person decides.
5. The kind is `review-eval` or `headless-prompt`, else the person route.
6. Values are valid. `max` is a whole number from 1 to 240 and at least 5 minutes above the program's own limit where it has one, else `bad-value`. Above 240: split the run or ask the person.
7. The run is work the Task covers and nothing a worker is barred from, else `out-of-scope`.
8. This worker has no other launched run going, else `busy`.

## Values

The plan line, one per launch task: `Launch request: kind=<kind>; max=<minutes>; <name>=<value>; ...` (or `kind=none; needs: <what>`). An unknown format version or a malformed line is `bad-value`.
`review-eval`: `engine=decide; sub=<calibrate|run|judge>; study=<folder>; result=<file>`, or `engine=grader-eval; sub=<preflight|run>; result=<file>` (`preflight` uses `result=out.log`; `run` also has `stage=<gold|h1|h2>`). Optional, repeatable: `arm=<id>`, `repeat=<i>` (decide `run`), `model=<name>` (grader).
`headless-prompt`: `prompt=<file>; pins=<opus id>,<sonnet id>,<haiku id>; result=out.log`. Write each pin without its `[...]` suffix. Each pin is a model id the gateway itself serves: a pin beginning `claude-gw-`, with or without a suffix, is known only to the local alias proxy, which this run does not use, so decide this first, before the character rule, reply with the reason `alias-pin` and reserve nothing.
Character rule: before a line is built, every plan value, the plan id (the plan folder's name), the plan path, the worktree path and the run folder hold only letters, digits and `_ . / -`, plus the comma between the three pins and `:` in the gateway address; anything else is `bad-value` and nothing is started.
A plan value that is an absolute path or holds `..`, and any path from the worker or the plan that resolves outside the worktree once links are followed, is `bad-value` before anything is copied or read. `result` follows the same rule, because the worker reads it: a refused one starts nothing. After the character rule, `study`, `prompt` and `result` must each print `ok` here, else `bad-value`: `cd '<worktree>' && r='<value>' && case "$r" in ''|/*|*..*) echo bad-value;; *) case "$(realpath -m -- "$r")" in "$(pwd -P)"/*) echo ok;; *) echo bad-value;; esac;; esac`
The plan path is copied only when it resolves to a plan file `.dev/tasks/to-do/<id>/<id>.md` inside the worktree and passes the character rule; otherwise it is `bad-value` and nothing is copied.

## Command per kind (run with `uv run`, the worktree's own code; not a sandbox)

- `uv run superclaude review decide eval <sub> --study <study> [--arm <id>] [--repeat <i>]`
- `uv run superclaude review grader-eval preflight --output <run>/preflight.md [--model <m>]`, or `uv run superclaude review grader-eval run --stage <stage> [--model <m>]`
- `<claude> --print --model opus --output-format json --no-session-persistence --setting-sources user --strict-mcp-config --tools Read,Grep,Glob` (`opus` resolves to the first pin, so a model named in the settings file is not used)
Never pass `--upstream`, `--private`, `--probes-dir`, `--public-dir` or `--repo`. No key value appears in a line, note or reply. `<claude>` is the real program, resolved at start time and confirmed not to be the `ccsession` wrapper; note its path. If that cannot be confirmed, the run goes to the person.
`headless-prompt`: copy the prompt file into your own checkout, outside the run folder, read that copy in full, refuse it (`out-of-scope`) when it asks for more than the plan task says, and feed that copy to standard input. `<input>` is that copy, else `/dev/null`.
Headless trial: passed 2026-12-30, Claude Code 2.1.358
Until that line holds the date and program version of a passed trial, `headless-prompt` takes the person route.

## Gateway address (`headless-prompt` only)

Take the first that is set: `GW_PROXY_UPSTREAM`, else `ANTHROPIC_BASE_URL` in the env block of the user settings file, else `CCSESSION_GATEWAY_URL`. Never print an address that holds a user name or password: read each only with its command here.
Variable, checked as one whole value: `jq -rn 'env.GW_PROXY_UPSTREAM // empty | select(. != "") | if test("\\Ahttps?://[A-Za-z0-9._:/-]+\\z") then . else "refused" end'` (the same for `CCSESSION_GATEWAY_URL`). `refused` ends the search; no output means try the next.
Settings entry only, never the whole file: `jq -r '.env.ANTHROPIC_BASE_URL // empty | strings | if test("\\Ahttps?://[A-Za-z0-9._:/-]+\\z") then . else "refused" end' "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/settings.json"`
Accept any https address, and plain http only to `localhost` or an IPv4 address in 127.0.0.0/8, 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16 or 100.64.0.0/10, never another host name. A refused address, a user name or password in it, or no confirmed address: the person route.
`<assignments>` is empty except for `headless-prompt`: `printenv LITELLM_API_KEY > /dev/null && ANTHROPIC_BASE_URL=<address> ANTHROPIC_AUTH_TOKEN="$LITELLM_API_KEY" ANTHROPIC_DEFAULT_OPUS_MODEL=<opus> ANTHROPIC_DEFAULT_SONNET_MODEL=<sonnet> ANTHROPIC_DEFAULT_HAIKU_MODEL=<haiku>`

## Start
```bash
cd <worktree> && c() { [ "$(realpath -m -- <run>)" = "$(pwd -P)/$(realpath -ms --relative-to=<worktree> -- <run>)" ]; } && c && mkdir -p <parent> && mkdir <run> && echo <start id> > <run>/start-id && { { <assignments> timeout -k 30 <max>m <command> < <input> > <run>/out.log 2> <run>/err.log; }; e=$?; c && t=$(mktemp <run>/exit.XXXXXX) && echo $e > "$t" && mv -fT "$t" <run>/exit; }; exit
```

The run folder `<run>` is `<worktree>/.dev/eval-runs/launch/<plan id>/T<n>-r1/` (person-approved unplanned runs: `.dev/eval-runs/launch/unplanned/<dispatch id>-<n>-r1/`); `mkdir` without `-p` is the lock. The line holds no single quote, and a path with a space or quote is refused. The line starts nothing when a part of `<run>` below the worktree is a link, and writes `exit` only as a new file.
If `<run>` already exists, start nothing: the person decides. First write `reserved` (plan id, task, hash, run folder, `started`) in the run notes; if that fails, start nothing. `started` is the UTC time read just before the start, and every reply for that run repeats it, written `YYYY-MM-DDTHH:MM:SSZ`; a reply's `result` is a path from the worktree root (`out.log` is the run folder's path from the worktree root plus `/out.log`). Then `orca terminal create --worktree path:<worktree> --command '<line>' --json`. Confirm the run folder within 30 seconds; if absent, reply `uncertain`, tell the person and never resend. It counts as absent unless `<run>/start-id` holds this start's `<start id>` (a new `date -u +%s%N` for every start). Otherwise note the handle and reply `started`.

## Reply (`orca orchestration reply --id <message id>`, exactly one)

- `launch started; plan=<p>; task=<n>; run=<folder>; handle=<terminal>; started=<UTC>; max=<min>; result=<path>`
- `launch refused; plan=<p>; task=<n>; reason=<bad-value|not-in-plan|not-approved|out-of-scope|busy|start-failed|alias-pin>`
- `launch uncertain; plan=<p>; task=<n>; run=<folder>; started=<UTC>; max=<min>`

## Person route and restarts

Reflect runs, handoff evaluations, a plan's own script and `kind=none`: show the exact command; after the person's yes use the same lock, `start-id` file (written before the command starts), limit, exit file and reply. A reflect run gets `--output` inside the run folder, is judged by verdict and reason (exit 2 is also a configuration error), and is never given the plan of an unfinished or archived implement run.
One automatic run per plan task. After a restart, a `reserved` line with no handle is a start: tell the person and start nothing. A person-ordered run after an uncertain start reuses `r1`; `r2` is only for a run known to have ended. `orca terminal list` is a side view only.
