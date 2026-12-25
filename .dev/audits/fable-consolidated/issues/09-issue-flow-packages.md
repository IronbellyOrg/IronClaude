**Priority:** Medium

## In plain words

Background: The packages behind `/sc:issue`, the issue watcher, the estimate command and the coordinator have four medium and 26 low defects, a call to the wrong Orca program name, and several small functions written two or three times. Three audits of the code base found this; they changed no source file.

What each answer does: No answer needed. A worker can plan and do this work from the steps below.

Risks: if nothing is done, this stays true: four medium defects in the issue pipeline, the issue watcher and the estimate package (a handoff with no way forward, a rate-limit reset that does not reset) with workarounds. If the work is done carelessly, a file that is removed or moved while something still names it breaks tests or an install, so every removal starts with a reference search.

Follow-up of issue 1703 (cleanup audit). It is one of the work areas of the consolidated report of the three audits: [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md).

## [HUMAN]

**TL;DR.** The packages behind `/sc:issue`, the issue watcher, the estimate command and the coordinator have four medium and 26 low defects, a call to the wrong Orca program name, and several small functions written two or three times. **Nobody is asked to decide anything: a worker is asked to plan and fix the findings listed at the end**. Nothing is built or changed yet: the findings come from three audits that changed no source file.

**Priority.** Medium: four medium defects in the issue pipeline, the issue watcher and the estimate package (a handoff with no way forward, a rate-limit reset that does not reset) with workarounds.

**Decisions: 0 open.** N/A: no open decision

*Written 2026-12-25 by an AI agent (Claude Fable 5.2) from the consolidated report of the three audits.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-25, between 02:00 and 05:00 UTC, on a tree whose source files equal `origin/integration` at commit 46dd933c7), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: Each finding in the list is fixed or has a recorded reason why not.
- G2: `superclaude estimate` collection uses the same Orca program as the rest of the product.
- N1: Do not add a project entry for the issue watcher (owner's rule of 2026-12-23).
- N2: Do not change the handoff format.

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours). The full list of findings is at the end of this issue, under "Findings".

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | `src/superclaude/cli/estimate/collect.py:108` runs the bare program name `orca`, while `src/superclaude/cli/sweep/probes.py:68` sets `orca-ide` and says never bare `orca`. | VERIFIED | `sed -n '108p' src/superclaude/cli/estimate/collect.py; sed -n '68p' src/superclaude/cli/sweep/probes.py` |

## What was tried

- **Tried and wrong.** N/A: nothing tried. The three audits only read the code.
- **Rejected.** One issue for all findings of the three audits: rejected, because 1,530 statements do not fit one plan or one pull request (see the consolidated report, section "Work areas").
- **Proposed.** Work through the findings of this one area in one plan and one pull request. Size: medium: 30 code review findings (4 medium) and 5 cross-file items; about 1 to 2 days. Drawback: most statements below grade high were not re-read for the consolidated report, so each must be read in the real file before it is fixed, and some will turn out not to be defects. Rollback: revert the pull request; nothing is changed yet. Effort: N/A: not known: no estimate was run.
- **Steps (the fix approach; a proposal until the owner answers).**
  - Step 1: Fix `issue_pipeline/handoff.py:648`, `issue_watch/cli.py:423`, `issue_watch/dispatch.py:488` and `estimate/active_time.py:75`, each with a test.
  - Step 2: Use `engine.orca.orca_runner` in `estimate/collect.py:108`.
  - Step 3: Check one live reply of `orchestration worker-list --limit 100 --json` and fix `coord_standing/owned.py:128-130` only if the reply has no `page` object.
  - Step 4: Use one parser for the origin URL (`issue_watch/launch.py:379-382`, `estimate/collect.py:41-44`, `sweep/probes.py:1641-1644`) and one subprocess wrapper in `cli/estimate`.
  - Step 5: Fix the low findings.

## Test plan

- Run before and after the change: `uv run pytest tests/issue_pipeline tests/issue_watch tests/estimate tests/coord_watch -q`.
- Run before and after the change: `uv run pytest tests/cli -q -k 'coordinator_standing or estimate'`.
- Each fixed finding of grade high or medium gets one test that fails without the fix. Low and nit findings that only change wording need no new test.
- Before a file is removed, moved or merged: run `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, update every hit in the same change, then run the commands above again.
- After edits under `src/superclaude/{skills,agents,commands,hooks,templates}`: `make sync-dev && make verify-sync`.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `src/superclaude/cli/issue_pipeline/**`, `src/superclaude/cli/issue_watch/**`, `src/superclaude/cli/estimate/**`, `src/superclaude/cli/coord_watch/**`, `src/superclaude/cli/coord_standing/**`, `tests/issue_pipeline/**`, `tests/issue_watch/**`, `tests/estimate/**`, `tests/coord_watch/**`, `tests/cli/test_coordinator_standing_*.py`; keep the diff under 1,500 changed lines (deleted files not counted), or split it and say so in the pull request.
- [areas/09-issue-flow-packages.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/09-issue-flow-packages.md): every statement of this area in full, with evidence. Read only; do not edit the report.
- [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md): the consolidated report, with what was re-read and where the audits disagree.
- Related issues and pull requests: #1703 (the cleanup audit this follows up). #985, #984, #999, #943 open (handoff and claim gaps); #812, #815, #817 open (issue watcher follow-ups); release test rows #1499 and #1500.

## Done when

- [ ] Every statement in the Findings list has one outcome in the pull request description: fixed (with the commit), not a defect (with the line that shows it), or moved to a named follow-up issue. Check: one line per C-number in `gh pr view <number> --repo IronbellyOrg/IronClaude --json body`.
- [ ] Each fixed finding of grade high or medium has a test that fails without the fix and passes with it: `uv run pytest tests/issue_pipeline tests/issue_watch tests/estimate tests/coord_watch -q`.
- [ ] For each file that is removed, moved or merged, the pull request shows the reference search made before the change (`git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`), every hit is updated, and the tests pass afterwards. Removing, moving or merging a file is never a result by itself.
- [ ] Tests, lint and sync pass: `uv run pytest tests/issue_pipeline tests/issue_watch tests/estimate tests/coord_watch -q`, `uv run pytest tests/cli -q -k 'coordinator_standing or estimate'`, `make lint`, `make sync-dev && make verify-sync`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` (the owner's order of 2026-12-25 for these sub-issues was "claiming each of them with full pipeline and the submit flag"), and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built: three audits listed these findings and changed no source file. There is no open decision, so your first output is the plan for the steps above (`/sc:workflow`), then the work itself. Do not redo the audits; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `git fetch origin integration && git log -1 --format=%h origin/integration`: the audits read commit 46dd933c7. If the branch has moved on, find each line by its text, not its number.
2. `sed -n '108p' src/superclaude/cli/estimate/collect.py; sed -n '68p' src/superclaude/cli/sweep/probes.py`: must still show fact F1.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Do not fix findings of another work area, even in a file you already have open: Do not add a project entry for the issue watcher (owner's rule of 2026-12-23). Do not change the handoff format.
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** All findings here except the program name at `estimate/collect.py:108`; the paging claim for `coord_standing/owned.py` needs a live Orca reply.

## Findings

39 statements about 28 files or subjects (audit 1, the cleanup audit of 2026-12-23: 0; audit 2, the code review of 2026-12-25: 34; audit 3, the three-pass cleanup audit of 2026-12-25: 5). The lines below are shortened. The full text of each statement, with the quoted evidence, the cause and the proposed fix, is in [areas/09-issue-flow-packages.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/09-issue-flow-packages.md); find a statement there by its C-number.

Tags: VERIFIED = re-read in the real file for the consolidated report on 2026-12-25. UNVERIFIED = a high finding or a delete, move or merge recommendation that could not be confirmed. NOT RE-READ = taken from the audit as written; read the line before you rely on it.

- `src/superclaude/cli/estimate/active_time.py` (strongest grade: medium; only audit 2 names this file)
  - C-0417 · audit 2 · medium · `src/superclaude/cli/estimate/active_time.py:75` · Events in the same second are ordered by type name, which misfiles human wait as other idle time Evidence: `return sorted(e for e in events if start <= e[0] <= end)` [NOT RE-READ]
- `src/superclaude/cli/issue_pipeline/handoff.py` (strongest grade: medium; only audit 2 names this file)
  - C-0442 · audit 2 · medium · `src/superclaude/cli/issue_pipeline/handoff.py:648` · A failed record write after the start intent is created leaves the handoff with no way forward Evidence: `if not create_start_intent(base, hid):` [NOT RE-READ]
- `src/superclaude/cli/issue_watch/cli.py` (strongest grade: medium; only audit 2 names this file)
  - C-0443 · audit 2 · medium · `src/superclaude/cli/issue_watch/cli.py:423` · reset --rate-limit says the rate limit is cleared but the sweep's own wait file still blocks every repository Evidence: `_save(store, record.reset_rate_limit(doc))` [NOT RE-READ]
- `src/superclaude/cli/issue_watch/dispatch.py` (strongest grade: medium; only audit 2 names this file)
  - C-0444 · audit 2 · medium · `src/superclaude/cli/issue_watch/dispatch.py:488` · The one-hour clamp wait is turned into an account-wide wait one sweep later, against the comment that says it writes nothing Evidence: `if child.reason == "rate_limited":` [NOT RE-READ]
  - C-0541 · audit 2 · low · `src/superclaude/cli/issue_watch/dispatch.py:424` · The sweep picks a repository's config by its Orca name only and never checks that the config belongs to that repository Evidence: `config_path = _config_path(base, repo.name)` [NOT RE-READ]
- `src/superclaude/cli/coord_watch/send.py` (strongest grade: low; only audit 2 names this file)
  - C-0497 · audit 2 · low · `src/superclaude/cli/coord_watch/send.py:80` · send.sender is used only by its own test Evidence: `def sender(ctx: ModuleContext, run_id: str) -> Sender:` [NOT RE-READ]
- `src/superclaude/cli/coord_watch/state.py` (strongest grade: low; only audit 2 names this file)
  - C-0498 · audit 2 · low · `src/superclaude/cli/coord_watch/state.py:153` · Pending slot check misses keys the resend reads Evidence: `and all(isinstance(slot.get(name), kind) for name, kind in _SLOT_TYPES.items())` [NOT RE-READ]
- `src/superclaude/cli/estimate/adapters.py` (strongest grade: low; only audit 2 names this file)
  - C-0502 · audit 2 · low · `src/superclaude/cli/estimate/adapters.py:49` · A timestamp without a time zone is read as the machine's local time Evidence: `return datetime.fromisoformat(text.replace("Z", "+00:00")).timestamp()` [NOT RE-READ]
- `src/superclaude/cli/estimate/classify_paths.py` (strongest grade: low; only audit 2 names this file)
  - C-0503 · audit 2 · low · `src/superclaude/cli/estimate/classify_paths.py:238` · The per pull request path accounting check compares the classifier's output with its own input Evidence: `acc = accounting(part, pr["paths"])` [NOT RE-READ]
  - C-0504 · audit 2 · low · `src/superclaude/cli/estimate/classify_paths.py:258` · A claim whose file list was cut short still gets a firm complex or not-complex word Evidence: `word = structural_word(whole["entry_count"], bool(flags))` [NOT RE-READ]
- `src/superclaude/cli/estimate/collect.py` (strongest grade: low; the code review and the cleanup audit name different faults here; no conflict)
  - Re-read (VERIFIED): Line 108 runs the bare program name `orca`.
  - C-0505 · audit 2 · low · `src/superclaude/cli/estimate/collect.py:365` · A crash during the shadow copy leaves a cut-off file that is never replaced Evidence: `with open(dest, "xb") as handle:` [NOT RE-READ]
  - C-1593 · audit 3 · note · `cli/estimate/collect.py:108` · **FLAG `cli/estimate/collect.py:108`**: runs bare `orca`, against the rule in `sweep/probes.py:68` and the warning in `install_user_setup.py:291-294`. Action: use `engine.orca.orca_runner`. Settled by: running `superclaude estimate` collection on a host where ... [NOT RE-READ]
  - C-1598 · audit 3 · note · `cli/estimate` · **FLAG subprocess wrappers in `cli/estimate`**: three copies (`visibility.py:38`, `survey.py:48`, `collect.py:70`). [NOT RE-READ]
- `src/superclaude/cli/estimate/estimate_table.py` (strongest grade: low; only audit 2 names this file)
  - C-0506 · audit 2 · low · `src/superclaude/cli/estimate/estimate_table.py:46` · The guard against other organization repositories in the shipped table is case-sensitive Evidence: `r"#\d|record_key|IronbellyOrg(?:/|__)(?!IronClaude(?![A-Za-z0-9_.-]))|\.dev/estimation ...` [NOT RE-READ]
- `src/superclaude/cli/estimate/rebuild.py` (strongest grade: low; only audit 2 names this file)
  - C-0507 · audit 2 · low · `src/superclaude/cli/estimate/rebuild.py:174` · A failed finalize leaves pending folders that block every later rebuild Evidence: `sid = build_dataset.finalize(root)` [NOT RE-READ]
- `src/superclaude/cli/estimate/records.py` (strongest grade: low; only audit 2 names this file)
  - C-0508 · audit 2 · low · `src/superclaude/cli/estimate/records.py:80` · Issue-number patterns are defined three times with small differences Evidence: `_BRANCH = re.compile(r"(?:^|[/_-])issue-(\d+)(?!\d)")` [NOT RE-READ]
- `src/superclaude/cli/estimate/survey.py` (strongest grade: low; only audit 2 names this file)
  - C-0509 · audit 2 · low · `src/superclaude/cli/estimate/survey.py:214` · Survey makes one API call per closed issue with no rate budget Evidence: `1 for n in numbers if has_complexity(field_values(gh, repo, n))` [NOT RE-READ]
- `src/superclaude/cli/estimate/visibility.py` (strongest grade: low; only audit 2 names this file)
  - C-0510 · audit 2 · low · `src/superclaude/cli/estimate/visibility.py:99` · Unused helper would write a private repository's name into the committed dataset Evidence: `def write_aggregate_counts(owner_repo, counts, root=ROOT):` [NOT RE-READ]
- `src/superclaude/cli/issue_pipeline/claim_status.py` (strongest grade: low; only audit 2 names this file)
  - C-0536 · audit 2 · low · `src/superclaude/cli/issue_pipeline/claim_status.py:202` · claim-status reports the launch account from the policy before the signed-in account was added Evidence: `launch_account_known=bool(inputs.policy.launch_ids),` [NOT RE-READ]
- `src/superclaude/cli/issue_pipeline/cli.py` (strongest grade: low; only audit 2 names this file)
  - C-0537 · audit 2 · low · `src/superclaude/cli/issue_pipeline/cli.py:61` · A handoff verb that ends blocked, failed or in conflict still exits 0 Evidence: `click.echo(json.dumps(result, sort_keys=True))` [NOT RE-READ]
  - C-0538 · audit 2 · low · `src/superclaude/cli/issue_pipeline/cli.py:325` · A blocked or failed handoff with no claim start time gets a new id on every retry Evidence: `"started_at": claim_started_at or approval_record._now(),` [NOT RE-READ]
- `src/superclaude/cli/issue_pipeline/discover.py` (strongest grade: low; only audit 2 names this file)
  - C-0539 · audit 2 · low · `src/superclaude/cli/issue_pipeline/discover.py:424` · pending-list can end with a Python error instead of a closed refusal word Evidence: `for name in sorted(os.listdir(root)):` [NOT RE-READ]
- `src/superclaude/cli/issue_pipeline/reads.py` (strongest grade: low; only audit 2 names this file)
  - C-0673 · audit 2 · low · Modules reach into each other's private names [NOT RE-READ]
- `src/superclaude/cli/issue_pipeline/stage_steps.py` (strongest grade: low; only audit 2 names this file)
  - C-0540 · audit 2 · low · `src/superclaude/cli/issue_pipeline/stage_steps.py:102` · Two separate parsers of next-steps.md accept different step lines Evidence: `ticked = _BACKTICKED.search(match.group(2))` [NOT RE-READ]
- `src/superclaude/cli/issue_watch/cycle.py` (strongest grade: low; only audit 2 names this file)
  - C-0675 · audit 2 · low · cycle.py holds six unrelated jobs in 3066 lines [NOT RE-READ]
  - C-0676 · audit 2 · low · Small state files are written with a fixed temporary name and no flush to disk [NOT RE-READ]
  - C-0655 · audit 2 · nit · `src/superclaude/cli/issue_watch/cycle.py:1793` · The re-read text says 3 reserved calls; the constant is 4 and paging can need more Evidence: `"""FR-011: G7, G3' and G6' with the 3 reserved calls.` [NOT RE-READ]
- `src/superclaude/cli/issue_watch/generate.py` (strongest grade: low; only audit 2 names this file)
  - C-0542 · audit 2 · low · `src/superclaude/cli/issue_watch/generate.py:39` · The default worktrees folder is one user's home path Evidence: `WORKTREES_DIR = "/home/coder/workspaces/worktrees"` [NOT RE-READ]
  - C-0543 · audit 2 · low · `src/superclaude/cli/issue_watch/generate.py:94` · Leftover approver-list code that nothing in the program uses Evidence: `def argv_user_id(login: str) -> list[str]:` [NOT RE-READ]
- `src/superclaude/cli/issue_watch/github.py` (strongest grade: low; only audit 2 names this file)
  - C-0544 · audit 2 · low · `src/superclaude/cli/issue_watch/github.py:6` · github.py says the repository is a fixed literal, but every call takes a repo with IronClaude as the silent default Evidence: `cursor, the trigger label and the login. The repository is the literal` [NOT RE-READ]
  - C-0674 · audit 2 · low · The same identifier patterns are written many times with different rules [NOT RE-READ]
- `src/superclaude/cli/issue_watch/launch.py` (strongest grade: low; the code review and the cleanup audit name different faults here; no conflict)
  - C-0545 · audit 2 · low · `src/superclaude/cli/issue_watch/launch.py:530` · Launch replies are searched and parsed in stderr, but the runner keeps only the first 500 bytes of stderr Evidence: `for text in (result.stdout, result.stderr):` [NOT RE-READ]
  - C-1594 · audit 3 · note · `issue_watch/launch.py:379-382` · **FLAG origin URL rule**: `issue_watch/launch.py:379-382` and `estimate/collect.py:41-44` accept two URL forms; `sweep/probes.py:1641-1644` accepts four. Action: one parser, one accepted set. Settled by: an owner decision on whether `ssh://` and ... [NOT RE-READ]
  - C-1599 · audit 3 · note · `_project_key` · **FLAG project-folder key and location**: `_project_key` twice, a third form in `coord_standing/evidence.py:105`, and `~/.claude/projects` spelled in five files. [NOT RE-READ]
- `src/superclaude/cli/issue_watch/predicates.py` (strongest grade: low; only audit 2 names this file)
  - C-0546 · audit 2 · low · `src/superclaude/cli/issue_watch/predicates.py:388` · One old same-second pair of approval and label events blocks an issue's approval for good Evidence: `if on_seconds & {_second(e.created_at) for e in appr_off} or on_seconds & {` [NOT RE-READ]
- `src/superclaude/cli/issue_watch/record.py` (strongest grade: low; only audit 2 names this file)
  - C-0547 · audit 2 · low · `src/superclaude/cli/issue_watch/record.py:581` · A dangling DISABLED symlink switches the watcher off while status says it is not disabled Evidence: `mtime = os.stat(self.state_dir / DISABLED_FILE).st_mtime` [NOT RE-READ]
- `tests/issue_watch/test_marker_contract.py` (strongest grade: low; only audit 2 names this file)
  - C-1057 · audit 2 · low · `tests/issue_watch/test_marker_contract.py:24` · Marker contract test reads the real home folder Evidence: `"installed ~/.claude": Path.home() / ".claude",` [NOT RE-READ]
- `src/superclaude/cli/coord_watch/changes.py` (strongest grade: nit; only audit 2 names this file)
  - C-0652 · audit 2 · nit · `src/superclaude/cli/coord_watch/changes.py:331` · Candidate fields agree_count and last_obs_id are written once and never updated Evidence: `"agree_count": 1,` [NOT RE-READ]
- `src/superclaude/cli/coord_standing/owned.py` (strongest grade: note; only audit 3 names this file)
  - Re-read (UNVERIFIED): Lines 126-131 follow a next-page cursor when the reply carries a `page` object. Whether the installed Orca sends one was not checked, as the audit itself says.
  - C-1595 · audit 3 · note · `cli/coord_standing/owned.py:128-130` · **FLAG `cli/coord_standing/owned.py:128-130`**: worker paging stops after page one on a reply without a `page` object; the sweep's copy handles it (`sweep/ledger.py:308-312`). Settled by: one live reply from the installed Orca. [NOT RE-READ]

## [/AGENT]

<!-- issue-template: standard -->
