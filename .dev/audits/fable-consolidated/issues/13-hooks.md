**Priority:** High

## In plain words

Background: The hook scripts check for the program name `orca` only, while the product's default name is `orca-ide`; four more medium defects weaken the same guard, one reminder hook prints where the model cannot see it, and one hook script lives outside the hooks folder. Three audits of the code base found this; they changed no source file.

What each answer does: No answer needed. A worker can plan and do this work from the steps below.

Risks: if nothing is done, this stays true: the launch-level guard, a safety gate, does not recognise the Orca program under its default name `orca-ide`, so a governed session can pass it. If the work is done carelessly, a file that is removed or moved while something still names it breaks tests or an install, so every removal starts with a reference search.

Follow-up of issue 1703 (cleanup audit). It is one of the work areas of the consolidated report of the three audits: [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md).

## [HUMAN]

**TL;DR.** The hook scripts check for the program name `orca` only, while the product's default name is `orca-ide`; four more medium defects weaken the same guard, one reminder hook prints where the model cannot see it, and one hook script lives outside the hooks folder. **Nobody is asked to decide anything: a worker is asked to plan and fix the findings listed at the end**. Nothing is built or changed yet: the findings come from three audits that changed no source file.

**Priority.** High: the launch-level guard, a safety gate, does not recognise the Orca program under its default name `orca-ide`, so a governed session can pass it.

**Decisions: 0 open.** N/A: no open decision

*Written 2026-12-25 by an AI agent (Claude Fable 5.2) from the consolidated report of the three audits.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-25, between 02:00 and 05:00 UTC, on a tree whose source files equal `origin/integration` at commit 46dd933c7), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: Both guards treat `orca-ide` exactly as `orca`.
- G2: Each medium finding in the list is fixed with a test.
- N1: Do not change the plugin copies of the hook scripts (the plugin sub-issue decides them).
- N2: Do not loosen any guard.

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours). The full list of findings is at the end of this issue, under "Findings".

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | `src/superclaude/hooks/scripts/launch-level-guard.sh:600` matches `orca` only and the file never names `orca-ide`. | VERIFIED | `grep -n -c 'orca-ide' src/superclaude/hooks/scripts/launch-level-guard.sh; sed -n '600p' src/superclaude/hooks/scripts/launch-level-guard.sh` |
| F2 | `src/superclaude/cli/sweep/probes.py:68` makes `orca-ide` the default program. | VERIFIED | `sed -n '68p' src/superclaude/cli/sweep/probes.py` |
| F3 | 15 files name `session-init.sh`. | VERIFIED | `git grep -l -F 'session-init.sh' -- . ':!.dev' ':!.claude-audit' ':!docs/testing' \| wc -l` |

## What was tried

- **Tried and wrong.** N/A: nothing tried. The three audits only read the code.
- **Rejected.** One issue for all findings of the three audits: rejected, because 1,530 statements do not fit one plan or one pull request (see the consolidated report, section "Work areas").
- **Proposed.** Work through the findings of this one area in one plan and one pull request. Size: medium: 22 code review findings (1 high, 7 medium) and 8 cleanup items; about 2 days. Drawback: most statements below grade high were not re-read for the consolidated report, so each must be read in the real file before it is fixed, and some will turn out not to be defects. Rollback: revert the pull request; nothing is changed yet. Effort: N/A: not known: no estimate was run.
- **Steps (the fix approach; a proposal until the owner answers).**
  - Step 1: Make `launch-level-guard.sh:600, 645` and `require-orca-worktree-agent.sh:145` match `orca-ide` too; add cases to `tests/hooks/`.
  - Step 2: Fix the three other guard findings (`launch-level-guard.sh:797, 861, 931`), `freshness-user-prompt.sh:156`, `sc-recommend-phase0.sh:12` and `src/superclaude/scripts/ic:128`.
  - Step 3: Move `src/superclaude/scripts/session-init.sh` into `src/superclaude/hooks/scripts/` only after updating all 15 files that name it, then remove the three special cases.
  - Step 4: Replace one machine's project list in `src/superclaude/hooks/auggie-projects.txt.example`; add an equality test for the scanner shared by `require-orca-worktree-agent.sh` and `block-bare-python.sh`.
  - Step 5: Fix the low findings; run `make sync-dev`.

## Test plan

- Run before and after the change: `uv run pytest tests/hooks tests/run_ledger tests/cli/test_install_hooks.py -q`.
- Run before and after the change: `make sync-dev && make verify-sync`.
- Each fixed finding of grade high or medium gets one test that fails without the fix. Low and nit findings that only change wording need no new test.
- Before a file is removed, moved or merged: run `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, update every hit in the same change, then run the commands above again.
- After edits under `src/superclaude/{skills,agents,commands,hooks,templates}`: `make sync-dev && make verify-sync`.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `src/superclaude/hooks/**`, `src/superclaude/scripts/**`, `src/superclaude/cli/install_hooks.py` (the three special cases only), `Makefile` (lines 160-161 only), `tests/hooks/**`, `tests/run_ledger/**`, `tests/cli/test_install_hooks.py`, and the documents that name `session-init.sh`; keep the diff under 1,500 changed lines (deleted files not counted), or split it and say so in the pull request.
- [areas/13-hooks.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/13-hooks.md): every statement of this area in full, with evidence. Read only; do not edit the report.
- [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md): the consolidated report, with what was re-read and where the audits disagree.
- Related issues and pull requests: #1703 (the cleanup audit this follows up). #678 open (launch-level guard, bare `claude`); #1150 open (guardrail design); release test rows #1515 to #1517.

## Done when

- [ ] Every statement in the Findings list has one outcome in the pull request description: fixed (with the commit), not a defect (with the line that shows it), or moved to a named follow-up issue. Check: one line per C-number in `gh pr view <number> --repo IronbellyOrg/IronClaude --json body`.
- [ ] Each fixed finding of grade high or medium has a test that fails without the fix and passes with it: `uv run pytest tests/hooks tests/run_ledger tests/cli/test_install_hooks.py -q`.
- [ ] For each file that is removed, moved or merged, the pull request shows the reference search made before the change (`git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`), every hit is updated, and the tests pass afterwards. Removing, moving or merging a file is never a result by itself.
- [ ] A test runs the launch-level guard with `orca-ide worktree create --agent claude --prompt x` in a governed session and gets the same verdict as with `orca`.
- [ ] Tests, lint and sync pass: `uv run pytest tests/hooks tests/run_ledger tests/cli/test_install_hooks.py -q`, `make sync-dev && make verify-sync`, `make lint`, `make sync-dev && make verify-sync`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` (the owner's order of 2026-12-25 for these sub-issues was "claiming each of them with full pipeline and the submit flag"), and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built: three audits listed these findings and changed no source file. There is no open decision, so your first output is the plan for the steps above (`/sc:workflow`), then the work itself. Do not redo the audits; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `git fetch origin integration && git log -1 --format=%h origin/integration`: the audits read commit 46dd933c7. If the branch has moved on, find each line by its text, not its number.
2. `grep -n -c 'orca-ide' src/superclaude/hooks/scripts/launch-level-guard.sh; sed -n '600p' src/superclaude/hooks/scripts/launch-level-guard.sh`: must still show fact F1.
3. `sed -n '68p' src/superclaude/cli/sweep/probes.py`: must still show fact F2.
4. `git grep -l -F 'session-init.sh' -- . ':!.dev' ':!.claude-audit' ':!docs/testing' | wc -l`: must still show fact F3.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Do not fix findings of another work area, even in a file you already have open: Do not change the plugin copies of the hook scripts (the plugin sub-issue decides them). Do not loosen any guard.
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** The medium and low findings; how Claude Code treats plain text from a PreToolUse hook.

## Findings

39 statements about 19 files or subjects (audit 1, the cleanup audit of 2026-12-23: 5; audit 2, the code review of 2026-12-25: 26; audit 3, the three-pass cleanup audit of 2026-12-25: 8). The lines below are shortened. The full text of each statement, with the quoted evidence, the cause and the proposed fix, is in [areas/13-hooks.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/13-hooks.md); find a statement there by its C-number.

Tags: VERIFIED = re-read in the real file for the consolidated report on 2026-12-25. UNVERIFIED = a high finding or a delete, move or merge recommendation that could not be confirmed. NOT RE-READ = taken from the audit as written; read the line before you rely on it.

- `src/superclaude/hooks/scripts/launch-level-guard.sh` (strongest grade: high; only audit 2 names this file)
  - C-0696 · audit 2 · high · `src/superclaude/hooks/scripts/launch-level-guard.sh:600` · Launch-level guard only recognises the Orca program as orca, not as orca-ide Evidence: `orca)` [VERIFIED]
  - C-0699 · audit 2 · medium · `src/superclaude/hooks/scripts/launch-level-guard.sh:797` · Unknown gh subcommands pass when gh is not the first word of the segment Evidence: `*) [ "$LL_CP" != "$i" ] || LL_CLASSES+='UNKNOWN ' ;;` [NOT RE-READ]
  - C-0700 · audit 2 · medium · `src/superclaude/hooks/scripts/launch-level-guard.sh:861` · Any word named gh in a command segment switches off the GitHub API and merge-URL check for that segment Evidence: `[ "$LL_SGH" = 1 ] || LL_CLASSES+=$LL_H5 # H5 only where no gh word is` [NOT RE-READ]
  - C-0701 · audit 2 · medium · `src/superclaude/hooks/scripts/launch-level-guard.sh:931` · Tamper check misses the git hook and git config when the command first changes into .git Evidence: `*.git/hooks* | *hooks/pre-push* | *pre-push.launch-level* | *--no-verify* | ...` [NOT RE-READ]
  - C-0867 · audit 2 · medium · The Orca program name is handled four different ways across the hooks [NOT RE-READ]
  - C-0754 · audit 2 · low · `src/superclaude/hooks/scripts/launch-level-guard.sh:792` · Whole gh auth group is allowed in a governed session, including printing the token Evidence: `'search '* | 'status '* | 'auth '* | 'browse '* | 'help '* | 'completion '*) ;;` [NOT RE-READ]
- `tests/run_ledger/fixtures/run_create_stdout.json` (strongest grade: delete candidate; audits 1 and 3 agree (delete))
  - Re-read (VERIFIED): Search for `run_create_stdout`: 0 hits.
  - C-0009 · audit 1 · delete candidate · payload duplicated inside posttooluse_run_create.json; grep "run_create_stdout": 0 matches outside .dev; five dynamic patterns: none. [VERIFIED]
  - C-1536 · audit 3 · delete candidate · DELETE: STALE: an unreferenced raw capture whose content lives on inside the fixture the tests use. Evidence: pattern `run_create_stdout`, searched in the live tree, count 0. Dynamic loading ruled out: (1) not under `src/superclaude/`, so no install or ... [VERIFIED]
- `src/superclaude/scripts/session-init.sh` (strongest grade: move; only audit 3 names this file)
  - Re-read (VERIFIED): The file exists. 15 files name it, more than the three special cases the audit lists: `Makefile`, `CHANGELOG.md`, `src/superclaude/hooks/hooks.json`, `plugins/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, ...
  - C-1150 · audit 3 · move · `src/superclaude/scripts/session-init.sh`: MOVE to `src/superclaude/hooks/scripts/`; removes three special cases (`install_hooks.py:104`, `:600`, `Makefile:160-161`). [VERIFIED]
- `src/superclaude/hooks/scripts/freshness-user-prompt.sh` (strongest grade: medium; only audit 2 names this file)
  - C-0698 · audit 2 · medium · `src/superclaude/hooks/scripts/freshness-user-prompt.sh:156` · Auggie-first reminder never fires when the search server is registered as litellm Evidence: `if jq -e '.mcpServers // {} | has("auggie")' "$HOME/.claude.json" >/dev/null 2>&1; ...` [NOT RE-READ]
  - C-0752 · audit 2 · low · `src/superclaude/hooks/scripts/freshness-user-prompt.sh:71` · Modified-file count also counts untracked and added paths that follow a space with a capital M Evidence: `modified=$(printf '%s\n' "$porcelain_output" | grep -E -c '^.M| M|^M ' 2>/dev/null)` [NOT RE-READ]
- `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - C-0702 · audit 2 · medium · `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:145` · Orca worktree gate does not see orca-ide worktree create Evidence: `if (b == "orca" || b ~ /^\$/) { isorca[o] = 1; nargs[o] = 0; a1[o] = ""; a2[o] = ""; ...` [NOT RE-READ]
  - C-1402 · audit 3 · note · `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh`: FLAG. 250-line scanner copied from `block-bare-python.sh`. [NOT RE-READ]
- `src/superclaude/hooks/scripts/sc-recommend-phase0.sh` (strongest grade: medium; only audit 2 names this file)
  - C-0703 · audit 2 · medium · `src/superclaude/hooks/scripts/sc-recommend-phase0.sh:12` · Reminder hook prints plain text on a PreToolUse event, which is not added to the model's context Evidence: `# - exit 0: pass-through; stdout (if non-empty) is injected as additional context` [NOT RE-READ]
- `src/superclaude/scripts/ic` (strongest grade: medium; only audit 2 names this file)
  - C-0709 · audit 2 · medium · `src/superclaude/scripts/ic:128` · ic launcher stops with an unbound variable error on bash older than 4.4 when no arguments are forwarded Evidence: `exec claude --dangerously-skip-permissions "${claude_args[@]}"` [NOT RE-READ]
- `src/superclaude/hooks/README.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict)
  - C-0747 · audit 2 · low · `src/superclaude/hooks/README.md:15` · Hooks README names the plugin folder as the place to edit, against the project rule Evidence: `1. Edit files in 'plugins/superclaude/hooks/'` [NOT RE-READ]
  - C-1375 · audit 3 · low · FLAG: STALE: the note states the opposite of the project rule. Claims checked: "These hooks are copies from `plugins/superclaude/hooks/`" and "Edit files in `plugins/superclaude/hooks/`" (lines 11, 15): FALSE, the project instructions make `src/superclaude/` ... [NOT RE-READ]
  - C-0244 · audit 1 · look at · Stale: says edit hooks in `plugins/` and copy to `src/`, opposite of the project rule that `src/` is source. [NOT RE-READ]
- `src/superclaude/hooks/scripts/ask-format-check.sh` (strongest grade: low; only audit 2 names this file)
  - C-0748 · audit 2 · low · `src/superclaude/hooks/scripts/ask-format-check.sh:132` · Ask format check runs its Python check on every Orca task command Evidence: `*ask*) ;;` [NOT RE-READ]
- `src/superclaude/hooks/scripts/block-bare-python.sh` (strongest grade: low; only audit 2 names this file)
  - C-0868 · audit 2 · low · About 230 lines of shell tokenizer are copied between two hooks [NOT RE-READ]
- `src/superclaude/hooks/scripts/freshness-file-changed.sh` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1376 · audit 3 · low · FLAG: STALE: the script is shipped to every user but, by its own header (lines 6-14), is registered nowhere and waits for a "v1.5" rework. Action: the owner decides between registering it with a real file list and removing it with the reader code for ... [NOT RE-READ]
  - C-0231 · audit 1 · look at · installed (install_hooks.py:47) but deliberately never registered; kept for a planned v1.5 redesign. Still wanted? [NOT RE-READ]
- `src/superclaude/hooks/scripts/freshness-pre-edit.sh` (strongest grade: low; only audit 2 names this file)
  - C-0749 · audit 2 · low · `src/superclaude/hooks/scripts/freshness-pre-edit.sh:98` · External-change branch of the freshness gate can never run Evidence: `if [ -f "$CHANGES_FILE" ]; then` [NOT RE-READ]
  - C-0869 · audit 2 · low · Session id is used in state file paths without a check in most freshness hooks [NOT RE-READ]
- `src/superclaude/hooks/scripts/freshness-session-start.sh` (strongest grade: low; only audit 2 names this file)
  - C-0750 · audit 2 · low · `src/superclaude/hooks/scripts/freshness-session-start.sh:41` · Compaction of reads.jsonl takes a different lock from the hook that appends to it Evidence: `exec 7>"$RF.lock"` [NOT RE-READ]
  - C-0751 · audit 2 · low · `src/superclaude/hooks/scripts/freshness-session-start.sh:66` · Memory index in the session start context is a row of frontmatter dashes Evidence: `head -n 1 "$f" 2>/dev/null | cut -c1-80` [NOT RE-READ]
- `src/superclaude/hooks/scripts/launch-job-identity.sh` (strongest grade: low; only audit 2 names this file)
  - C-0753 · audit 2 · low · `src/superclaude/hooks/scripts/launch-job-identity.sh:590` · Job identity hook starts uv and Python on every Bash call and its time limit fails open Evidence: `exec uv run --no-project python -I -c "$launch_identity_code" "$0" "$@"` [NOT RE-READ]
- `src/superclaude/scripts/README.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict)
  - C-1292 · audit 3 · low · FLAG - STALE - false claims: (1) lines 12-18 say the plugin folder is the place to edit, but the project rule is that `src/superclaude/` is the source of truth; (2) line 20 says "In v5.0, the plugin system will use `plugins/` directly", a future tense for a ... [NOT RE-READ]
  - C-0258 · audit 1 · look at · listed at `tests/unit/test_cli_install.py:165`, but outdated: omits the `ic` launcher and mentions a future v5.0. [NOT RE-READ]
  - C-0849 · audit 2 · nit · `src/superclaude/scripts/README.md:12` · Scripts README describes a sync rule and file list that no longer match Evidence: `These scripts are copies from 'plugins/superclaude/scripts/' for package distribution.` [NOT RE-READ]
- `src/superclaude/scripts/clean_command_names.py` (strongest grade: low; audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict)
  - C-0775 · audit 2 · low · `src/superclaude/scripts/clean_command_names.py:38` · clean_command_names.py can never run: it looks for a plugin.json that is not in the repository Evidence: `if (current_dir / "plugin.json").exists():` [NOT RE-READ]
  - C-0776 · audit 2 · low · `src/superclaude/scripts/clean_command_names.py:57` · Name-removal pattern is applied to the whole file, not to the front matter Evidence: `name_pattern = re.compile(r"^\s*name\s*:\s*.*$", re.MULTILINE | re.IGNORECASE)` [NOT RE-READ]
  - C-1237 · audit 3 · low · FLAG - STALE - one-time utility for an older plugin layout, unreachable and unsafe for today's command files. Action: delete both copies, the README line and the list entries at `tests/unit/test_cli_install.py:165` and `:407`. Not marked DELETE because the ... [NOT RE-READ]
  - C-0232 · audit 1 · look at · plugin cleanup script; shipped and pinned (tests/unit/test_cli_install.py:165), but no run path found; identical plugin copy. [NOT RE-READ]
- `tests/hooks/test_launch_level_observations.py` (strongest grade: low; only audit 2 names this file)
  - C-1052 · audit 2 · low · `tests/hooks/test_launch_level_observations.py:453` · Seven placeholder tests that always skip Evidence: `pytest.skip(f"{item}: needs a real governed session and has not been run")` [NOT RE-READ]
- `tests/hooks/test_launch_level_pre_push.py` (strongest grade: low; only audit 2 names this file)
  - C-1053 · audit 2 · low · `tests/hooks/test_launch_level_pre_push.py:1364` · Skip condition for finished work can silently skip 31 push-hook tests Evidence: `needs_seam = pytest.mark.skipif(` [NOT RE-READ]
  - C-1054 · audit 2 · low · `tests/hooks/test_launch_level_pre_push.py:3468` · Expected-failure test is not strict, so a fix of the known gap goes unnoticed Evidence: `@pytest.mark.xfail(` [NOT RE-READ]
  - C-1096 · audit 2 · low · Skip conditions and fallbacks written for work that is now finished [NOT RE-READ]
- `src/superclaude/hooks/auggie-projects.txt.example` (strongest grade: note; only audit 3 names this file)
  - C-1403 · audit 3 · note · `src/superclaude/hooks/auggie-projects.txt.example`: FLAG. Ships one machine's paths to every user. [NOT RE-READ]

## [/AGENT]

<!-- issue-template: standard -->
