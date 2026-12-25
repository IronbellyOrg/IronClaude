# Review of the Understand-Anything plugin at the commit to pin

Read on 2026-12-25 with `artifacts/t1_fetch.sh` (a read-only `git ls-remote` and a shallow fetch of one commit into a new folder made with `mktemp -d` outside this checkout). Nothing fetched was executed, installed or copied into this repository.

## Tag and commit

- Tag: `v2.10.6`
- Commit: `526d0b2a29bb4d63855e4f11e1bb2d9f6d219370`
- Output line of `git ls-remote https://github.com/Lum1104/Understand-Anything.git refs/tags/v2.10.6`:

```
526d0b2a29bb4d63855e4f11e1bb2d9f6d219370	refs/tags/v2.10.6
```

- `git rev-parse HEAD` in the fetched folder printed `526d0b2a29bb4d63855e4f11e1bb2d9f6d219370`.
- The tag is a plain tag (the `refs/tags/v2.10.6^{}` query printed no second line), so the tag and the commit are the same object.

## Where the plugin is, and its manifest

- `.claude-plugin/marketplace.json` at the repository root lists one plugin, `understand-anything`, with `"source": "./understand-anything-plugin"`. The plugin is in the subfolder `understand-anything-plugin`.
- `understand-anything-plugin/.claude-plugin/plugin.json`: name `understand-anything`, version `2.10.6`, licence `MIT`.
- The same manifest gives `https://github.com/KnowifyLab/Understand-Anything` as homepage and repository, not the `Lum1104` address. `git ls-remote https://github.com/KnowifyLab/Understand-Anything.git refs/tags/v2.10.6` printed the same commit, `526d0b2a29bb4d63855e4f11e1bb2d9f6d219370`, so both addresses serve the same tag today.

## Hooks the plugin registers (`understand-anything-plugin/hooks/hooks.json`)

| Event | Matcher | Command |
|---|---|---|
| PostToolUse | `^(Bash|exec)$` | `node "${CLAUDE_PLUGIN_ROOT}/hooks/post-tool-use-auto-update.mjs"` |
| SessionStart | none | `node "${CLAUDE_PLUGIN_ROOT}/hooks/session-start-stale-check.mjs"` |
| SessionStart | none | `node "${CLAUDE_PLUGIN_ROOT}/hooks/update-check.mjs" --session-start` |

## What each script does

- `hooks/post-tool-use-auto-update.mjs` (64 lines). Reads the hook input from standard input. It goes on only when the command that just ran holds `git commit`, `git merge`, `git cherry-pick` or `git rebase`, the project's `.understand-anything/config.json` (or `.ua/config.json`) has `autoUpdate` set to `true`, and a `knowledge-graph.json` exists in that folder. It then prints one line of context that tells the model to read `hooks/auto-update-prompt.md` and update the knowledge graph without asking. Reads: those two project files. Writes: nothing. Starts no other program. No network.
- `hooks/session-start-stale-check.mjs` (70 lines). Reads the project's `.understand-anything/config.json` (or `.ua/`); it goes on only when `autoUpdate` is `true`. It reads `publication.json`, `knowledge-graph.json` and `meta.json` of that folder and runs `git rev-parse HEAD`. When the graph was built at another commit, is partly complete, or waits for a publication recovery, it prints the same kind of context line as above. Writes: nothing. Starts one program: `git rev-parse HEAD`. No network.
- `hooks/update-check.mjs --session-start` (199 lines). Reads the plugin's own `package.json` or `.claude-plugin/plugin.json` for the installed version and the cache file `~/.understand-anything/update-check.json`. When the cache is older than one day it starts a detached copy of itself with `--refresh`; that copy sends one GET request to `https://api.github.com/repos/KnowifyLab/Understand-Anything/releases/latest` (or to the address in `UA_UPDATE_CHECK_URL` when that is set), with a fixed User-Agent and no project data, and writes the answer (version, title, link, time) to the cache file. When the cache names a newer release that was not announced yet, it prints one `systemMessage` line telling the user that a newer release exists and how to update. Writes: only `~/.understand-anything/update-check.json` (through a temporary file beside it). Starts one program: `node` on itself. Network: the one GET above, at most once a day. It does nothing when `UA_NO_UPDATE_CHECK`, `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` or `CI` is set to a true value.
- `hooks/auto-update-prompt.md` (133 lines) is not a script: it is the instruction text the first two hooks point the model to. It tells the model to run the plugin's own helpers under `skills/understand/` (`recover-publication.mjs`, `prepare-incremental.mjs`, `compute-batches.mjs`, `merge-batch-graphs.py`, `prepare-symbol-retry.mjs`, `record-incremental-failure.mjs`, `normalize-tour.mjs`, `finalize-incremental.mjs`, `prune-code-lessons.mjs`) on the current project and to write under the project's `.understand-anything/` (or `.ua/`) folder. It is reached only in a project where the user set `autoUpdate` to `true`. The helpers themselves were not read line by line in this review.

## Result

At commit `526d0b2a29bb4d63855e4f11e1bb2d9f6d219370` the plugin registers three hook commands, all plain Node scripts that ship in the plugin folder. Two of them do nothing unless the project has its own Understand-Anything data folder with `autoUpdate` switched on; they only read that folder, run `git rev-parse HEAD`, and print a line that asks the model to refresh the project's knowledge graph. The third asks GitHub once a day whether a newer release exists, sends no file content or project data, and writes one small cache file in the plugin's own folder in the home directory (`~/.understand-anything/`). No hook sends file content to a network address, and no hook changes a file outside the project's own data folder and the plugin's own data. The review found nothing that would stop the pin. Three things are recorded for the pull request, none of them a reason to stop: the plugin's manifest names `KnowifyLab/Understand-Anything` as its home while the pinned catalogue entry uses the `Lum1104` address (both serve the same commit for this tag today); the daily release notice tells the user to choose "Update now" or to switch on auto-update for the `understand-anything` marketplace, which is advice written for the unpinned copy; and in a project where `autoUpdate` is on, the hooks tell the model to update the graph without asking the user.

## Newer tag

No tag newer than `v2.10.6` exists today (2026-12-25). The newest tags, newest first, were `v2.10.6`, `v2.10.1`, `v2.10.0`, `v2.9.8`.
