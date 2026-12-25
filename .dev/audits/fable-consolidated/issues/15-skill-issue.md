**Priority:** Medium

## In plain words

Background: The scripts of the skill `sc-issue-protocol` (claim and create of GitHub issues) have four medium and 22 low defects, seven of the low ones about unchecked input from issue text. Three audits of the code base found this; they changed no source file.

What each answer does: No answer needed. A worker can plan and do this work from the steps below.

Risks: if nothing is done, this stays true: four medium defects in the scripts of the issue skill (a failed read that empties the candidate list, a crash after the GitHub writes were made) with workarounds. If the work is done carelessly, a file that is removed or moved while something still names it breaks tests or an install, so every removal starts with a reference search.

Follow-up of issue 1703 (cleanup audit). It is one of the work areas of the consolidated report of the three audits: [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md).

## [HUMAN]

**TL;DR.** The scripts of the skill `sc-issue-protocol` (claim and create of GitHub issues) have four medium and 22 low defects, seven of the low ones about unchecked input from issue text. **Nobody is asked to decide anything: a worker is asked to plan and fix the findings listed at the end**. Nothing is built or changed yet: the findings come from three audits that changed no source file.

**Priority.** Medium: four medium defects in the scripts of the issue skill (a failed read that empties the candidate list, a crash after the GitHub writes were made) with workarounds.

**Decisions: 0 open.** N/A: no open decision

*Written 2026-12-25 by an AI agent (Claude Fable 5.2) from the consolidated report of the three audits.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-25, between 02:00 and 05:00 UTC, on a tree whose source files equal `origin/integration` at commit 46dd933c7), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: Each finding in the list is fixed or has a recorded reason why not.
- G2: A failed GitHub read never replaces good local data with an empty list.
- N1: Do not change the claim or create procedure text beyond what a finding names.
- N2: Do not change the issue watcher.

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours). The full list of findings is at the end of this issue, under "Findings".

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | The script that sets issue fields is `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py`. | VERIFIED | `ls src/superclaude/skills/sc-issue-protocol/scripts` |

## What was tried

- **Tried and wrong.** N/A: nothing tried. The three audits only read the code.
- **Rejected.** One issue for all findings of the three audits: rejected, because 1,530 statements do not fit one plan or one pull request (see the consolidated report, section "Work areas").
- **Proposed.** Work through the findings of this one area in one plan and one pull request. Size: medium: 26 code review findings (4 medium, 7 low ones about input checks) in one skill; about 1 to 2 days. Drawback: most statements below grade high were not re-read for the consolidated report, so each must be read in the real file before it is fixed, and some will turn out not to be defects. Rollback: revert the pull request; nothing is changed yet. Effort: N/A: not known: no estimate was run.
- **Steps (the fix approach; a proposal until the owner answers).**
  - Step 1: Fix `fetch_candidates.py:181`, `issue_prepare.py:1482`, `estimate_lookup.py:304` and `orca_worktree.py:2122`, each with a test under `tests/skills/`.
  - Step 2: Fix the seven input-check findings.
  - Step 3: Fix the other low findings; run `make sync-dev`.

## Test plan

- Run before and after the change: `uv run pytest tests/skills -q -k issue`.
- Run before and after the change: `make sync-dev && make verify-sync`.
- Each fixed finding of grade high or medium gets one test that fails without the fix. Low and nit findings that only change wording need no new test.
- Before a file is removed, moved or merged: run `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, update every hit in the same change, then run the commands above again.
- After edits under `src/superclaude/{skills,agents,commands,hooks,templates}`: `make sync-dev && make verify-sync`.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `src/superclaude/skills/sc-issue-protocol/**`, `tests/skills/test_issue_*.py` and the other tests that load these scripts; keep the diff under 1,500 changed lines (deleted files not counted), or split it and say so in the pull request.
- [areas/15-skill-issue.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/15-skill-issue.md): every statement of this area in full, with evidence. Read only; do not edit the report.
- [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md): the consolidated report, with what was re-read and where the audits disagree.
- Related issues and pull requests: #1703 (the cleanup audit this follows up). #1459, #1634, #971 open (issue skill features and a follow-up); #313 (six tests of research code, added there).

## Done when

- [ ] Every statement in the Findings list has one outcome in the pull request description: fixed (with the commit), not a defect (with the line that shows it), or moved to a named follow-up issue. Check: one line per C-number in `gh pr view <number> --repo IronbellyOrg/IronClaude --json body`.
- [ ] Each fixed finding of grade high or medium has a test that fails without the fix and passes with it: `uv run pytest tests/skills -q -k issue`.
- [ ] For each file that is removed, moved or merged, the pull request shows the reference search made before the change (`git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`), every hit is updated, and the tests pass afterwards. Removing, moving or merging a file is never a result by itself.
- [ ] Tests, lint and sync pass: `uv run pytest tests/skills -q -k issue`, `make sync-dev && make verify-sync`, `make lint`, `make sync-dev && make verify-sync`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` (the owner's order of 2026-12-25 for these sub-issues was "claiming each of them with full pipeline and the submit flag"), and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built: three audits listed these findings and changed no source file. There is no open decision, so your first output is the plan for the steps above (`/sc:workflow`), then the work itself. Do not redo the audits; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `git fetch origin integration && git log -1 --format=%h origin/integration`: the audits read commit 46dd933c7. If the branch has moved on, find each line by its text, not its number.
2. `ls src/superclaude/skills/sc-issue-protocol/scripts`: must still show fact F1.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Do not fix findings of another work area, even in a file you already have open: Do not change the claim or create procedure text beyond what a finding names. Do not change the issue watcher.
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** All findings here.

## Findings

31 statements about 11 files or subjects (audit 1, the cleanup audit of 2026-12-23: 0; audit 2, the code review of 2026-12-25: 31; audit 3, the three-pass cleanup audit of 2026-12-25: 0). The lines below are shortened. The full text of each statement, with the quoted evidence, the cause and the proposed fix, is in [areas/15-skill-issue.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/15-skill-issue.md); find a statement there by its C-number.

Tags: VERIFIED = re-read in the real file for the consolidated report on 2026-12-25. UNVERIFIED = a high finding or a delete, move or merge recommendation that could not be confirmed. NOT RE-READ = taken from the audit as written; read the line before you rely on it.

- `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py` (strongest grade: medium; only audit 2 names this file)
  - C-0720 · audit 2 · medium · `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:304` · A piece id such as "Complexity:" or "spec-route:" forges a headline line inside the estimate block Evidence: `_TOKEN = re.compile(r"^[^\s|]+$")` [NOT RE-READ]
  - C-0801 · audit 2 · low · `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:1315` · The estimate block markers are counted anywhere in the summary, also inside quoted text or code Evidence: `begins, ends = text.count(BEGIN_MARKER), text.count(END_MARKER)` [NOT RE-READ]
  - C-0802 · audit 2 · low · `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:1607` · The summary is replaced through a temporary file with a fixed name Evidence: `scratch = target.with_name(target.name + ".estimate-tmp")` [NOT RE-READ]
  - C-0803 · audit 2 · low · `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:1850` · A project copy of the estimator is accepted when it equals a file of the same repository, and the path is split to dodge the source-path check Evidence: `shipped = base / "src" / ("super" + "claude") / "agents" / AGENT_FILE` [NOT RE-READ]
- `src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py` (strongest grade: medium; only audit 2 names this file)
  - C-0721 · audit 2 · medium · `src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py:181` · A failed read of the issues still replaces candidates.json with an empty list and deletes the index parts Evidence: `records, skipped = result if result is not None else ([], 0)` [NOT RE-READ]
- `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` (strongest grade: medium; only audit 2 names this file)
  - C-0722 · audit 2 · medium · `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:1482` · An unwritable --out makes issue_prepare exit 1 with a traceback after its GitHub writes were made Evidence: `target.write_text(` [NOT RE-READ]
  - C-0809 · audit 2 · low · `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:528` · The watcher config is matched to the repository with exact letter case Evidence: `if not data or data.get("repo") != repo:` [NOT RE-READ]
  - C-0810 · audit 2 · low · `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:857` · A failed read of the issue's field values is treated as "no value set" Evidence: `current = read_field_values(ctx) or {}` [NOT RE-READ]
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` (strongest grade: medium; only audit 2 names this file)
  - C-0723 · audit 2 · medium · `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:2122` · A failed exclude-baseline write is thrown away and the launch still reports the pre-push hook as owned Evidence: `install_l2(wt)` [NOT RE-READ]
  - C-0812 · audit 2 · low · `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:159` · run() promises never to raise, but output that is not valid text for the locale raises Evidence: `text=True,` [NOT RE-READ]
  - C-0813 · audit 2 · low · `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:525` · The copy into the worktree follows symlinked source files Evidence: `shutil.copyfile(src_file, dst_file)` [NOT RE-READ]
  - C-0814 · audit 2 · low · `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1780` · The launch report calls the pre-push hook "version 1" while the code requires version 6 Evidence: `"L2 pre-push: owned (the launch-level pre-push hook, version 1, refuses "` [NOT RE-READ]
  - C-0815 · audit 2 · low · `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1870` · The full-submit pending record reads its branch from any folder the caller names Evidence: `branch = issue_branch(args.worktree, args.number)` [NOT RE-READ]
  - C-0816 · audit 2 · low · `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:2386` · The enforce subcommand requires --level but never reads it, and the module text does not list the subcommand Evidence: `"--level", required=True, choices=["worktree", "full", "full-submit"]` [NOT RE-READ]
- `src/superclaude/skills/sc-issue-protocol/scripts/build_shortlist.py` (strongest grade: low; only audit 2 names this file)
  - C-0797 · audit 2 · low · `src/superclaude/skills/sc-issue-protocol/scripts/build_shortlist.py:102` · An issue body can close its own block in the judge file and add text outside it Evidence: `wrap(r["body"]),` [NOT RE-READ]
- `src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py` (strongest grade: low; only audit 2 names this file)
  - C-0798 · audit 2 · low · `src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py:99` · The wait after HTTP 429 has no upper limit Evidence: `return max(0.0, float(headers.get("Retry-After", "1")))` [NOT RE-READ]
  - C-0799 · audit 2 · low · `src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py:114` · The ClickUp token follows a redirect to another address Evidence: `with urllib.request.urlopen(req, timeout=TIMEOUT_SECONDS) as resp:` [NOT RE-READ]
- `src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py` (strongest grade: low; only audit 2 names this file)
  - C-0800 · audit 2 · low · `src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py:257` · Issue text can add its own "Merged pull requests" or "Commits" section to the estimate input Evidence: `lines.append(line)` [NOT RE-READ]
  - C-0856 · audit 2 · low · Six different ways to replace a state file, three of them not atomic [NOT RE-READ]
  - C-0859 · audit 2 · low · The constants block of refs/estimate.md is found by three different parsers [NOT RE-READ]
- `src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py` (strongest grade: low; only audit 2 names this file)
  - C-0804 · audit 2 · low · `src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:610` · select picks the model from whatever results.json is on disk Evidence: `results = load_json(work_dir / "results.json")` [NOT RE-READ]
  - C-0805 · audit 2 · low · `src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:902` · The proxy is taken as ready when anything listens on the chosen port Evidence: `with socket.create_connection(("127.0.0.1", port), timeout=0.2):` [NOT RE-READ]
  - C-0806 · audit 2 · low · `src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:985` · The base commit of a case is passed to git archive without a check Evidence: `["git", "archive", commit], cwd=repo, stdout=subprocess.PIPE` [NOT RE-READ]
- `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py` (strongest grade: low; only audit 2 names this file)
  - C-0807 · audit 2 · low · `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:471` · The criteria and precedent writers leave the summary readable by its owner only Evidence: `handle, temp = tempfile.mkstemp(` [NOT RE-READ]
  - C-0808 · audit 2 · low · `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:594` · append crashes or hides the block when the target ends inside an unclosed code fence Evidence: `end = find_blocks(result)[0][1]` [NOT RE-READ]
  - C-0857 · audit 2 · low · The repository argument is checked by six different patterns, and by none in two scripts [NOT RE-READ]
  - C-0858 · audit 2 · low · Three scripts start git or gh with no timeout [NOT RE-READ]
- `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py` (strongest grade: low; only audit 2 names this file)
  - C-0811 · audit 2 · low · `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py:968` · The trial sender is started even when the record update did not happen Evidence: `update_record(store, filing, fields, figures)` [NOT RE-READ]
  - C-0860 · audit 2 · low · Two scripts that work only in this project's own checkout ship inside the installed skill [NOT RE-READ]
- `src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py` (strongest grade: low; only audit 2 names this file)
  - C-0817 · audit 2 · low · `src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:873` · A closing reference with a null repository crashes the derived-precedent lookup Evidence: `repo_of = ref.get("repository", {}) if isinstance(ref, dict) else {}` [NOT RE-READ]
  - C-0818 · audit 2 · low · `src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:1085` · The revert check compares the repository name with exact letter case, so a revert can be missed Evidence: `start = f"Reverts {reader.repo}#{pr}"` [NOT RE-READ]

## [/AGENT]

<!-- issue-template: standard -->
