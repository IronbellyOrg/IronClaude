# Pinned Ponytail hooks with the default mode off (evidence for Tasks 5 and 6)

Pin: `DietrichGebert/ponytail`, tag v5.4.0, commit `4b36f09c2754e7663f93afe1ee8b79b684e59356` (the pin in `src/superclaude/cli/user_settings_defaults.json`).

How this was read: each file below was fetched read-only with `curl` from `raw.githubusercontent.com` at that commit into the scratch directory `/tmp/pinned-ponytail-4b36f09c` (outside the repository) and read with line numbers. No vendor file was executed, installed or updated, and no Claude session was started. This is a source reading, not a fresh-session test. All paths and line numbers below are in the vendor repository at the pinned commit.

Comparison with the older cached v5.3.3 copy that earlier notes used as a lead (`~/.claude/plugins/cache/ironclaude/ponytail/5.3.3/`), compared file by file with `diff` against the fetched pinned copies: no behavior of the three sections below differs. The 5.3.3 copy has the same three hooks in `hooks/claude-codex-hooks.json` (only the command string changed), the same `hooks/claude-band.json` and an identical `hooks/ponytail-instructions.js`. `hooks/ponytail-activate.js` and `hooks/ponytail-subagent.js` differ by one added line each (`process.stdin.setEncoding('utf8');`, after the lines cited below); `getDefaultMode()` in `hooks/ponytail-config.js` is identical, though that file changed elsewhere. What does differ: `hooks/ponytail-mode-tracker.js` gained error handling for `/ponytail default <mode>` (pinned lines 70-78), which moves the `/ponytail lite` lines from 105 and 133-143 in 5.3.3 to 112 and 139-150 in the pinned copy; `hooks/ponytail-runtime.js` now reads and writes the mode flag through `readModeFlag` and `writeModeFlag` and counts only a known mode as set. The line numbers below are the pinned ones.

## Which hooks the pinned plugin loads

- `.claude-plugin/plugin.json:9-12` lists the hook manifests `./hooks/claude-codex-hooks.json` and `./hooks/claude-band.json`.
- `hooks/claude-codex-hooks.json:3-15` registers `SessionStart` (startup, resume, clear, compact) for `hooks/ponytail-activate.js` (command at line 9). Lines 16-27 register `SubagentStart` for `hooks/ponytail-subagent.js` (command at line 21). Lines 28-39 register `UserPromptSubmit` for `hooks/ponytail-mode-tracker.js` (command at line 33).
- `hooks/claude-band.json:3-5` registers only the band module `./band/register.tsx`. That module was not read here; it is not part of any of the three sections below.

## Section 1: a session start with PONYTAIL_DEFAULT_MODE set to off emits no PONYTAIL MODE ACTIVE context

- `hooks/ponytail-config.js:122-130`: `getDefaultMode()` returns the normalized `PONYTAIL_DEFAULT_MODE` environment value first, before any config file.
- `hooks/ponytail-activate.js:193`: `activate(source === 'compact' ? (readMode() || 'off') : getDefaultMode());` is the SessionStart call.
- `hooks/ponytail-activate.js:31-36`: `function activate(mode) {` then `if (mode === 'off') { clearMode(); process.exit(0); }` with the comment "skip activation entirely, don't write flag or emit rules". This exit comes before the ruleset is built (`let output = getPonytailInstructions(mode);` at line 61), before the codebase map (line 67) and before the statusline note (`// 3. Detect missing statusline config` at line 73).
- `hooks/ponytail-instructions.js:45`, `:81` and `:87` are the places that write the text `PONYTAIL MODE ACTIVE — level: ...`; `getPonytailInstructions` is only called after the off exit in this hook.
- `hooks/ponytail-runtime.js:66-70`: `clearMode()` removes the mode flag files, so a later hook reads no mode.

Label: supported, with one limit. With the default `off`, a startup, resume or clear session start writes no flag and emits no rules, no map and no statusline note. A `compact` event is different: line 193 passes the live level (`readMode() || 'off'`) instead of the environment default, and `hooks/claude-codex-hooks.json:5` includes `compact` in the SessionStart matcher, so after a manual `/ponytail <level>` the hook emits that level's rules again after a compact (manual activation, as intended).

## Section 2: a subagent start injects no Ponytail rules

- `hooks/ponytail-subagent.js:17-22`: `const mode = readMode();` then `if (!mode || mode === 'off') { process.exit(0); }` ("Absent flag or off → ponytail isn't active; inject nothing").
- `hooks/ponytail-subagent.js:24-30`: the injection (`writeHookOutput('SubagentStart', ...)`) is only defined and reached after that exit.
- `hooks/ponytail-runtime.js:74-76`: `readMode()` reads the per-project mode flag; it is absent after Section 1 ran `clearMode()`.

Label: supported, with one limit. The subagent hook reads the live per-project mode flag, not the environment default, so a flag set by a manual `/ponytail <level>` in the same project directory (by any session) makes its subagents receive the rules. That is manual activation, which is intended.

## Section 3: typing `/ponytail lite` turns Ponytail on for the session

- `hooks/ponytail-mode-tracker.js:62`: the command match `cmd === '/ponytail' || cmd === '/ponytail:ponytail'`.
- `hooks/ponytail-mode-tracker.js:112-115`: `if (arg === 'lite') mode = 'lite'; else if (arg === 'full') ...; else if (arg === 'ultra') ...; else if (arg === 'off') ...`.
- `hooks/ponytail-mode-tracker.js:139-141`: for a mode that is not off, `setMode(mode)` writes the flag.
- `hooks/ponytail-mode-tracker.js:150-155`: it emits `'PONYTAIL MODE CHANGED — level: ' + mode` (the full ruleset is added only for Codex and Cursor).
- `hooks/ponytail-mode-tracker.js:116-125`: a bare `/ponytail` while off switches on at the default level, which is `full` when the default is also off.
- Together with `hooks/ponytail-subagent.js:17-26`, the flag written here is what makes later subagent starts inject the rules.

Label: supported. `/ponytail lite`, `/ponytail full`, `/ponytail ultra` and a bare `/ponytail` are all read from the source above (the `lite` rows cite lines 112 and 139-155; `full` and `ultra` line 113-114; bare `/ponytail` line 116-125).

## What this does not show

- No fresh Claude Code session, no hook execution and no subagent start was run; the three behaviors are read from source at the pinned commit.
- The band module (`hooks/band/`, registered by `hooks/claude-band.json`) was not read.
- Whether Claude Code loads exactly the manifests listed in `.claude-plugin/plugin.json` is taken from that file, not observed.
