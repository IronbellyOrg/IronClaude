# Jev plugin pin research, 2026-11-26 (issue 553)

Read-only research. Nothing was changed in any repository. The clone is in /tmp/jev-pin-research/skills.

## Repository and tags

- Upstream: https://github.com/typesafe-ai/skills (issue 553 body names `typesafe@typesafe-ai`, skill `typesafe-ai` from `typesafe-ai/skills`). The evaluation issues 574 and 575 are about different repositories (tamaratran/fast-jev-compaction and tamaratran/jev-pruner, third-party tools that call the Jev API); they name no commit for the skills plugin. Issue 553 and its 2026-11-24 review also name no commit. So there is no previously pinned commit to honour; the pin below is new.
- Tags (git ls-remote --tags): v0.5.7 = 65a39f393687675ce170e6094757de20370365b9, v0.6.2 = 302eea662c54bca6730873fe245bec1d69ebc23d. Newest tag by version and by commit date: v0.6.2.
- v0.6.2 full commit: 302eea662c54bca6730873fe245bec1d69ebc23d. It is a lightweight tag (git cat-file -t returns commit; no peeled `^{}` entry), so the tag commit is the pin commit. The default branch `main` is at the same commit; commit message "Release v0.6.2", dated 2026-10-23T21:40:51Z. Last push to the repo was 2026-10-23.
- GitHub Releases: none (gh api repos/typesafe-ai/skills/releases returns 0). Only tags exist. Renovate's github-tags datasource reads tags, so this is enough for the monitor.
- Licence: MIT. /LICENSE and skills/typesafe-ai/LICENSE are identical (1068 bytes, "MIT License, Copyright (c) 2026 TypeSafe AI"); GitHub reports MIT.
- Repo contents at v0.6.2 (6 files): README.md, LICENSE, .claude-plugin/plugin.json (name `typesafe`, version 0.6.2), .claude-plugin/marketplace.json (marketplace `typesafe-ai`, one plugin `typesafe`, source "./"), skills/typesafe-ai/SKILL.md, skills/typesafe-ai/LICENSE.

## Skill text review

Reviewed all six files at 302eea6.

- No code, hooks, scripts, package.json or MCP config exist. The plugin is Markdown plus two JSON manifests only. plugin.json (12 lines) has no hooks entry. So installing it makes no network call by itself and runs nothing.
- API key: the text only mentions `TYPESAFE_API_KEY` as the user's own key. skills/typesafe-ai/SKILL.md lines 213 to 218 (section "Test with the live API"): the agent must ask the user for permission first, get a budget, disclose what data will be sent (point out personal or private data), and say that the user's `TYPESAFE_API_KEY` will be used. No key is stored or read by the plugin.
- Network: the skill tells an agent to read live documentation at https://docs.typesafe.ai (SKILL.md lines 44 to 58) and the OpenAPI spec at https://api.typesafe.ai/openapi.json (line 46). Those are reads of public docs, and only happen if an agent follows the text. Line 61 allows falling back to the installed SDK types if the docs cannot be reached.
- Sending text out: the only path that sends conversation, command, output or code text to TypeSafe is an agent making a live test request for code the user is building, and only after the user's permission (lines 213 to 218). The skill sends nothing on its own. Line 81 says to keep API keys on the server. No base URL option exists in the text (grep for baseUrl, base_url, fetch, curl, process.env found nothing outside docs links).
- Risk to note: skill text steers agent behaviour (it enters the model's context when the description matches), so a later tag could change what agents are told. That is the reason to pin and review each bump, as the 2026-11-17 owner decision says.
- Greps used across the tree: https?://, api key, TYPESAFE_, baseUrl, fetch, curl, process.env, npm, npx, hooks, send, install.

## Draft entry

Draft only, not applied. Add as a second element of `ironclaudeMarketplace.plugins` in src/superclaude/cli/user_settings_defaults.json (after the ponytail object, with a comma):

```json
      {
        "name": "typesafe",
        "description": "TypeSafe Jev agent skill v0.6.2, pinned by IronClaude",
        "source": {
          "source": "github",
          "repo": "typesafe-ai/skills",
          "ref": "v0.6.2",
          "sha": "302eea662c54bca6730873fe245bec1d69ebc23d"
        }
      }
```

Check against the Coder regex (renovate-global.json5, custom manager for user_settings_defaults.json, lines 109 to 117):
- Pattern 1: `"repo": "(?<depName>...)",\s*"ref": "v?N.N.N",\s*"sha": "<40 hex>"` matches `typesafe-ai/skills`, `v0.6.2` and the 40 lowercase hex characters.
- Pattern 2: `"description": "[^"]* vN.N.N, pinned by IronClaude",\s*"source": {\s*"source": "github",\s*"repo": "..."` matches: the description ends in ` v0.6.2, pinned by IronClaude`, and `source` follows with `"source": "github"` then `repo` as the first two keys. Keep that key order.
- Not run through Renovate here (UNVERIFIED that the dashboard proposes a bump; issue 553 step 3 asks for that check after merge).

## Wiring

How ponytail is wired in origin/integration src/superclaude/cli/user_settings_defaults.json:
- `enabledPlugins` has `"ponytail@ironclaude": true` (line 36). The `ironclaude` marketplace is NOT in `extraKnownMarketplaces` (lines 38 to 51 hold only claude-plugins-official and understand-anything).
- The pinned entry is in `ironclaudeMarketplace.plugins` (lines 52 to 70). install_user_setup.py writes that catalog to ~/.claude/ironclaude-marketplace/ on each run and installs enabled catalog plugins at their pinned sha (docstring lines 17 to 19; pinned map near line 439; `_CATALOG_KEY` line 53).
- So the plugin must be listed in two places: the catalog entry above and a new `enabledPlugins` line `"typesafe@ironclaude": true`. The plugin id is `<plugin name>@<catalog name>`, so `typesafe@ironclaude`, NOT `typesafe@typesafe-ai` as the issue's acceptance criterion says (the issue already flags this to reconcile). No `extraKnownMarketplaces` entry is needed.
- Also noticed: install_user_setup.py line 51 has `_RENAMED_PLUGINS = {"ponytail@ironclaude": "ponytail@ponytail"}` while the defaults still list `ponytail@ironclaude`. Not investigated; the implementer should confirm it does not affect a second catalog plugin (UNVERIFIED).
- Tests to extend: ponytail ones in tests/cli/test_install_user_setup.py (around lines 113 to 137; `ponytail@ironclaude` assertions at 119, 154, 168). Line 154 builds an expected map from all defaults except ponytail, so a second `@ironclaude` plugin may need that test changed.

## Recommendation

The evidence supports adding it to the default install now, pinned at v0.6.2. OD3 does not need to be answered first for this.
- Why: the plugin is Markdown only, with no hooks, code, key handling or base URL, and makes no network call on install or on its own. MIT licensed. The only data path (live test requests) is gated in the skill text by a user permission step with disclosure, and needs the user's own `TYPESAFE_API_KEY`, which the installer would not ship.
- OD3 (may private finding text go to an external service) governs actually calling Jev with private text (issue 552's classifier, and the third-party tools in 574 and 575). It does not gate having the skill text installed. OD3 must be answered before any IronClaude feature calls the API. The docs note in issue 553 (user supplies own key; installer sends nothing) should say this plainly.
- Caveat for the owner: with the skill present, an agent working on code that calls TypeSafe may offer to run live requests; the skill's permission step covers that, but it is an agent-behaviour risk, not an installer one.
- Each future bump needs a text review of the new tag.

## Not verified

- Whether Renovate actually proposes a pin PR for new tags (needs a monitor run after merge).
- Whether Claude Code's plugin installer accepts a `source: github` pin with `ref` and `sha` for a repo whose own marketplace.json uses `source: "./"` (ponytail precedent suggests yes; nothing was installed).
- The doc pages linked from SKILL.md were not fetched and could change independently of the pin.
- The `_RENAMED_PLUGINS` interaction noted above.
- Evidence from 574 and 575 is a 2026-11-16 web-fetch summary by the issue authors, not repository files; neither mentions the skills repo.
