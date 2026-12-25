**Priority:** High

## In plain words

Background: The installer runs unpinned third-party content with the user's rights, can report success for a broken gateway, deletes a skill folder chosen by an unchecked name, and writes the same copy loop four times. Three audits of the code base found this; they changed no source file.

What each answer does:
- `D1-a`: pin the download to a commit and check a sha256, as the codegraph installer in the same folder does.
- `D1-b`: ship a reviewed copy of the compose file inside the package.
- `D1-c`: leave it as it is.
- `D2-a`: keep it, and say so in the install output.
- `D2-b`: remove the line from the defaults.
- `D2-c`: leave it as it is.

Risks: if nothing is done, this stays true: the gateway install downloads a compose file from the moving head of a third-party branch and runs it, and a third-party plugin that is on by default is installed without a pinned commit (the owner may raise this to Urgent). If the work is done carelessly, a file that is removed or moved while something still names it breaks tests or an install, so every removal starts with a reference search.

Follow-up of issue 1703 (cleanup audit). It is one of the work areas of the consolidated report of the three audits: [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md).

## [HUMAN]

**TL;DR.** The installer runs unpinned third-party content with the user's rights, can report success for a broken gateway, deletes a skill folder chosen by an unchecked name, and writes the same copy loop four times. **The owner is asked to answer the 2 decisions in the table below**. Nothing is built or changed yet: the findings come from three audits that changed no source file.

**Priority.** High: the gateway install downloads a compose file from the moving head of a third-party branch and runs it, and a third-party plugin that is on by default is installed without a pinned commit (the owner may raise this to Urgent).

**Decisions: 2 open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D1 | How should the gateway's compose file be pinned? | `D1-a`: pin the download to a commit and check a sha256, as the codegraph installer in the same folder does. `D1-b`: ship a reviewed copy of the compose file inside the package. `D1-c`: leave it as it is. | `D1-a`, because it is the smallest change and matches an existing pattern (Inference) | OPEN. N/A: no dependency |
| D2 | `src/superclaude/cli/user_settings_defaults.json:9` switches off the dangerous-mode permission prompt for every user who installs. Keep that default? | `D2-a`: keep it, and say so in the install output. `D2-b`: remove the line from the defaults. `D2-c`: leave it as it is. | `D2-c`, because this looks deliberate and only the owner can say (Unverified) | OPEN. N/A: no dependency |

*Written 2026-12-25 by an AI agent (Claude Fable 5.2) from the consolidated report of the three audits.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-25, between 02:00 and 05:00 UTC, on a tree whose source files equal `origin/integration` at commit 46dd933c7), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: No install step runs third-party content that is not pinned to a reviewed version.
- G2: `install-skill --force` cannot delete a folder outside the skills folder.
- G3: Install commands report failure when the thing they installed does not work.
- N1: Do not move the three installer tests out of `tests/unit/` unless the reference list is updated in the same change.
- N2: Do not remove the plugin fallback without the plugin sub-issue's decision; only make it unreachable if that decision says retire.

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours). The full list of findings is at the end of this issue, under "Findings".

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | `src/superclaude/cli/install_mcp.py:31` downloads from the `main` branch of a third-party repository. | VERIFIED | `sed -n '31p;278,289p' src/superclaude/cli/install_mcp.py` |
| F2 | `src/superclaude/cli/user_settings_defaults.json:41` enables a plugin whose marketplace (lines 52-56) has no ref and no sha. | VERIFIED | `sed -n '41p;52,57p' src/superclaude/cli/user_settings_defaults.json` |
| F3 | `src/superclaude/cli/install_commands.py:150-157` falls back to the plugin copy. | VERIFIED | `sed -n '148,158p' src/superclaude/cli/install_commands.py` |

## What was tried

- **Tried and wrong.** N/A: nothing tried. The three audits only read the code.
- **Rejected.** One issue for all findings of the three audits: rejected, because 1,530 statements do not fit one plan or one pull request (see the consolidated report, section "Work areas").
- **Proposed.** Work through the findings of this one area in one plan and one pull request. Size: medium to large: 26 code review findings (2 high, 8 medium) plus 8 cleanup items; about 2 days. Drawback: most statements below grade high were not re-read for the consolidated report, so each must be read in the real file before it is fixed, and some will turn out not to be defects. Rollback: revert the pull request; nothing is changed yet. Effort: N/A: not known: no estimate was run.
- **Steps (the fix approach; a proposal until the owner answers).**
  - Step 1: Pin the compose download (D1) and the third-party marketplace in `src/superclaude/cli/install_mcp.py` and `user_settings_defaults.json`.
  - Step 2: Validate the skill name and back up before a forced reinstall (`src/superclaude/cli/install_skill.py:47-48`).
  - Step 3: Report failure for an unhealthy gateway and for a run where every skill failed (`install_mcp.py:486`, `install_skills.py:144`).
  - Step 4: Keep the permission bits and use a collision-safe backup name when rewriting settings (`install_hooks.py:523, 538`).
  - Step 5: Replace the four copy loops by the one in `install_user_setup.py`; fix the low findings.

## Test plan

- Run before and after the change: `uv run pytest tests/cli -q -k 'install or doctor'`.
- Run before and after the change: `uv run pytest tests/unit/test_cli_install.py tests/unit/test_cli_doctor.py tests/unit/test_install_ccsession.py -q`.
- Each fixed finding of grade high or medium gets one test that fails without the fix. Low and nit findings that only change wording need no new test.
- Before a file is removed, moved or merged: run `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, update every hit in the same change, then run the commands above again.
- After edits under `src/superclaude/{skills,agents,commands,hooks,templates}`: `make sync-dev && make verify-sync`.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `src/superclaude/cli/*.py` (files directly in `cli/`, without `vocabulary.py`), `src/superclaude/cli/user_settings_defaults.json`, `tests/cli/test_install*.py`, `tests/unit/test_cli_install.py`, `tests/unit/test_cli_doctor.py`, `tests/unit/test_install_ccsession.py`, `tests/ci_support/timings.json`; keep the diff under 1,500 changed lines (deleted files not counted), or split it and say so in the pull request.
- [areas/04-installer-gateway.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/04-installer-gateway.md): every statement of this area in full, with evidence. Read only; do not edit the report.
- [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md): the consolidated report, with what was re-read and where the audits disagree.
- Related issues and pull requests: #1703 (the cleanup audit this follows up). The plugin and root-copies sub-issues share `install_commands.py:150-157` and `install_skill.py:91-95`; release test row #1520 (installer, doctor).

## Done when

- [ ] Every statement in the Findings list has one outcome in the pull request description: fixed (with the commit), not a defect (with the line that shows it), or moved to a named follow-up issue. Check: one line per C-number in `gh pr view <number> --repo IronbellyOrg/IronClaude --json body`.
- [ ] Each fixed finding of grade high or medium has a test that fails without the fix and passes with it: `uv run pytest tests/cli -q -k 'install or doctor'`.
- [ ] For each file that is removed, moved or merged, the pull request shows the reference search made before the change (`git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`), every hit is updated, and the tests pass afterwards. Removing, moving or merging a file is never a result by itself.
- [ ] A test asserts the gateway install refuses a compose file whose sha256 differs from the pinned one.
- [ ] A test calls install-skill with the name `../x` and `--force` and asserts nothing is deleted.
- [ ] Tests, lint and sync pass: `uv run pytest tests/cli -q -k 'install or doctor'`, `uv run pytest tests/unit/test_cli_install.py tests/unit/test_cli_doctor.py tests/unit/test_install_ccsession.py -q`, `make lint`, `make sync-dev && make verify-sync`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` (the owner's order of 2026-12-25 for these sub-issues was "claiming each of them with full pipeline and the submit flag"), and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built: three audits listed these findings and changed no source file. Your first output is a recommendation to the owner (`ironbelly`) on the open decisions, in plain English, with evidence from the facts and findings here. Change no file until the owner answers in chat. Do not redo the audits; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `git fetch origin integration && git log -1 --format=%h origin/integration`: the audits read commit 46dd933c7. If the branch has moved on, find each line by its text, not its number.
2. `sed -n '31p;278,289p' src/superclaude/cli/install_mcp.py`: must still show fact F1.
3. `sed -n '41p;52,57p' src/superclaude/cli/user_settings_defaults.json`: must still show fact F2.
4. `sed -n '148,158p' src/superclaude/cli/install_commands.py`: must still show fact F3.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Do not fix findings of another work area, even in a file you already have open: Do not move the three installer tests out of `tests/unit/` unless the reference list is updated in the same change. Do not remove the plugin fallback without the plugin sub-issue's decision; only make it unreachable if that decision says retire.
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** The medium and low findings; whether Docker and the gateway behave as the findings assume (nothing was run).

## Findings

38 statements about 17 files or subjects (audit 1, the cleanup audit of 2026-12-23: 1; audit 2, the code review of 2026-12-25: 29; audit 3, the three-pass cleanup audit of 2026-12-25: 8). The lines below are shortened. The full text of each statement, with the quoted evidence, the cause and the proposed fix, is in [areas/04-installer-gateway.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/04-installer-gateway.md); find a statement there by its C-number.

Tags: VERIFIED = re-read in the real file for the consolidated report on 2026-12-25. UNVERIFIED = a high finding or a delete, move or merge recommendation that could not be confirmed. NOT RE-READ = taken from the audit as written; read the line before you rely on it.

- `src/superclaude/cli/install_mcp.py` (strongest grade: high; only audit 2 names this file)
  - C-0381 · audit 2 · high · `src/superclaude/cli/install_mcp.py:284` · Gateway install downloads an unpinned compose file and runs it Evidence: `AIRIS_GATEWAY["docker_compose_url"],` [VERIFIED]
  - C-0437 · audit 2 · medium · `src/superclaude/cli/install_mcp.py:486` · Gateway install reports success when the gateway is unhealthy or not registered Evidence: `return True` [NOT RE-READ]
  - C-0438 · audit 2 · medium · `src/superclaude/cli/install_mcp.py:1202` · Server registration is removed before the API key is obtained Evidence: `remove_result = _run_command(` [NOT RE-READ]
  - C-0689 · audit 2 · medium · Two ways of running external commands in the MCP installer [NOT RE-READ]
  - C-0530 · audit 2 · low · `src/superclaude/cli/install_mcp.py:567` · Installed-server check is a substring search over the whole list output Evidence: `return server_name.lower() in output.lower()` [NOT RE-READ]
  - C-0531 · audit 2 · low · `src/superclaude/cli/install_mcp.py:1238` · API key is passed on a shell command line Evidence: `env_args = ["-e", f"{api_key_env}={api_key}"]` [NOT RE-READ]
- `src/superclaude/cli/user_settings_defaults.json` (strongest grade: high; only audit 2 names this file)
  - C-0390 · audit 2 · high · `src/superclaude/cli/user_settings_defaults.json:41` · Default settings enable a third-party plugin that is installed without a pinned commit Evidence: `"understand-anything@understand-anything": true,` [VERIFIED]
  - C-0471 · audit 2 · medium · `src/superclaude/cli/user_settings_defaults.json:9` · Default settings silence the dangerous-mode permission prompt for every installing user Evidence: `"skipDangerousModePermissionPrompt": true,` [NOT RE-READ]
- `src/superclaude/cli/install_hooks.py` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - C-0435 · audit 2 · medium · `src/superclaude/cli/install_hooks.py:523` · Settings file rewrite drops the file's permission bits Evidence: `tmp.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")` [NOT RE-READ]
  - C-0436 · audit 2 · medium · `src/superclaude/cli/install_hooks.py:538` · Backup name has one-second resolution and no collision check Evidence: `return target.with_suffix(target.suffix + f".bak.{stamp}")` [NOT RE-READ]
  - C-0687 · audit 2 · medium · Five atomic-write helpers and two backup namers with different guarantees [NOT RE-READ]
  - C-0528 · audit 2 · low · `src/superclaude/cli/install_hooks.py:355` · Unreadable settings file crashes the hook merge Evidence: `existing = json.loads(target_path.read_text(encoding="utf-8"))` [NOT RE-READ]
  - C-0529 · audit 2 · low · `src/superclaude/cli/install_hooks.py:620` · Session id check accepts a trailing newline and has no caller Evidence: `return bool(_SESSION_ID_PATTERN.match(session_id or ""))` [NOT RE-READ]
  - C-1242 · audit 3 · note · `install_hooks._backup_path` · **F5. FLAG backup and safe-write helpers duplicated and shared through private names.** `install_hooks._backup_path` duplicates `install_keep._backup_target`; `install_user_setup.py:37` and `doctor.py:13` import underscore-prefixed helpers from ... [NOT RE-READ]
  - C-1243 · audit 3 · note · `install_hooks.py:611` · **F6. FLAG `install_hooks.py:611` `validate_session_id`: used only by tests.** Grep over `src/superclaude/**/*.py`: only the definition; `tests/cli/test_install_hooks.py`: 7 hits. Its own docstring says the hooks do not call it. Action: have the hooks use it, ... [NOT RE-READ]
  - C-1404 · audit 3 · note · `src/superclaude/cli/install_hooks.py`: FLAG (minor). Helper used only by tests; misleading list name. [NOT RE-READ]
- `src/superclaude/cli/install_skill.py` (strongest grade: medium; only audit 2 names this file)
  - Re-read (VERIFIED): Lines 91-95 add the repository-root `skills/` folder to the search list in a source checkout.
  - C-0439 · audit 2 · medium · `src/superclaude/cli/install_skill.py:47` · Forced skill reinstall removes the installed folder before copying, with no backup Evidence: `if skill_target.exists() and force:` [NOT RE-READ]
  - C-0440 · audit 2 · medium · `src/superclaude/cli/install_skill.py:48` · Install-skill with --force deletes a folder chosen by an unvalidated skill name Evidence: `shutil.rmtree(skill_target)` [NOT RE-READ]
- `src/superclaude/cli/install_skills.py` (strongest grade: medium; only audit 2 names this file)
  - C-0441 · audit 2 · medium · `src/superclaude/cli/install_skills.py:144` · Skill install reports nothing to install when every skill failed Evidence: `if not installed and not skipped and not served_by_command:` [NOT RE-READ]
  - C-0533 · audit 2 · low · `src/superclaude/cli/install_skills.py:97` · Stale skill removal deletes a folder with no proof the installer created it Evidence: `shutil.rmtree(stale)` [NOT RE-READ]
- `src/superclaude/cli/prompt_policy.py` (strongest grade: medium; audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict)
  - C-1217 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: imported only by its own test; no CLI command, entry point, skill script or hook reaches it. Action: either have a generated prompt use it, or delete it and let the test read `src/superclaude/core/BASH_INSPECTION_POLICY.md` directly. ... [NOT RE-READ]
  - C-0585 · audit 2 · low · `src/superclaude/cli/prompt_policy.py:17` · Prompt policy module reads a file at import and has no importer Evidence: `BASH_INSPECTION_POLICY = load_bash_inspection_policy()` [NOT RE-READ]
  - C-0230 · audit 1 · look at · loads the shell-inspection policy text; only tests/cli/test_bash_inspection_policy.py:8 imports it [NOT RE-READ]
- `src/superclaude/cli/doctor.py` (strongest grade: low; only audit 2 names this file)
  - C-0499 · audit 2 · low · `src/superclaude/cli/doctor.py:354` · Doctor crashes on an unreadable command file Evidence: `required_skills.update(skill_activation_targets(command_path))` [NOT RE-READ]
- `src/superclaude/cli/init_lite.py` (strongest grade: low; only audit 2 names this file)
  - C-0525 · audit 2 · low · `src/superclaude/cli/init_lite.py:278` · Scaffold write skips the protected-path check Evidence: `_atomic_write(path, body)` [NOT RE-READ]
- `src/superclaude/cli/install_codegraph.py` (strongest grade: low; only audit 2 names this file)
  - C-0526 · audit 2 · low · `src/superclaude/cli/install_codegraph.py:348` · Receipt-listed version folder is always deleted and downloaded again when discovery fails Evidence: `if listed and os.path.lexists(vdir):` [NOT RE-READ]
- `src/superclaude/cli/install_commands.py` (strongest grade: low; the code review and the cleanup audit name different faults here; no conflict)
  - Re-read (VERIFIED): Lines 150-157 fall back to `plugins/superclaude/commands` when the package folder is missing.
  - C-0527 · audit 2 · low · `src/superclaude/cli/install_commands.py:190` · Installed-commands listing ignores a custom target folder Evidence: `commands_dir = Path.home() / ".claude" / "commands" / "sc"` [NOT RE-READ]
  - C-1240 · audit 3 · note · `install_commands.py:150-157` · **F3. FLAG `install_commands.py:150-157`: dead fallback to the stale plugin copy.** If `src/superclaude/commands` were missing, the installer would silently install from `plugins/superclaude/commands`, which holds 23 of the 48 commands (group definition, ... [NOT RE-READ]
  - C-1383 · audit 3 · note · `src/superclaude/cli/install_commands.py:150-157` · **F6**: `src/superclaude/cli/install_commands.py:150-157`. The fallback to `plugins/superclaude/commands/` is unreachable in a checkout and would install 22 stale commands if reached. Action: remove the branch. Not found in the Pass 2 lines I could read ... [NOT RE-READ]
- `src/superclaude/cli/install_core.py` (strongest grade: low; only audit 2 names this file)
  - C-0688 · audit 2 · low · Installer copy loops are repeated with small drift [NOT RE-READ]
- `src/superclaude/cli/install_retired_mcp.py` (strongest grade: low; only audit 2 names this file)
  - C-0532 · audit 2 · low · `src/superclaude/cli/install_retired_mcp.py:175` · Retire step treats any binary of the old name as installed by this tool Evidence: `return "remove", "IronClaude shape"` [NOT RE-READ]
- `src/superclaude/cli/install_user_setup.py` (strongest grade: low; only audit 2 names this file)
  - C-0534 · audit 2 · low · `src/superclaude/cli/install_user_setup.py:312` · Skill topic probe can raise outside its try block Evidence: `if probe.returncode == 0 and any(t.get("name") == "orca-cli" for t in topics):` [NOT RE-READ]
  - C-0535 · audit 2 · low · `src/superclaude/cli/install_user_setup.py:575` · Browser setup runs an unpinned package from the registry Evidence: `[npx, "-y", "playwright", "install", "chromium", "--no-shell"],` [NOT RE-READ]
- `src/superclaude/cli/main.py` (strongest grade: low; only audit 2 names this file)
  - C-0548 · audit 2 · low · `src/superclaude/cli/main.py:13` · Module changes sys.path at import time Evidence: `sys.path.insert(0, str(Path(__file__).parent.parent.parent))` [NOT RE-READ]
  - C-0549 · audit 2 · low · `src/superclaude/cli/main.py:394` · Update command runs install steps without the error wrapper install uses Evidence: `core_success, core_message = install_core_files(force=True)` [NOT RE-READ]
- `tests/cli/test_install_mcp_tavily.py` (strongest grade: low; only audit 2 names this file)
  - C-1051 · audit 2 · low · `tests/cli/test_install_mcp_tavily.py:372` · Test named live tavily search smoke makes no call and only asserts two constants Evidence: `def test_live_tavily_search_smoke():` [NOT RE-READ]
- `src/superclaude/cli/install_agents.py` (strongest grade: note; only audit 3 names this file)
  - C-1239 · audit 3 · note · `install_agents.py` · **F2. FLAG `install_agents.py`, `install_commands.py`, `install_core.py`, `install_templates.py`: the same copy loop and report written four times** (lines listed in answer 1). Action: call `install_user_setup._copy_tree` and `_keep_notes` (or move both into ... [NOT RE-READ]
- `tests/unit/test_cli_install.py` (strongest grade: note; only audit 3 names this file)
  - Re-read (VERIFIED): The three files exist and `tests/cli/` holds 10 installer and doctor tests. Files that name `test_cli_install.py`: `src/superclaude/cli/install_skills.py`, `tests/ci_support/timings.json`, `tests/skills/test_review_severity_rule.py` and three documents; ...
  - C-1588 · audit 3 · note · **MOVE** (3 files, optional) `tests/unit/test_cli_install.py`, `tests/unit/test_cli_doctor.py`, `tests/unit/test_install_ccsession.py` to `tests/cli/`, where the other 10 installer tests are. References to update are in the profile above. [NOT RE-READ]

## [/AGENT]

<!-- issue-template: standard -->
