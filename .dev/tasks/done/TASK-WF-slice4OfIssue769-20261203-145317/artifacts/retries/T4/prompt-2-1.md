697ec892ffa245c2855da620083bf2d59e4b65ae
Review one task for spec compliance.

Task brief: 
## Task 4: Record the real-file enableArtifact check in disposable interactive sessions

Depends on: Task 1

Write the evidence to `./artifacts/live-check.md` and to files beside it under `./artifacts/live/`. Create a temporary directory outside the repository with `mktemp -d /tmp/ic769-live.XXXXXXXX` holding two homes, `homeA` and `homeB`, and never use the real home. In `homeA/.claude/settings.json` first write only a Sonnet model choice (`"model"` set to the value of the `ANTHROPIC_DEFAULT_SONNET_MODEL` environment variable, read by name and never printed), so the installer keeps it and never adds its default Opus `model`; then call the installer's own settings step against that home with `uv run python -c` importing `apply_settings_defaults` from `superclaude.cli.install_user_setup` and calling it with `home=Path(<homeA>)`. That writes the two keys into a real `~/.claude/settings.json`-shaped file read from the user file, not through `--settings`. Make `homeB` a copy of that settings file with both new keys removed (`jq 'del(.skillListingBudgetFraction, .enableArtifact)'`) so it differs only by those keys. Both homes also need whatever first-run files the session needs to start without a dialog (for example `.claude.json` with onboarding marked complete and the working directory trusted); record what was seeded. Start one interactive session per home in `tmux` on its own socket (`tmux -L ic769`), with `env HOME=<home>`, the model `sonnet`, a clean working directory under the temporary directory, and the gateway variables (`ANTHROPIC_BASE_URL`, `ANTHROPIC_AUTH_TOKEN`) inherited from the environment rather than written on any command line or into any file; unset the session-marker variables of the outer session by name (`CLAUDECODE`, `CLAUDE_CODE_SESSION_ID`, `CLAUDE_CODE_CHILD_SESSION`, `CLAUDE_CODE_ENTRYPOINT`). Headless `claude -p` never carries the three Artifact tools, so it is not used. In each session send one prompt: "List the names of every tool you can call whose name starts with Artifact. If there is none, answer exactly NONE." Save `tmux capture-pane -p -S -300` of each session to `./artifacts/live/homeA-pane.txt` and `./artifacts/live/homeB-pane.txt`, copy each session's transcript file from `<home>/.claude/projects/` to `./artifacts/live/homeA-transcript.jsonl` and `./artifacts/live/homeB-transcript.jsonl`, and read the first assistant message's `usage` numbers from each (these differ by more than the Artifact tools, because `homeA` also has the smaller skills list, so they are recorded as supporting numbers only). Finish by killing the tmux server (`tmux -L ic769 kill-server`), removing the temporary directory, and comparing the sha256 of the real `~/.claude/settings.json` before and after the whole task. If an interactive session cannot be started or cannot reach the model, do not substitute anything: record the exact reason and the last pane text.

Acceptance criteria:
- T4.AC1: `./artifacts/live-check.md` ends with exactly one status line that is `LIVE CHECK: PASSED`, `LIVE CHECK: FAILED` or `LIVE CHECK: NOT RUN (<reason>)`, and above it records the `claude --version`, the model used (a Sonnet model, never Opus), the keys present in each home's settings file (key names only), what first-run files were seeded, the exact prompt, and the verbatim answer of each session. `PASSED` is allowed only when `homeA` names none of the three tools (`NONE` or an equivalent that lists none of Artifact, ArtifactComments, ArtifactData) and `homeB` names all three; any other result is `FAILED`, with the answers quoted.
- T4.AC2: Both pane captures and both transcript copies exist under `./artifacts/live/` when the sessions ran, and none of the saved files contains the value of `ANTHROPIC_AUTH_TOKEN` (checked with `grep -c -F -f` against the variable's value supplied through a file descriptor, never printing the value, and the count recorded as 0).
- T4.AC3: The log records that `tmux -L ic769 ls` reports no server after cleanup, that the temporary directory no longer exists, and that the sha256 of the real `~/.claude/settings.json` is the same before and after.
Global constraints: 
- The installer already has the merge this slice needs: `apply_settings_defaults` in `src/superclaude/cli/install_user_setup.py` (line 230) adds a top-level key only when `key not in settings`, writes one `settings.json.bak.<time>` backup and one atomic write per run, writes nothing when no key was added, and refuses a malformed or non-object file ("left untouched"). Its data is `src/superclaude/cli/user_settings_defaults.json`. So the change is data plus tests plus one doc sentence. Do not edit `src/superclaude/cli/install_user_setup.py` or `src/superclaude/cli/install_hooks.py`, and do not write a second merge routine. If a test written from the requirements fails against the unchanged code, stop and report the failure instead of changing the code.
- The source text names `src/superclaude/cli/install_hooks.py`, `tests/unit/test_cli_install.py` and `tests/cli/test_install_hooks.py`; the code found in Wave 1 puts the plain-key merge in `install_user_setup.py`, so the new tests go in `tests/cli/test_install_user_setup.py`. `tests/unit/test_cli_install.py` and `tests/cli/test_install_hooks.py` still run in the gates unchanged.
- Edit only `src/superclaude/cli/user_settings_defaults.json`, `tests/cli/test_install_user_setup.py` and `docs/getting-started/installation.md`. Do not touch `src/superclaude/hooks`, agents, the project `CLAUDE.md`, `hooks.json`, the plugin hook registration, the Coder template or any `plugins/` file (there is no plugin copy of the defaults file). No environment switch, flag or `skillOverrides` key is added.
- Every test and every live step uses a temporary `HOME` and never the real `~/.claude`. Run Python only through `uv run`. Any live Claude session uses Sonnet, never Opus.
- Do not stage anything under `.claude/` (edit `src/`, then `make sync-dev`).
- Work on branch `ironbelly/issue-769-ins4`, based on origin/integration.
Start sha: 697ec892ffa245c2855da620083bf2d59e4b65ae
Diff against the start snapshot: 
Codegraph context: index_state=fresh checked_at=2026-12-03T14:58Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim
Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff (Q2b): none; this task changes no tracked file. It writes only evidence files under .dev/tasks/to-do/TASK-WF-slice4OfIssue769-20261203-145317/artifacts/ (untracked new files, shown in full below or named for reading).
Package-relative paths: "./artifacts/<file>" in the task text means ".dev/tasks/to-do/TASK-WF-slice4OfIssue769-20261203-145317/artifacts/<file>" in the repository.
git diff against the start snapshot for tracked files (empty means no tracked file changed):
(end of tracked diff)

New evidence files:
4344 .dev/tasks/to-do/TASK-WF-slice4OfIssue769-20261203-145317/artifacts/live-check.md
4096 .
4096 ..
2245 homeA-pane.txt
194057 homeA-transcript.jsonl
2244 homeB-pane.txt
194158 homeB-transcript.jsonl

--- ./artifacts/live-check.md (full)
     1	# Real-file enableArtifact live check (Task 4)
     2	
     3	Date: 2026-12-03. Claude Code: 2.1.335. Model used: the Sonnet slot of the gateway (`ANTHROPIC_DEFAULT_SONNET_MODEL`, shown on screen as `claude-gw-tier1b[1m]`; both transcripts record `claude-sonnet-5-5`). Never the Opus slot (`claude-gw-tier1a[1m]`).
     4	
     5	## Setup
     6	- Two disposable homes under a new temporary directory outside the repository, never the real home. `homeA/.claude/settings.json` first held only `{"model": <the Sonnet slot value>}`, then `superclaude.cli.install_user_setup.apply_settings_defaults(home=homeA)` ran against it (the installer's own settings step, so the keys were written into a real `settings.json` read from the user file, not through `--settings`). The installer added 26 keys and kept the model, so no Opus default was added.
     7	- Keys in homeA's settings file (names): agentPushNotifEnabled, alwaysThinkingEnabled, effortLevel, enableArtifact, enabledPlugins, env, extraKnownMarketplaces, model, modelSettings, outputStyle, skillListingBudgetFraction, skipDangerousModePermissionPrompt, teammateMode, verbose.
     8	- Keys in homeB's settings file (names): the same list without enableArtifact and skillListingBudgetFraction (made from homeA's file with `jq`).
     9	- First-run files seeded in each home: `.claude.json` with onboarding marked complete, a theme, and the working directory trusted.
    10	- Each session ran in `tmux` on its own socket (`tmux -L ic769`) through a wrapper that cleared the environment and passed only PATH, HOME, TERM, the gateway variables `ANTHROPIC_BASE_URL` and `ANTHROPIC_AUTH_TOKEN` (inherited, never written on a command line or into a file) and the three model-slot names. Headless `claude -p` was not used.
    11	- Prompt sent to both sessions, exactly as the task quotes it: "List the names of every tool you can call whose name starts with Artifact. If there is none, answer exactly NONE." The end of each answer was detected from the screen's "done" line, not from any added text.
    12	
    13	## Answers
    14	- homeA (both keys present): `NONE` (`./artifacts/live/homeA-pane.txt`).
    15	- homeB (keys absent): `NONE` (`./artifacts/live/homeB-pane.txt`).
    16	- First assistant message usage from the transcripts: homeA input 2, cache creation 10,403, cache read 13,275; homeB input 2, cache creation 9,991, cache read 13,687. Both total 23,680 prompt tokens, so the two sessions sent the same tools and prompt. These numbers are supporting only (homeA also has the smaller skills-list cap, which makes no difference with so few skills).
    17	- Neither transcript's tool list or prompt snapshot names an Artifact tool. A first run of this check had an extra sentence in the prompt (a marker line); the task review flagged that, and this run replaced it with the exact prompt (same answers, so nothing in the result changed).
    18	
    19	## Why the control shows no tools
    20	The Claude Code documentation (https://code.claude.com/docs/en/artifacts, Availability) says a session needs a claude.ai account login for the Artifact tool and that "sessions using an API key, gateway token, or cloud-provider credential cannot publish". These sessions authenticate through the gateway token, so the tools are unavailable in both homes whatever `enableArtifact` says. A claude.ai login would have to be copied into a disposable home to get a working control; that was not done, because the home would hold a copy of the real OAuth credentials and a token refresh there could invalidate the real login.
    21	
    22	FAILED below means the pass condition (the control shows all three tools) was not met. It does not show that `enableArtifact: false` fails to remove the tools; this check could not observe that effect. The issue 769 pilot (`--settings`, claude.ai login) did observe it, and the real-file case still needs one run in a session that has a claude.ai login.
    23	
    24	## Cleanup
    25	- `tmux -L ic769 ls` after `kill-server` printed: `no server running on /tmp/tmux-1000/ic769`.
    26	- The temporary directory was removed (`temp dir removed`).
    27	- sha256 of the real `~/.claude/settings.json` before and after: `real settings.json sha256 unchanged` (4179d839ac3ed86bee682201bdfc0f9a1abd29ab2da7fb281621f3f735a57fc9).
    28	- Occurrences of the value of `ANTHROPIC_AUTH_TOKEN` in the four saved files under `./artifacts/live/`, counted with `grep -c -F -f` against a process substitution and never printed: 0.
    29	
    30	LIVE CHECK: FAILED

--- ./artifacts/live/homeA-pane.txt (full)
     1	claude: ccsession-orca not found, starting claude without session naming
     2	 ▐▛███▛█   Claude Code v2.1.335
     3	▝▜██████▀  claude-gw-tier1b[1m] with high effort · API Usage Billing
     4	 ▝▝   ▝▝   /tmp/ic769-live.unIzzfoV/work
     5	
     6	⚠ 2 MCP servers need authentication · run /mcp
     7	
     8	▎ Auto mode is now Claude Code's default permission mode.
     9	▎ Auto mode lets Claude handle permission prompts automatically. Claude checks each tool call for risky actions and prompt injection before executing, runs the ones it assesses as lower-risk, and
    10	▎ blocks the rest.
    11	▎ https://code.claude.com/docs/en/permission-modes
    12	
    13	❯ List the names of every tool you can call whose name starts with Artifact. If there is none, answer exactly NONE.
    14	
    15	● NONE
    16	
    17	✻ Churned for 0s · done 3:40 PM
    18	
    19	────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
    20	❯ 
    21	────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
    22	  ⏵⏵ auto mode on (shift+tab to cycle)                                                                                                                                                    23685 tokens
    23	
    24	
    25	
    26	
    27	
    28	
    29	
    30	
    31	
    32	
    33	
    34	
    35	
    36	
    37	
    38	
    39	
    40	
    41	
    42	
    43	
    44	
    45	
    46	
    47	
    48	
    49	
    50	

--- ./artifacts/live/homeB-pane.txt (full)
     1	claude: ccsession-orca not found, starting claude without session naming
     2	 ▐▛███▛█   Claude Code v2.1.335
     3	▝▜██████▀  claude-gw-tier1b[1m] with high effort · API Usage Billing
     4	 ▝▝   ▝▝   /tmp/ic769-live.unIzzfoV/work
     5	
     6	⚠ 2 MCP servers need authentication · run /mcp
     7	
     8	▎ Auto mode is now Claude Code's default permission mode.
     9	▎ Auto mode lets Claude handle permission prompts automatically. Claude checks each tool call for risky actions and prompt injection before executing, runs the ones it assesses as lower-risk, and
    10	▎ blocks the rest.
    11	▎ https://code.claude.com/docs/en/permission-modes
    12	
    13	❯ List the names of every tool you can call whose name starts with Artifact. If there is none, answer exactly NONE.
    14	
    15	● NONE
    16	
    17	✻ Brewed for 0s · done 3:41 PM
    18	
    19	────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
    20	❯ 
    21	────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
    22	  ⏵⏵ auto mode on (shift+tab to cycle)                                                                                                                                                    23685 tokens
    23	
    24	
    25	
    26	
    27	
    28	
    29	
    30	
    31	
    32	
    33	
    34	
    35	
    36	
    37	
    38	
    39	
    40	
    41	
    42	
    43	
    44	
    45	
    46	
    47	
    48	
    49	
    50	

--- transcripts: first assistant message of each (jq)
homeA:
{"model":"claude-sonnet-5-5","text":["NONE"],"usage":{"input_tokens":2,"cache_creation_input_tokens":10403,"cache_read_input_tokens":13275}}
homeB:
{"model":"claude-sonnet-5-5","text":["NONE"],"usage":{"input_tokens":2,"cache_creation_input_tokens":9991,"cache_read_input_tokens":13687}}

--- cleanup state now
no server running on /tmp/tmux-1000/ic769
ls: cannot access '/tmp/ic769-live.*': No such file or directory
real settings.json sha256 before/after (second run):
      2 4179d839ac3ed86bee682201bdfc0f9a1abd29ab2da7fb281621f3f735a57fc9
Delta diff from the previous reviewed tree (empty on the first review): 
 .../artifacts/live-check.md                        | 10 ++--
 .../artifacts/live/homeA-pane.txt                  | 12 ++---
 .../artifacts/live/homeA-transcript.jsonl          | 59 +++++++++++----------
 .../artifacts/live/homeB-pane.txt                  | 12 ++---
 .../artifacts/live/homeB-transcript.jsonl          | 60 +++++++++++-----------
 .../artifacts/retries/T4/probe-1-1.md              | 25 +++++++++
 .../artifacts/retries/T4/review-1.md               |  5 ++
 7 files changed, 106 insertions(+), 77 deletions(-)

diff --git a/.dev/tasks/to-do/TASK-WF-slice4OfIssue769-20261203-145317/artifacts/live-check.md b/.dev/tasks/to-do/TASK-WF-slice4OfIssue769-20261203-145317/artifacts/live-check.md
index ed807f54b..5fa187df8 100644
--- a/.dev/tasks/to-do/TASK-WF-slice4OfIssue769-20261203-145317/artifacts/live-check.md
+++ b/.dev/tasks/to-do/TASK-WF-slice4OfIssue769-20261203-145317/artifacts/live-check.md
@@ -8,13 +8,13 @@ Date: 2026-12-03. Claude Code: 2.1.335. Model used: the Sonnet slot of the gatew
 - Keys in homeB's settings file (names): the same list without enableArtifact and skillListingBudgetFraction (made from homeA's file with `jq`).
 - First-run files seeded in each home: `.claude.json` with onboarding marked complete, a theme, and the working directory trusted.
 - Each session ran in `tmux` on its own socket (`tmux -L ic769`) through a wrapper that cleared the environment and passed only PATH, HOME, TERM, the gateway variables `ANTHROPIC_BASE_URL` and `ANTHROPIC_AUTH_TOKEN` (inherited, never written on a command line or into a file) and the three model-slot names. Headless `claude -p` was not used.
-- Prompt sent to both sessions: "List the names of every tool you can call whose name starts with Artifact. If there is none, answer exactly NONE. Then finish with a line made by joining the word END and the number 77 with a hyphen."
+- Prompt sent to both sessions, exactly as the task quotes it: "List the names of every tool you can call whose name starts with Artifact. If there is none, answer exactly NONE." The end of each answer was detected from the screen's "done" line, not from any added text.
 
 ## Answers
-- homeA (both keys present): `NONE` then `END-77` (`./artifacts/live/homeA-pane.txt`).
-- homeB (keys absent): `NONE` then `END-77` (`./artifacts/live/homeB-pane.txt`).
-- First assistant message usage from the transcripts: homeA input 2, cache creation 23,708, cache read 0; homeB input 2, cache creation 9,994, cache read 13,714. Both total 23,710 prompt tokens, so the two sessions sent the same tools and prompt. These numbers are supporting only (homeA also has the smaller skills-list cap, which makes no difference with so few skills).
-- Neither transcript's tool list or prompt snapshot names an Artifact tool.
+- homeA (both keys present): `NONE` (`./artifacts/live/homeA-pane.txt`).
+- homeB (keys absent): `NONE` (`./artifacts/live/homeB-pane.txt`).
+- First assistant message usage from the transcripts: homeA input 2, cache creation 10,403, cache read 13,275; homeB input 2, cache creation 9,991, cache read 13,687. Both total 23,680 prompt tokens, so the two sessions sent the same tools and prompt. These numbers are supporting only (homeA also has the smaller skills-list cap, which makes no difference with so few skills).
+- Neither transcript's tool list or prompt snapshot names an Artifact tool. A first run of this check had an extra sentence in the prompt (a marker line); the task review flagged that, and this run replaced it with the exact prompt (same answers, so nothing in the result changed).
 
 ## Why the control shows no tools
 The Claude Code documentation (https://code.claude.com/docs/en/artifacts, Availability) says a session needs a claude.ai account login for the Artifact tool and that "sessions using an API key, gateway token, or cloud-provider credential cannot publish". These sessions authenticate through the gateway token, so the tools are unavailable in both homes whatever `enableArtifact` says. A claude.ai login would have to be copied into a disposable home to get a working control; that was not done, because the home would hold a copy of the real OAuth credentials and a token refresh there could invalidate the real login.
Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B4 ac=T4.AC1 at=.dev/tasks/to-do/TASK-WF-slice4OfIssue769-20261203-145317/artifacts/live-check.md:11 anchor="send one prompt: \"List the names of every tool you can call whose name starts with Artifact. If there is none, answer exactly NONE.\"" chk=n,n,n,y family=prompt-text fix=rerun both sessions with exactly the prompt the task quotes and record it unchanged covers="send one prompt" first=A1 origin=new: the prompt sent and recorded has an extra sentence ("Then finish with a line made by joining the word END and the number 77 with a hyphen.") that the task's quoted prompt does not have; the answers are NONE either way
Saved-probe re-check hit locations (may be empty): 
no hits (the saved probe's command printed nothing for the live-check evidence files and both pane captures and both transcript copies)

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
