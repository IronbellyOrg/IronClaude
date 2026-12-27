argv: bash -c 'jq -r '"'"'"single-value top-level keys: " + ([to_entries[] | select(.key as $k | ["env","modelSettings","enabledPlugins","extraKnownMarketplaces","ironclaudeMarketplace"] | index($k) | not)] | length | tostring), "env names: " + (.env | length | tostring), "modelSettings models: " + (.modelSettings | length | tostring), "plugins: " + (.enabledPlugins | length | tostring), "marketplaces: " + (.extraKnownMarketplaces | length | tostring), "total: " + (([to_entries[] | select(.key as $k | ["env","modelSettings","enabledPlugins","extraKnownMarketplaces","ironclaudeMarketplace"] | index($k) | not)] | length) + (.env | length) + (.modelSettings | length) + (.enabledPlugins | length) + (.extraKnownMarketplaces | length) | tostring)'"'"' src/superclaude/cli/user_settings_defaults.json; echo '"'"'--- the sentence in the guide:'"'"'; grep -n -o '"'"'On a clean home folder the installer adds [^.]*\.'"'"' docs/getting-started/installation.md'
exit code: 0
result: pass
complete: yes
summary: kind=command kept=8 of=8 truncated=no
raw: .dev/evidence/TASK-WF-part13Source-20261227-005919/t3-counts-20261227T011914Z-6b874d3d.log sha256=6b874d3d5d4d70b83908cafdb613e0a2f8dbaa28748ad2daf3aca330091641e0 bytes=295 lines=8 redactions=0
@@ raw 1-8 sha256=6b874d3d5d4d70b83908cafdb613e0a2f8dbaa28748ad2daf3aca330091641e0
single-value top-level keys: 10
env names: 3
modelSettings models: 5
plugins: 8
marketplaces: 1
total: 27
--- the sentence in the guide:
678:On a clean home folder the installer adds 27 entries (the 10 top-level keys, 3 `env` names, 5 `modelSettings` models, 8 plugins and 1 marketplace below).
