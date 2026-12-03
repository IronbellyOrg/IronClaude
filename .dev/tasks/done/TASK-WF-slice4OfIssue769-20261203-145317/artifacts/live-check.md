# Real-file enableArtifact live check (Task 4)

Date: 2026-12-03. Claude Code: 2.1.335. Model used: the Sonnet slot of the gateway (`ANTHROPIC_DEFAULT_SONNET_MODEL`, shown on screen as `claude-gw-tier1b[1m]`; both transcripts record `claude-sonnet-5-5`). Never the Opus slot (`claude-gw-tier1a[1m]`).

## Setup
- Two disposable homes under a new temporary directory outside the repository, never the real home. `homeA/.claude/settings.json` first held only `{"model": <the Sonnet slot value>}`, then `superclaude.cli.install_user_setup.apply_settings_defaults(home=homeA)` ran against it (the installer's own settings step, so the keys were written into a real `settings.json` read from the user file, not through `--settings`). The installer added 26 keys and kept the model, so no Opus default was added.
- Keys in homeA's settings file (names): agentPushNotifEnabled, alwaysThinkingEnabled, effortLevel, enableArtifact, enabledPlugins, env, extraKnownMarketplaces, model, modelSettings, outputStyle, skillListingBudgetFraction, skipDangerousModePermissionPrompt, teammateMode, verbose.
- Keys in homeB's settings file (names): the same list without enableArtifact and skillListingBudgetFraction (made from homeA's file with `jq`).
- First-run files seeded in each home: `.claude.json` with onboarding marked complete, a theme, and the working directory trusted.
- Each session ran in `tmux` on its own socket (`tmux -L ic769`) through a wrapper that cleared the environment and passed only PATH, HOME, TERM, the gateway variables `ANTHROPIC_BASE_URL` and `ANTHROPIC_AUTH_TOKEN` (inherited, never written on a command line or into a file) and the three model-slot names. Headless `claude -p` was not used.
- Prompt sent to both sessions, exactly as the task quotes it: "List the names of every tool you can call whose name starts with Artifact. If there is none, answer exactly NONE." The end of each answer was detected from the screen's "done" line, not from any added text.

## Answers
- homeA (both keys present): `NONE` (`./artifacts/live/homeA-pane.txt`).
- homeB (keys absent): `NONE` (`./artifacts/live/homeB-pane.txt`).
- First assistant message usage from the transcripts: homeA input 2, cache creation 10,403, cache read 13,275; homeB input 2, cache creation 9,991, cache read 13,687. Both total 23,680 prompt tokens, so the two sessions sent the same tools and prompt. These numbers are supporting only (homeA also has the smaller skills-list cap, which makes no difference with so few skills).
- Neither transcript's tool list or prompt snapshot names an Artifact tool. A first run of this check had an extra sentence in the prompt (a marker line); the task review flagged that, and this run replaced it with the exact prompt (same answers, so nothing in the result changed).

## Why the control shows no tools
The Claude Code documentation (https://code.claude.com/docs/en/artifacts, Availability) says a session needs a claude.ai account login for the Artifact tool and that "sessions using an API key, gateway token, or cloud-provider credential cannot publish". These sessions authenticate through the gateway token, so the tools are unavailable in both homes whatever `enableArtifact` says. A claude.ai login would have to be copied into a disposable home to get a working control; that was not done, because the home would hold a copy of the real OAuth credentials and a token refresh there could invalidate the real login.

FAILED below means the pass condition (the control shows all three tools) was not met. It does not show that `enableArtifact: false` fails to remove the tools; this check could not observe that effect. The issue 769 pilot (`--settings`, claude.ai login) did observe it, and the real-file case still needs one run in a session that has a claude.ai login.

## Cleanup
- `tmux -L ic769 ls` after `kill-server` printed: `no server running on /tmp/tmux-1000/ic769`.
- The temporary directory was removed (`temp dir removed`).
- sha256 of the real `~/.claude/settings.json` before and after: `real settings.json sha256 unchanged` (4179d839ac3ed86bee682201bdfc0f9a1abd29ab2da7fb281621f3f735a57fc9).
- Occurrences of the value of `ANTHROPIC_AUTH_TOKEN` in the four saved files under `./artifacts/live/`, counted with `grep -c -F -f` against a process substitution and never printed: 0.

LIVE CHECK: FAILED
