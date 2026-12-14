# Codebase context (quality_tier: fallback_1, native Read/Grep; read 2026-11-24)

## Gate and its call sites
- `launch.py:48` `GOVERNED_LEVELS_ALLOWED = False`; docstring says only a reviewed commit that also un-skips the observations flips it.
- `cycle.py:1031-1036`: gate sits in `_examine` before `_launch`; skip reason `level_gated` when the examined item's pipeline is not None/"None".
- `cycle.py:1143-1153`: `_launch` re-reads the item (`_revalidate`) and builds the prompt from the re-read item; `_revalidate` (1100-1104) fails `revalidation_failed` if Status/Pipeline differ from the examined ones. The gate is NOT repeated where the prompt is built (`launch.build_claim_prompt`, `launch.py:112-133`), so it is a single check.
- `first_run.py:163-169` prints `ship_gate: open|closed`; `audit.py:84` maps `level_gated` to ("skip", 0).
- Tests that pin it: `tests/issue_watch/test_cycle.py:2792-2827` (parametrized Worktree/Full/Full Submit end level_gated; dry run reports no would_launch), `:2861-2872` (monkeypatches the constant True), `tests/issue_watch/test_first_run.py:305,326-329`, `test_audit.py:84,148`.

## Coupling test
`tests/hooks/test_launch_level_observations.py:79-110`: `_PENDING` = OB-H1 items 1..9, OB-H2, OB-H3, OB-CTX; `_GATE_ITEMS` = OB-H1 item 1, item 5, OB-H2, OB-H3; `_gate_may_be_open(gate: bool, pending)`; every item is `pytest.skip`. One boolean, no per-level notion.

## Observation gates in the design
- `docs/designs/sc-issue-launch-level-hook.md:202` (section 7 item 4): item 1 (parent `session_id` in subagent payloads) before `full` or `--submit`; item 5 (self-started turns wrapped) before any level. `claim.md:136` and `issue-watcher-status-pipelines.md:104` take the stricter reading: item 1, OB-H2, OB-H3 before any governed claim.
- OB-H3 (design section 11): each level on a test issue: W stops and unlocks; F logs git commands; FS runs one authorized `/sc:pr-submit --monitor 3` cycle. Section 19.5: L2 observation on a disposable local bare remote.
- Section 19.8 "Pending, none run": OB-H1 items 1-9, OB-H2, OB-H3, OB-CTX, B-CTX.

## What the guard enforces (read `~/.claude/hooks/launch-level-guard.sh`, version 2)
- Grid (design section 4, script lines 802-823): at W/WA/F: COMMIT, PUSH, SUBMIT, SKILL blocked; at all levels incl. FS: PUSHFORM, PROTECTED (main/master), MERGE, GHWRITE, ISSUE (gh issue/label/project writes), UNKNOWN, MCP, ESCAPE (orca, claude -p, ccsession, tmux, SendMessage, /sc:issue), TAMPER (`.claude/state`, settings, hooks, `.config/superclaude`, `.git/config`), BIG.
- `issue-pipeline complete|release-worker|adopt-*|record-*` refused as TAMPER (best effort, script lines 455).
- Edit/Write/NotebookEdit: tamper-path check only (script lines 743-751); source edits not gated (design O-8 default "no").
- Identity loss (missing/invalid session id, no jq) fails OPEN for ungoverned callers (design section 3); a subagent whose payload lacks the parent session id would be ordinary (U1, OB-H1 item 1).
- Registered in `~/.claude/settings.json` lines 84 and 218 (guard) and 228 (job identity) (grep result; effective-config check is OB-H2).

## L2 pre-push (read `~/.claude/hooks/launch-level-pre-push.sh`)
Refuses governed or unknown-actor pushes to refs/heads/main|master only; ordinary pushes exit 0 unread. Selector `launch-job-identity.sh` binds each governed Bash job (rewrites the command, UV, Linux). Limits LIM-1..20 in design 19.3 (Monitor, setsid, killed supervisor, --no-verify partly covered).

## Claim side
- `orca_worktree.py`: IR-4 preflight refuses a governed launch (W-ENFORCEMENT-ABSENT) when jq, uv, the guard, its effective registrations or the job identity are missing (claim process view only); IR-7 L2-absent is a warning only (`IR7_REFUSE = False`, line 859, stays off until the #442 observations and an owner approval).
- `templates/launch-prompt.md`: all levels: no merge, no push to main, no issue/label/Project write, report only through `.dev/issues/<N>/result.md` (three lines). Worktree: no `/sc:implement`, `/task`, commit, push, `/sc:pr-submit` until a person types the implement prompt. Full: no commit, no push, no PR, nothing staged, finish with `git status --short`. Submit block (commit, push, `/sc:pr-submit`) is Full Submit only.
- The launched prompt text is pinned by `PROMPT_PATTERN` (`launch.py:33-37`).

## Doc drift found
`docs/designs/issue-watcher-status-pipelines.md:19` says Full = "worktree plus one local commit of the report on the issue branch". The guard blocks COMMIT at F (script line 808) and `launch-prompt.md:28` says make no commit. The guard and template agree; the status table is wrong. UNVERIFIED which the owner intended; the guard and template are the shipped behavior.

## Not verified
Real behavior of any governed session (every OB item is skipped); whether `~/.claude/settings.json` registrations are the effective ones for a launched agent (OB-H2); any run of the live claim at worktree/full.
