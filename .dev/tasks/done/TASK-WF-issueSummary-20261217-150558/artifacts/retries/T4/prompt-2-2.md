268930567b8cf0b91b54f0a5e5325cf175954ba4
Review one task for spec compliance.

Task brief: ## Task 4: Record what the pinned Ponytail hooks do when the mode is off

Covers: REQ-1252004, REQ-1252005

Depends on: Task 1

Write `./artifacts/t4-pinned-hooks.md`, the evidence that Task 5's documentation text may rely on. Read, without running them, the Ponytail hook files at the pinned commit `4b36f09c2754e7663f93afe1ee8b79b684e59356` (the session-start activation hook, the subagent hook and the mode-tracker hook that the pinned plugin's hooks manifest registers; the older cached v5.3.3 copy under `~/.claude/plugins/cache/ironclaude/ponytail/` names them `hooks/ponytail-activate.js`, `hooks/ponytail-subagent.js` and `hooks/ponytail-mode-tracker.js` and is only a lead, not evidence for v5.4.0). Read the files from the pinned commit's source tree with a read-only fetch; do not install, update or execute any vendor code. Cite each finding as file and line range at that commit.

Acceptance criteria:
- The artifact has one section per behavior: a session start with `PONYTAIL_DEFAULT_MODE` set to `off` emits no `PONYTAIL MODE ACTIVE` context; a subagent start with that default injects no Ponytail rules; typing `/ponytail lite` turns Ponytail on for the session.
- Each section quotes the deciding lines with file and line range at the pinned commit, or states `not checked` with the reason (for example the source was unreachable) when it could not read that file; each section ends with `supported` or `unsupported`, and the first two sections are the evidence for the session-start and subagent requirement while the third is the evidence for the manual-activation requirement.
- A requirement whose sections are all `unsupported` stays unmet: the artifact says so, Task 4 stops with that requirement open, and Tasks 5 and 6 state no behavior that only that requirement's sections would support.
- The artifact says plainly that no fresh Claude session was started, so the fresh-session behavior is read from source only, and it lists any behavior that differs from the 5.3.3 lead.
- No file outside `./artifacts/` is written by this task.

AC ids (in source order):
T4.AC1: The artifact has one section per behavior: a session start with `PONYTAIL_DEFAULT_MODE` set to `off` emits no `PONYTAIL MODE ACTIVE` context; a subagent start with that default injects no Ponytail rules; typing `/ponytail lite` turns Ponytail on for the session.
T4.AC2: Each section quotes the deciding lines with file and line range at the pinned commit, or states `not checked` with the reason (for example the source was unreachable) when it could not read that file; each section ends with `supported` or `unsupported`, and the first two sections are the evidence for the session-start and subagent requirement while the third is the evidence for the manual-activation requirement.
T4.AC3: A requirement whose sections are all `unsupported` stays unmet: the artifact says so, Task 4 stops with that requirement open, and Tasks 5 and 6 state no behavior that only that requirement's sections would support.
T4.AC4: The artifact says plainly that no fresh Claude session was started, so the fresh-session behavior is read from source only, and it lists any behavior that differs from the 5.3.3 lead.
T4.AC5: No file outside `./artifacts/` is written by this task.
Global constraints: ## Constraints

- Leave the Pragmatic output style and helper, the Ponytail pin (v5.4.0, commit `4b36f09c2754e7663f93afe1ee8b79b684e59356`) and every other Ponytail feature unchanged.
- Add no migration code and no change to `src/superclaude/cli/install_user_setup.py`: it already adds only absent keys and keeps a user's value. Any migration is a documented, optional, user-run edit.
- Do not edit or stage anything under `.claude/`, and do not edit the historical Ponytail installation entry in `CHANGELOG.md` or the transcripts under `docs/testing/`.
- Run tests with `uv run pytest`, never `python -m` or bare `pip`.
Start sha: 268930567b8cf0b91b54f0a5e5325cf175954ba4
Diff against the start snapshot: 
--- new untracked file .dev/tasks/to-do/TASK-WF-issueSummary-20261217-150558/artifacts/t4-pinned-hooks.md (full contents) ---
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


Codegraph context
index_state=fresh checked_at=2026-12-17T15:12Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1252 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1252
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none found on the Grep and Read floor (the changed values are a JSON value, test functions and prose).

Delta diff from the previous reviewed tree (empty on the first review): --- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261217-150558/artifacts/t4-pinned-hooks.md (previous reviewed tree)
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261217-150558/artifacts/t4-pinned-hooks.md
@@ -20,7 +20,7 @@
 - `hooks/ponytail-instructions.js:45`, `:81` and `:87` are the places that write the text `PONYTAIL MODE ACTIVE — level: ...`; `getPonytailInstructions` is only called after the off exit in this hook.
 - `hooks/ponytail-runtime.js:66-70`: `clearMode()` removes the mode flag files, so a later hook reads no mode.
 
-Label: supported. With the default `off` the SessionStart hook writes no flag and emits no rules, no map and no statusline note.
+Label: supported, with one limit. With the default `off`, a startup, resume or clear session start writes no flag and emits no rules, no map and no statusline note. A `compact` event is different: line 193 passes the live level (`readMode() || 'off'`) instead of the environment default, and `hooks/claude-codex-hooks.json:5` includes `compact` in the SessionStart matcher, so after a manual `/ponytail <level>` the hook emits that level's rules again after a compact (manual activation, as intended).
 
 ## Section 2: a subagent start injects no Ponytail rules
 

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=T4.AC4 at=.dev/tasks/to-do/TASK-WF-issueSummary-20261217-150558/artifacts/t4-pinned-hooks.md:7 anchor=/home/coder/.claude/plugins/cache/ironclaude/ponytail/5.3.3/.claude-plugin/plugin.json:10-11 chk=y,y,n,n family=lead-comparison fix=Read the cached 5.3.3 files and rewrite the paragraph to say what actually differs; per the reviewer, no behavior in the three sections differs and only the mode-tracker line numbers shifted (/ponytail lite at 105 vs 112, setMode at 133 vs 139-141, MODE CHANGED at 143 vs 150). first=A1 origin=new: The paragraph says the pinned plugin differs from 5.3.3 because its hook manifest is hooks/claude-codex-hooks.json and it has shared modules ponytail-config.js, ponytail-runtime.js and ponytail-instructions.js, and that its line numbers are the pinned ones, not the 5.3.3 ones. The cached 5.3.3 copy has the same plugin.json hooks list (lines 10-11), the same hooks/claude-codex-hooks.json registering the three hooks, and the same config, runtime and instructions modules; the activate and subagent hooks sit on the same lines in both versions. So the stated differences are false, and the artifact never says that no behavior differs.
F2.1 sev=blocking trigger=B2 ac=T4.AC2 at=.dev/tasks/to-do/TASK-WF-issueSummary-20261217-150558/artifacts/t4-pinned-hooks.md:56 anchor=/tmp/pinned-ponytail-4b36f09c/hooks/ponytail-activate.js:193 chk=n,y,n,n family=session-start-scope fix=Qualify the Section 1 label: with the default off, a startup, resume or clear session start emits nothing, but a compact event re-runs the hook with the live level (`readMode() || 'off'`), so after a manual `/ponytail <level>` it emits the rules again. Say so in the same way Section 2 states its limit. covers="a session start with `PONYTAIL_DEFAULT_MODE` set to `off` emits no `PONYTAIL MODE ACTIVE` context" first=A1 origin=late: The label says "With the default `off` the SessionStart hook writes no flag and emits no rules, no map and no statusline note". The matcher at `hooks/claude-codex-hooks.json:5` includes `compact`. For `compact` the call at line 193 passes the live flag instead of the env default, so a session that was switched on by hand re-emits `PONYTAIL MODE ACTIVE`, and Task 5 could repeat the unqualified claim.
Saved-probe re-check hit locations (may be empty): probe-1-1 family lead-comparison hit location: .dev/tasks/to-do/TASK-WF-issueSummary-20261217-150558/artifacts/t4-pinned-hooks.md:7
probe-2-1 family session-start-scope hit location: .dev/tasks/to-do/TASK-WF-issueSummary-20261217-150558/artifacts/t4-pinned-hooks.md:23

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
