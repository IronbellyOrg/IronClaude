**Priority:** High

## In plain words

Background: The scan script of `/sc:crash-recovery` runs commands hidden in its `--since` argument and has four more medium defects; the installer of `ccsession-tag` rewrites `~/.claude/settings.json` in place with one fixed backup name. Three audits of the code base found this; they changed no source file.

What each answer does: No answer needed. A worker can plan and do this work from the steps below.

Risks: if nothing is done, this stays true: the crash-recovery scan evaluates its `--since` value as shell arithmetic, which runs commands placed in it; the value can come from request text. If the work is done carelessly, a file that is removed or moved while something still names it breaks tests or an install, so every removal starts with a reference search.

Follow-up of issue 1703 (cleanup audit). It is one of the work areas of the consolidated report of the three audits: [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md).

## [HUMAN]

**TL;DR.** The scan script of `/sc:crash-recovery` runs commands hidden in its `--since` argument and has four more medium defects; the installer of `ccsession-tag` rewrites `~/.claude/settings.json` in place with one fixed backup name. **Nobody is asked to decide anything: a worker is asked to plan and fix the findings listed at the end**. Nothing is built or changed yet: the findings come from three audits that changed no source file.

**Priority.** High: the crash-recovery scan evaluates its `--since` value as shell arithmetic, which runs commands placed in it; the value can come from request text.

**Decisions: 0 open.** N/A: no open decision

*Written 2026-12-25 by an AI agent (Claude Fable 5.2) from the consolidated report of the three audits.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-25, between 02:00 and 05:00 UTC, on a tree whose source files equal `origin/integration` at commit 46dd933c7), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: `--since` accepts only digits followed by `h` or `d`.
- G2: Each medium finding is fixed with a test.
- N1: Do not change how ccsession names sessions.

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours). The full list of findings is at the end of this issue, under "Findings".

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh:13-16` stores the value unchecked and lines 16, 60 and 126 use it in `$(( ... ))`. | VERIFIED | `sed -n '11,19p;60p;126p' src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh` |

## What was tried

- **Tried and wrong.** N/A: nothing tried. The three audits only read the code.
- **Rejected.** One issue for all findings of the three audits: rejected, because 1,530 statements do not fit one plan or one pull request (see the consolidated report, section "Work areas").
- **Proposed.** Work through the findings of this one area in one plan and one pull request. Size: small to medium: 18 code review findings (1 high, 6 medium) in two skills; about 1 day. Drawback: most statements below grade high were not re-read for the consolidated report, so each must be read in the real file before it is fixed, and some will turn out not to be defects. Rollback: revert the pull request; nothing is changed yet. Effort: N/A: not known: no estimate was run.
- **Steps (the fix approach; a proposal until the owner answers).**
  - Step 1: Validate `--since` with a digits-only pattern before any arithmetic; add a test with the value `a[$(touch /tmp/x)]h` that asserts nothing runs.
  - Step 2: Fix `bootstrap_scan.sh:31, 60, 73, 78` (folder name rule, unreadable folder, worktree detection, JSON built by pasting text).
  - Step 3: Fix `ccsession-tag/install.sh:165` and `session_keep.py:416`.
  - Step 4: Fix the low findings; run `make sync-dev`.

## Test plan

- Run before and after the change: `uv run pytest tests/skills -q -k 'crash or ccsession or session_keep'`.
- Run before and after the change: `make sync-dev && make verify-sync`.
- Each fixed finding of grade high or medium gets one test that fails without the fix. Low and nit findings that only change wording need no new test.
- Before a file is removed, moved or merged: run `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, update every hit in the same change, then run the commands above again.
- After edits under `src/superclaude/{skills,agents,commands,hooks,templates}`: `make sync-dev && make verify-sync`.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `src/superclaude/skills/sc-crash-recovery/**`, `src/superclaude/skills/ccsession-tag/**`, the tests that load these scripts; keep the diff under 1,500 changed lines (deleted files not counted), or split it and say so in the pull request.
- [areas/17-skills-session.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/17-skills-session.md): every statement of this area in full, with evidence. Read only; do not edit the report.
- [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md): the consolidated report, with what was re-read and where the audits disagree.
- Related issues and pull requests: #1703 (the cleanup audit this follows up). #1399 and #1264 open (session resume and stuck sessions).

## Done when

- [ ] Every statement in the Findings list has one outcome in the pull request description: fixed (with the commit), not a defect (with the line that shows it), or moved to a named follow-up issue. Check: one line per C-number in `gh pr view <number> --repo IronbellyOrg/IronClaude --json body`.
- [ ] Each fixed finding of grade high or medium has a test that fails without the fix and passes with it: `uv run pytest tests/skills -q -k 'crash or ccsession or session_keep'`.
- [ ] For each file that is removed, moved or merged, the pull request shows the reference search made before the change (`git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`), every hit is updated, and the tests pass afterwards. Removing, moving or merging a file is never a result by itself.
- [ ] A test runs `bootstrap_scan.sh <dir> --since 'a[$(touch MARK)]h'` in a temporary folder and asserts the file `MARK` does not exist afterwards.
- [ ] Tests, lint and sync pass: `uv run pytest tests/skills -q -k 'crash or ccsession or session_keep'`, `make sync-dev && make verify-sync`, `make lint`, `make sync-dev && make verify-sync`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` (the owner's order of 2026-12-25 for these sub-issues was "claiming each of them with full pipeline and the submit flag"), and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built: three audits listed these findings and changed no source file. There is no open decision, so your first output is the plan for the steps above (`/sc:workflow`), then the work itself. Do not redo the audits; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `git fetch origin integration && git log -1 --format=%h origin/integration`: the audits read commit 46dd933c7. If the branch has moved on, find each line by its text, not its number.
2. `sed -n '11,19p;60p;126p' src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh`: must still show fact F1.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Do not fix findings of another work area, even in a file you already have open: Do not change how ccsession names sessions.
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** The command execution was not run for this report (the code review says it confirmed it with a snippet); the medium and low findings.

## Findings

18 statements about 8 files or subjects (audit 1, the cleanup audit of 2026-12-23: 0; audit 2, the code review of 2026-12-25: 18; audit 3, the three-pass cleanup audit of 2026-12-25: 0). The lines below are shortened. The full text of each statement, with the quoted evidence, the cause and the proposed fix, is in [areas/17-skills-session.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/17-skills-session.md); find a statement there by its C-number.

Tags: VERIFIED = re-read in the real file for the consolidated report on 2026-12-25. UNVERIFIED = a high finding or a delete, move or merge recommendation that could not be confirmed. NOT RE-READ = taken from the audit as written; read the line before you rely on it.

- `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh` (strongest grade: high; only audit 2 names this file)
  - C-0697 · audit 2 · high · `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh:15` · The --since value of the crash-recovery scan is evaluated as shell arithmetic, which runs commands placed in it Evidence: `*h) SINCE_HOURS="${RAW%h}" ;;` [VERIFIED]
  - C-0715 · audit 2 · medium · `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh:31` · The session log folder name is built with a different rule from the one Claude Code uses Evidence: `ENCODED_CWD="-$(echo "$ABS_PROJECT" | sed 's|^/||; s|/|-|g')"` [NOT RE-READ]
  - C-0716 · audit 2 · medium · `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh:60` · The scan exits with no output when find meets one unreadable folder Evidence: `find . -type f -name "$pattern" -mmin "-$(( SINCE_HOURS * 60 ))" 2>/dev/null \` [NOT RE-READ]
  - C-0717 · audit 2 · medium · `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh:73` · A git worktree or a subfolder of a repository is reported as not a repository Evidence: `if [[ -d "$ABS_PROJECT/.git" ]]; then` [NOT RE-READ]
  - C-0718 · audit 2 · medium · `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh:78` · The scan builds its JSON by pasting text, so a backslash or control character in a commit subject or path gives invalid JSON Evidence: `last_commit=$(git -C "$ABS_PROJECT" log -1 --format='%ci %h %s' 2>/dev/null | head -1)` [NOT RE-READ]
- `src/superclaude/skills/ccsession-tag/install.sh` (strongest grade: medium; only audit 2 names this file)
  - C-0710 · audit 2 · medium · `src/superclaude/skills/ccsession-tag/install.sh:165` · Installer rewrites ~/.claude/settings.json in place with one fixed backup name Evidence: `with open(settings_path, "w") as f:` [NOT RE-READ]
- `src/superclaude/skills/ccsession-tag/session_keep.py` (strongest grade: medium; only audit 2 names this file)
  - C-0711 · audit 2 · medium · `src/superclaude/skills/ccsession-tag/session_keep.py:416` · Prune calls a saved name stale when its conversation lives in a symlinked project folder, which ccsession itself still opens Evidence: `or folder.is_symlink()` [NOT RE-READ]
  - C-0785 · audit 2 · low · `src/superclaude/skills/ccsession-tag/session_keep.py:1215` · The 'Deleted N agent sessions (size)' line reports the size of everything planned, not of what was deleted Evidence: `human_size(result.total_size),` [NOT RE-READ]
- `src/superclaude/skills/ccsession-tag/hooks/session-start.sh` (strongest grade: low; only audit 2 names this file)
  - C-0777 · audit 2 · low · `src/superclaude/skills/ccsession-tag/hooks/session-start.sh:30` · Session id is written to the env file without export Evidence: `echo "CLAUDE_SESSION_ID=$SESSION_ID" >> "$CLAUDE_ENV_FILE" 2>/dev/null || true` [NOT RE-READ]
- `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` (strongest grade: low; only audit 2 names this file)
  - C-0778 · audit 2 · low · `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:412` · Any 404 with not_found_error parks the model for an hour, on every POST path, not only on a message request Evidence: `(404, ("not_found_error",), "retired model"),` [NOT RE-READ]
  - C-0779 · audit 2 · low · `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:684` · A non-numeric or negative Content-Length is not handled Evidence: `length = int(self.headers.get("Content-Length", 0) or 0)` [NOT RE-READ]
  - C-0780 · audit 2 · low · `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:782` · The audit log write (file open plus a cross-process lock) runs while the routing lock is held Evidence: `audit(f"map refreshed: {len(alias_to_real)} aliases")` [NOT RE-READ]
  - C-0781 · audit 2 · low · `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:793` · The model list handler catches only an HTTP error, so an unreachable gateway drops the connection with no reply Evidence: `except urllib.error.HTTPError as e:` [NOT RE-READ]
  - C-0782 · audit 2 · low · `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:1176` · The 'port already in use' message tests the macOS error number, so on Linux the shim ends with a traceback Evidence: `if e.errno == 48: # EADDRINUSE` [NOT RE-READ]
- `src/superclaude/skills/ccsession-tag/models.py` (strongest grade: low; only audit 2 names this file)
  - C-0783 · audit 2 · low · `src/superclaude/skills/ccsession-tag/models.py:162` · The model data validator raises instead of answering when aliases is null or a number Evidence: `names = [name] + list(p.get("aliases", []))` [NOT RE-READ]
  - C-0784 · audit 2 · low · `src/superclaude/skills/ccsession-tag/models.py:1052` · refresh is documented as 'never fails' but a non-numeric --wait value ends it with a traceback Evidence: `wait = float(argv[3]) if len(argv) > 3 and argv[2] == "--wait" else 2.0` [NOT RE-READ]
- `src/superclaude/skills/sc-crash-recovery/SKILL.md` (strongest grade: low; only audit 2 names this file)
  - C-0941 · audit 2 · low · `src/superclaude/skills/sc-crash-recovery/SKILL.md:25` · Crash recovery hard-codes one user's folder layout for the fleet sweep and its tool permission Evidence: `- '--all': sweep every project under '~/workspace/'. Default is current cwd only.` [NOT RE-READ]
- `src/superclaude/skills/sc-crash-recovery/scripts/parse_session_log.py` (strongest grade: low; only audit 2 names this file)
  - C-0790 · audit 2 · low · `src/superclaude/skills/sc-crash-recovery/scripts/parse_session_log.py:95` · --turns 0 returns every turn instead of none, and a null message field ends the parser with a traceback Evidence: `last = turns[-args.turns :]` [NOT RE-READ]

## [/AGENT]

<!-- issue-template: standard -->
