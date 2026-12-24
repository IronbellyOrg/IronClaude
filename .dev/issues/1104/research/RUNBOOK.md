# Issue 1104 runbook: the live steps

## In plain words

Background: these commands compare today's related-issue check with three cheaper or different ways of doing it.

What each answer does: no answer is needed to read this. Running the paid steps makes model calls; nothing is posted to GitHub and nothing is deployed.

Risks: a change to a frozen file or setting between runs stops the run; committing `research/data/` would publish issue text, so never do it.

## Before you start

Run every command from the checkout root:
`/home/coder/workspaces/worktrees/IronClaude/issue-1104`

1. Bring the branch up to date with `origin/integration` before `probe`, because `probe` saves the panel models:
   `git fetch origin` then `git rebase origin/integration` (if the branch is already pushed, merge `origin/integration` into it instead; never force push).
2. Set these environment variables. Names only here, never write a value into a file:
   - `ANTHROPIC_BASE_URL`, `ANTHROPIC_AUTH_TOKEN`: the gateway, as any Claude Code session has them.
   - `JEV_API_URL`: the full address of the gateway's Jev route. In the run of 2026-12-23 the address that worked ended in `/v1/systemone`. The gateway guide (`docs/docs-product/ops/jev-litellm-gateway-operational-guide.md`) gives `/typesafe/v1/systemone`, which answered 401 in that run.
   - `JEV_API_KEY`: a gateway key, not the vendor key. That run used the normal gateway key.

   Both addresses may be `https`, or plain `http` on this machine or at an IP address of our own private or Tailscale networks. The runner sends nothing to any other address and says so (this includes an `ANTHROPIC_BASE_URL` set in your user settings file).
3. `gh` must be signed in (used only by `prepare`, which only reads).

No GLM model may answer (owner, 2026-12-23). The runner asks for no model alias whose list names GLM, and `measure` stops at once if a GLM model answers. The gateway chooses the model, so the runner cannot prevent such an answer; it can only refuse it.

The runner sets no spending limit (owner: cost is never a concern), but the gateway may limit the key in `JEV_API_KEY`. All Jev requests together are about 180 million input tokens (about 8 USD at 0.042 USD per million), so check that key's budget before `measure`. A rate-limited or overloaded reply (429, 529) is asked again up to three times. Known limit: `Retry-After` is read only as whole seconds, at most 60; otherwise the waits are 2, 8 and 30 seconds. A pair still refused stays unfinished, and a rerun asks it again. Change this in `run.py` only together with a new freeze.

## Steps, in order

All steps are yours to run, one command at a time. `prepare` and `mine` have already been run in this checkout; their output is in `.dev/issues/1104/research/data/` and `manifest.json`.

### 1. prepare (free, reads GitHub only)

Skip it unless `data/` is missing. Rerunning it clears the hold-out labels, so `label` would have to run again.

```
uv run python -I .dev/issues/1104/research/run.py prepare --archive /home/coder/workspaces/run-evidence/IronClaude/clayphi/2026-12-18_pr1034_issue-963-full-scan
```

Check: it ends with `pairs: 14`. It stops on a wrong archive hash, too few distractor issues, or the upstream repository name.

### 2. mine (free, offline)

```
uv run python -I .dev/issues/1104/research/run.py mine
```

Check: it prints the number of candidate pairs and the pairs as numbers only.

### 3. probe (paid: one call per model and one to Jev)

```
uv run python -I .dev/issues/1104/research/run.py probe
```

Check, before any scored run:

- every line says `pass`, in particular `panel: pass` (the panel models are served);
- `jq '.seats' .dev/issues/1104/research/data/probe.json` shows each seat with the model that served it.

It stops if a gateway variable is unset. A failed `baseline` line stops `freeze`. A failed line of another arm freezes that arm as blocked: fix the cause and run `probe` again if you want the arm.

### 4. label (paid: two readers per candidate pair)

```
uv run python -I .dev/issues/1104/research/run.py label
```

Check: `pairs still without a verdict: 0` (run it again if not), and `hold-out pairs confirmed:` 20 or more. Fewer than 20 is reported as it is; nothing is padded.

### 5. calibrate (paid: 14 Jev requests)

```
uv run python -I .dev/issues/1104/research/run.py calibrate
```

It asks Jev the four questions (shared work, same command or file, blocked by, blocks) about the known target of each of the 14 labelled pairs and sets the threshold just under the weakest of them (never under 0.05 or over 0.70). It never reads the hold-out. The threshold and the 14 results are saved in `manifest.json`.

Check: it prints `development pairs: 14`, the lowest target score and the threshold. A `targets under the threshold:` line means Jev scores those targets under 0.05. Run it before the first freeze. Changing the questions after a scored run would tune them on seen results.

### 6. freeze (free)

```
uv run python -I .dev/issues/1104/research/run.py freeze
```

Check: it prints the freeze id and, if any, the blocked arms. It stops when pairs lack a verdict, when `probe` has not run, when the `baseline` probe failed, or when Jev passed `probe` and `calibrate` has not run for the current requests (questions, model, rule, pairs or how the request is built).

From here on, do not change the runner, the scorer, the manifest, the cases, the check's own files, or these settings in your Claude Code user settings file: hooks, permissions, env, outputStyle, enabledPlugins, effortLevel, alwaysThinkingEnabled. Any change needs `freeze --replace` and a rerun of every `measure` command:

```
uv run python -I .dev/issues/1104/research/run.py freeze --replace
```

### 7. measure (paid)

Run the current check first. A blocked arm refuses to run; leave its lines out.

```
uv run python -I .dev/issues/1104/research/run.py measure --arm baseline --set s0
uv run python -I .dev/issues/1104/research/run.py measure --arm baseline --set holdout
uv run python -I .dev/issues/1104/research/run.py measure --arm baseline --set s1k
uv run python -I .dev/issues/1104/research/run.py measure --arm wordrank --set s0
uv run python -I .dev/issues/1104/research/run.py measure --arm wordrank --set holdout
uv run python -I .dev/issues/1104/research/run.py measure --arm wordrank --set s1k
uv run python -I .dev/issues/1104/research/run.py measure --arm panel --set s0
uv run python -I .dev/issues/1104/research/run.py measure --arm panel --set holdout
uv run python -I .dev/issues/1104/research/run.py measure --arm panel --set s1k
uv run python -I .dev/issues/1104/research/run.py measure --arm jev --set s0
uv run python -I .dev/issues/1104/research/run.py measure --arm jev --set holdout
uv run python -I .dev/issues/1104/research/run.py measure --arm jev --set s1k
uv run python -I .dev/issues/1104/research/run.py measure --arm wordrank --set s10k
uv run python -I .dev/issues/1104/research/run.py measure --arm jev --set s10k
```

Check: each pair ends `ok`. A rerun of the same command retries only unfinished records (`infra`, `unavailable`); finished ones are kept. `invalid` is finished and counts as a failure.

If the gateway starts serving another model for an id that `probe` recorded, the pair ends `unavailable`. If that stays, run `probe` again, `freeze --replace`, and measure again.

It stops on: a file or setting that differs from the freeze (it names it), and an answer from a GLM model.

The full check and the panel are not run at 10,000 issues; their figures there are projected.

### 8. score, report, verify (free, offline)

```
uv run python -I .dev/issues/1104/research/run.py score
uv run python -I .dev/issues/1104/research/run.py report
uv run python -I .dev/issues/1104/research/run.py verify
```

Check: `score` prints pass or fail per arm and the cheapest passing arm; `report` writes `report.md`; `verify` ends `verify: ok`. `verify` names each problem, including missing or unfinished records of an arm that was not blocked.

## What happened in the run of 2026-12-23

- **Jev address that worked:** `JEV_API_URL` was `http://192.168.133.101:4000/v1/systemone` with the normal gateway key, and Jev answered as `jev-1.14.0`. The `/typesafe` path in the gateway guide answered 401.
- **Unfinished by decision:** the Review Panel (rate limit, then quota, of one seat's model) and four Jev cases at 10,000 issues.
- **Finishing the report:** instead of `score`, `report` and `verify`, run `finish.py`. With `--write` it rebuilds `results.json`, `report.md` (with `addendum.md` in it), `measurements.jsonl` and `figures.json`; without it, it only checks them. It passes only when the unfinished records are the sole problems.

```
uv run python -I .dev/issues/1104/research/finish.py --write
uv run python -I .dev/issues/1104/research/finish.py
```

## One limit of the 1,000-issue set

For the current check and the panel, a target in a full part of 100 is read in the same part in `s1k` as in `s0` (one in the last part gains about 19 filler issues), so `s1k` mostly measures added cost, added flags and ranking competition, not a harder screen.

## Committing the results

Committing `.dev/issues/1104/research/` needs the coordinator's go. Never commit `research/data/`: it holds issue text and model replies.
