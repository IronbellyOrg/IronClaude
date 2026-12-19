# T2: Claude command and pairing

Run on 2026-12-19 (UTC). The pairing code is shown as `<code>` everywhere; none is written here.

## Claude command on the workspace's Orca

Nothing to set by hand. The settings store of the workspace's Orca (`~/.config/orca/profiles/local-default/profile-state.db`, document `settings`, read from a copy) already holds `agentCmdOverrides.claude = /home/coder/.local/bin/ccsession-orca`. `command -v ccsession-orca` on the workspace prints that path. The template sets it.

## Pairing

The workspace's Orca runs `orca-ide serve --bind 127.0.0.1 --port 6768 --pairing-address https://orca--rt-staging-1478--clay.coder.ironbelly.org/`. Its first pairing code is in the `pairing.url` field of the first line of `~/.aidev-orca/stdout` on the workspace.

1. `orca environment add --name rt-staging-1478 --pairing-code <code>` with that code saved the server, but every call after it printed `Could not connect to the remote Orca runtime.` The address in the code is the Coder app URL. Without a Coder login it answers `303` to the Coder sign-in page (`curl` without credentials); with the Coder session token as a header it answers `200`. The Orca client cannot send a Coder login, so a pairing code that names that address does not work from this machine.
2. A pairing code is single use: the same code added a second time printed `The host refused this pairing code`.
3. What works: forward the port and ask the workspace's Orca for an offer that names the forwarded address.

```text
coder port-forward rt-staging-1478 --tcp 16768:6768          # kept running in the background
orca pair --json --rotate --address 127.0.0.1:16768          # run on the workspace (coder ssh)
orca environment add --name rt-staging-1478 --pairing-code <code>
```

`orca pair --address 127.0.0.1:16768` puts `ws://127.0.0.1:16768` in the code. `--rotate` replaces the unused offer. The first run of `orca pair` without `--rotate` printed part of an offer in the working log (the `webClientUrl` field); that offer was replaced by the `--rotate` run before it was used, so the printed part no longer works.

Result:

```text
$ orca environment list
a857adff-49a4-4472-8fd3-3fbf2f817a29  rt-staging-1478  ws://127.0.0.1:16768
$ orca worktree list --environment rt-staging-1478
No worktrees found.        (the answer comes from the workspace's Orca)
```

The server entry works only while the port forward runs on this machine. Orca on the workspace accepts it because the forward arrives from `127.0.0.1` on the workspace.

## A short Claude session on the workspace

The folder `/tmp/rt-t2` was made on the workspace (`git init`) and registered with `orca repo add --path /tmp/rt-t2 --kind folder --environment rt-staging-1478` (a path on the server, absolute).

```text
orca agent launch --agent claude --worktree path:/tmp/rt-t2 --surface terminal \
  --prompt "Reply with the single word READY and nothing else." --environment rt-staging-1478 --json
orca terminal wait --terminal <handle> --for tui-idle --environment rt-staging-1478
orca terminal read --terminal <handle> --screen --environment rt-staging-1478
```

The first try stopped on Claude Code's first-run screen ("Choose the text style"); `terminal wait` returned `satisfied: false` with `blockedReason: agent-interactive-prompt`. The workspace is a fresh home, so `~/.claude.json` had no theme and no onboarding flag. One-time setup on the workspace, written into `~/.claude.json` with `jq` before the second try: `theme` set to `dark`, `hasCompletedOnboarding` set to `true`, and `projects["/tmp"].hasTrustDialogAccepted` set to `true` so the folder trust screen does not stop sessions in `/tmp/rt-*` scratch folders (the old file was kept as `~/.claude.json.pre-1478`). Read back afterwards, the file holds `hasCompletedOnboarding: true` and the `/tmp` trust flag but no `theme` key: Claude Code dropped that key itself after it started, and the second try did not show the theme screen. So the onboarding flag and the trust flag are the settings that remain; whether `theme` was needed at all was not tested.

Second try, read back from the screen:

```text
rt-t2 master > /home/coder/.local/bin/ccsession-orca '--dangerously-skip-permissions' 'Reply with the single word READY and nothing else.'
[ccsession] tier1b (Tier 1b: claude-sonnet-5-5, gpt-6.1-sol, muse-wonder-full-1.0): model claude-gw-tier1b[1m], ...
[ccsession] Cached 22 curated gateway models before launch
 ▐▛███▛█   Claude Code v2.1.346
 ...        /tmp/rt-t2
❯ Reply with the single word READY and nothing else.
● READY
```

So a session started through the paired server runs `ccsession-orca`, reaches the gateway with no Claude login screen, and starts in the folder of the workspace it was launched in. `orca terminal wait --for tui-idle` returned `satisfied: true`.
