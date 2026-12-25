**Priority:** Medium

## In plain words

Background: Six small command line packages (asks, observe, engine, evidence, recommend, sweep) have six medium and 34 low defects, one unused settings class, one adapter only a test imports, and seven captured files under `tests/sweep/fixtures/` that no test loads. Three audits of the code base found this; they changed no source file.

What each answer does: No answer needed. A worker can plan and do this work from the steps below.

Risks: if nothing is done, this stays true: six medium defects in the asks ledger and the recommend package (a failed line that blocks the real result, a confidence that is always 1.0) with workarounds. If the work is done carelessly, a file that is removed or moved while something still names it breaks tests or an install, so every removal starts with a reference search.

Follow-up of issue 1703 (cleanup audit). It is one of the work areas of the consolidated report of the three audits: [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md).

## [HUMAN]

**TL;DR.** Six small command line packages (asks, observe, engine, evidence, recommend, sweep) have six medium and 34 low defects, one unused settings class, one adapter only a test imports, and seven captured files under `tests/sweep/fixtures/` that no test loads. **Nobody is asked to decide anything: a worker is asked to plan and fix the findings listed at the end**. Nothing is built or changed yet: the findings come from three audits that changed no source file.

**Priority.** Medium: six medium defects in the asks ledger and the recommend package (a failed line that blocks the real result, a confidence that is always 1.0) with workarounds.

**Decisions: 0 open.** N/A: no open decision

*Written 2026-12-25 by an AI agent (Claude Fable 5.2) from the consolidated report of the three audits.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-25, between 02:00 and 05:00 UTC, on a tree whose source files equal `origin/integration` at commit 46dd933c7), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: Each finding in the list is fixed or has a recorded reason why not.
- G2: Unread test data is connected to a test or removed after a reference search.
- N1: Do not change how Decide answers questions (issues 917 and 1685).
- N2: Do not change the sweep report text (issue 939).

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours). The full list of findings is at the end of this issue, under "Findings".

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | `RecommendConfig` in `src/superclaude/cli/recommend/models.py` is used nowhere. | VERIFIED | `git grep -n -E 'RecommendConfig\|recommend\.models\|recommend/models' -- src tests` |

## What was tried

- **Tried and wrong.** N/A: nothing tried. The three audits only read the code.
- **Rejected.** One issue for all findings of the three audits: rejected, because 1,530 statements do not fit one plan or one pull request (see the consolidated report, section "Work areas").
- **Proposed.** Work through the findings of this one area in one plan and one pull request. Size: medium: 40 code review findings (6 medium) and 9 cleanup items, most of them unread test data; about 2 days. Drawback: most statements below grade high were not re-read for the consolidated report, so each must be read in the real file before it is fixed, and some will turn out not to be defects. Rollback: revert the pull request; nothing is changed yet. Effort: N/A: not known: no estimate was run.
- **Steps (the fix approach; a proposal until the owner answers).**
  - Step 1: Fix the three asks findings (`asks/decide_commands.py:479`, `decision_record.py:382`, `decision_store.py:705`), each with a test.
  - Step 2: Fix the three recommend findings (`recommend/best_model.py:64`, `eval_pipeline.py:51`, `plugin_eval.py:49`).
  - Step 3: Remove `recommend/models.py` or make `commands.py` use it; decide `observe/decision_adapter.py`.
  - Step 4: For each file under `tests/sweep/fixtures/captured-*`: load it in a test or remove it.
  - Step 5: Fix the low findings.

## Test plan

- Run before and after the change: `uv run pytest tests/asks tests/observe tests/engine tests/evidence tests/recommend tests/sweep -q`.
- Each fixed finding of grade high or medium gets one test that fails without the fix. Low and nit findings that only change wording need no new test.
- Before a file is removed, moved or merged: run `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, update every hit in the same change, then run the commands above again.
- After edits under `src/superclaude/{skills,agents,commands,hooks,templates}`: `make sync-dev && make verify-sync`.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `src/superclaude/cli/asks/**`, `src/superclaude/cli/observe/**`, `src/superclaude/cli/engine/**`, `src/superclaude/cli/evidence/**`, `src/superclaude/cli/recommend/**`, `src/superclaude/cli/sweep/**`, `tests/asks/**`, `tests/observe/**`, `tests/engine/**`, `tests/evidence/**`, `tests/recommend/**`, `tests/sweep/**`; keep the diff under 1,500 changed lines (deleted files not counted), or split it and say so in the pull request.
- [areas/10-small-cli-packages.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/10-small-cli-packages.md): every statement of this area in full, with evidence. Read only; do not edit the report.
- [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md): the consolidated report, with what was re-read and where the audits disagree.
- Related issues and pull requests: #1703 (the cleanup audit this follows up). #1758, #1646, #1641, #1277 open (asks and observer bugs); #939 open (sweep output).

## Done when

- [ ] Every statement in the Findings list has one outcome in the pull request description: fixed (with the commit), not a defect (with the line that shows it), or moved to a named follow-up issue. Check: one line per C-number in `gh pr view <number> --repo IronbellyOrg/IronClaude --json body`.
- [ ] Each fixed finding of grade high or medium has a test that fails without the fix and passes with it: `uv run pytest tests/asks tests/observe tests/engine tests/evidence tests/recommend tests/sweep -q`.
- [ ] For each file that is removed, moved or merged, the pull request shows the reference search made before the change (`git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`), every hit is updated, and the tests pass afterwards. Removing, moving or merging a file is never a result by itself.
- [ ] Tests, lint and sync pass: `uv run pytest tests/asks tests/observe tests/engine tests/evidence tests/recommend tests/sweep -q`, `make lint`, `make sync-dev && make verify-sync`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` (the owner's order of 2026-12-25 for these sub-issues was "claiming each of them with full pipeline and the submit flag"), and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built: three audits listed these findings and changed no source file. There is no open decision, so your first output is the plan for the steps above (`/sc:workflow`), then the work itself. Do not redo the audits; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `git fetch origin integration && git log -1 --format=%h origin/integration`: the audits read commit 46dd933c7. If the branch has moved on, find each line by its text, not its number.
2. `git grep -n -E 'RecommendConfig|recommend\.models|recommend/models' -- src tests`: must still show fact F1.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Do not fix findings of another work area, even in a file you already have open: Do not change how Decide answers questions (issues 917 and 1685). Do not change the sweep report text (issue 939).
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** All findings here except the unused settings class.

## Findings

62 statements about 37 files or subjects (audit 1, the cleanup audit of 2026-12-23: 9; audit 2, the code review of 2026-12-25: 44; audit 3, the three-pass cleanup audit of 2026-12-25: 9). The lines below are shortened. The full text of each statement, with the quoted evidence, the cause and the proposed fix, is in [areas/10-small-cli-packages.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/10-small-cli-packages.md); find a statement there by its C-number.

Tags: VERIFIED = re-read in the real file for the consolidated report on 2026-12-25. UNVERIFIED = a high finding or a delete, move or merge recommendation that could not be confirmed. NOT RE-READ = taken from the audit as written; read the line before you rely on it.

- `src/superclaude/cli/recommend/models.py` (strongest grade: delete candidate; audits 1 and 3 disagree: audit 1 says delete, audit 3 says look at)
  - Re-read (VERIFIED): Search for `RecommendConfig`, `recommend.models` and `recommend/models`: 0 hits; no file in `cli/recommend/` imports it.
  - C-0006 · audit 1 · delete candidate · unused settings class; recommend/commands.py:25-26,307 defines its own paths (grep: 0 outside references, pattern: "RecommendConfig") [VERIFIED]
  - C-1218 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: dead data class; the commands keep their own default paths. Action: delete the file, or make `commands.py` use it so the paths live in one place. Not marked DELETE because my own grep of `src/` was limited to `cli/recommend`. (full ... [NOT RE-READ]
- `src/superclaude/cli/asks/decide_commands.py` (strongest grade: medium; only audit 2 names this file)
  - C-0391 · audit 2 · medium · `src/superclaude/cli/asks/decide_commands.py:479` · Routing a run folder before result.json exists records a failed decided line that blocks the real result for that attempt Evidence: `done = _decided(` [NOT RE-READ]
  - C-0472 · audit 2 · low · `src/superclaude/cli/asks/decide_commands.py:494` · The decided line with route answer is written before the reply text is built, so a refused reply leaves a durable answer route and exit 3 Evidence: `reply = dd.reply_text(` [NOT RE-READ]
  - C-0473 · audit 2 · low · `src/superclaude/cli/asks/decide_commands.py:946` · shadow-record's once-per-ask-hash check is a read then an append with no lock Evidence: `held = handle.read()` [NOT RE-READ]
- `src/superclaude/cli/asks/decision_record.py` (strongest grade: medium; only audit 2 names this file)
  - C-0392 · audit 2 · medium · `src/superclaude/cli/asks/decision_record.py:382` · A deeply nested ledger line raises RecursionError out of validate_line and breaks every read and append of that source Evidence: `event = json.loads(text) except ValueError:` [NOT RE-READ]
  - C-0677 · audit 2 · low · Parsing of untrusted JSON catches different exception sets in different modules [NOT RE-READ]
- `src/superclaude/cli/asks/decision_store.py` (strongest grade: medium; only audit 2 names this file)
  - C-0393 · audit 2 · medium · `src/superclaude/cli/asks/decision_store.py:705` · A reused worktree name with no ledger yet reads as missing_source because a retired worktree's mirror has the same name Evidence: `and coordinator.mirrors_of(source.name)` [NOT RE-READ]
  - C-0476 · audit 2 · low · `src/superclaude/cli/asks/decision_store.py:522` · Acknowledgement offsets from before a repair stay in force after the file shrinks Evidence: `if p.offset in torn or any(low <= p.offset < high for low, high in repaired)` [NOT RE-READ]
- `src/superclaude/cli/observe/decision_adapter.py` (strongest grade: medium; audits 1 and 3 agree (both ask for a look))
  - C-1203 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: the module is imported only by its own test; no production code path (CLI command, entry point, skill script, hook) reaches it. Action: the owner confirms the dashboard of issue 989 is still planned. If yes, keep it as declared ... [NOT RE-READ]
  - C-0207 · audit 1 · look at · Future dashboard adapter; no production code imports it, only `tests/observe/test_decision_adapter.py:21`. [NOT RE-READ]
- `src/superclaude/cli/recommend/best_model.py` (strongest grade: medium; only audit 2 names this file)
  - C-0446 · audit 2 · medium · `src/superclaude/cli/recommend/best_model.py:64` · Confidence is always 1.0 for a two-model panel Evidence: `return min(1.0, abs(runner_val - win_val) / spread)` [NOT RE-READ]
- `src/superclaude/cli/recommend/eval_pipeline.py` (strongest grade: medium; only audit 2 names this file)
  - C-0447 · audit 2 · medium · `src/superclaude/cli/recommend/eval_pipeline.py:51` · Missing run outputs are graded as empty text and still produce a best model Evidence: `text = out.read_text(encoding="utf-8") if out.exists() else ""` [NOT RE-READ]
  - C-0589 · audit 2 · low · `src/superclaude/cli/recommend/eval_pipeline.py:109` · Row key is used in a file path without validation Evidence: `out_path = eval_runs_dir / f"row-{key}-results.json"` [NOT RE-READ]
  - C-0590 · audit 2 · low · `src/superclaude/cli/recommend/eval_pipeline.py:117` · Result patch is skipped silently when the cache row is missing Evidence: `if row is not None:` [NOT RE-READ]
- `src/superclaude/cli/recommend/plugin_eval.py` (strongest grade: medium; only audit 2 names this file)
  - C-0448 · audit 2 · medium · `src/superclaude/cli/recommend/plugin_eval.py:49` · Plugin precondition with a missing field passes instead of failing closed Evidence: `return check_mcp_server_installed(precondition.get("server", "")) return ...` [NOT RE-READ]
- `tests/sweep/fixtures/captured-tab-map-1.json` (strongest grade: medium; audits 1 and 3 agree (both ask for a look))
  - C-1551 · audit 3 · medium · FLAG: STRUCTURAL ISSUE (unread fixture). Action: either add one small test that pins the join the notes describe (the `file_name` of tab-map `<n>` equals `dispatch.assigneePaneKey` of `captured-worker-show-<n>.json` with `:` replaced by `+`), which would make ... [NOT RE-READ]
  - C-0319 · audit 1 · look at · capture evidence; no test loads it, only `tests/sweep/fixtures/SOURCES.md:37` names it. [NOT RE-READ]
- `tests/sweep/fixtures/captured-tab-map-2.json` (strongest grade: medium; audits 1 and 3 agree (both ask for a look))
  - C-1552 · audit 3 · medium · FLAG: STRUCTURAL ISSUE (unread fixture). Same action as file 1: decide for all five at once (pin with a join test, or delete with their `SOURCES.md` rows). (full profile: `.claude-audit/pass2/batch-19.md`) [NOT RE-READ]
  - C-0320 · audit 1 · look at · capture evidence; no test loads it, only `tests/sweep/fixtures/SOURCES.md:38` names it. [NOT RE-READ]
- `tests/sweep/fixtures/captured-tab-map-3.json` (strongest grade: medium; audits 1 and 3 agree (both ask for a look))
  - C-1553 · audit 3 · medium · FLAG: STRUCTURAL ISSUE (unread fixture). Same group decision as file 1. (full profile: `.claude-audit/pass2/batch-19.md`) [NOT RE-READ]
  - C-0321 · audit 1 · look at · capture evidence; no test loads it, only `tests/sweep/fixtures/SOURCES.md:39` names it. [NOT RE-READ]
- `tests/sweep/fixtures/captured-tab-map-4.json` (strongest grade: medium; audits 1 and 3 agree (both ask for a look))
  - C-1554 · audit 3 · medium · FLAG: STRUCTURAL ISSUE (unread fixture). Same group decision as file 1. (full profile: `.claude-audit/pass2/batch-19.md`) [NOT RE-READ]
  - C-0322 · audit 1 · look at · capture evidence; no test loads it, only `tests/sweep/fixtures/SOURCES.md:40` names it. [NOT RE-READ]
- `tests/sweep/fixtures/captured-tab-map-5.json` (strongest grade: medium; audits 1 and 3 agree (both ask for a look))
  - C-1555 · audit 3 · medium · FLAG: STRUCTURAL ISSUE (unread fixture). Same group decision as file 1. (full profile: `.claude-audit/pass2/batch-19.md`) [NOT RE-READ]
  - C-0323 · audit 1 · look at · capture evidence; no test loads it, only `tests/sweep/fixtures/SOURCES.md:41` names it. [NOT RE-READ]
- `tests/sweep/fixtures/captured-worktree-current.json` (strongest grade: medium; audits 1 and 3 agree (both ask for a look))
  - C-1556 · audit 3 · medium · FLAG: STRUCTURAL ISSUE (unread fixture) + STALE (old project id). Action: delete it with its `SOURCES.md:34` row, or add a test that reads it. If kept as evidence, add a line in `SOURCES.md` saying the project id is the pre-override value. Not DELETE without ... [NOT RE-READ]
  - C-0324 · audit 1 · look at · captured Orca reply; only reference is tests/sweep/fixtures/SOURCES.md:34; grep found no test loading it. [NOT RE-READ]
- `tests/sweep/fixtures/captured-worktree-list.json` (strongest grade: medium; audits 1 and 3 agree (both ask for a look))
  - C-1557 · audit 3 · medium · FLAG: STRUCTURAL ISSUE (unread fixture) + STALE (old project id). Same action as `captured-worktree-current.json`; decide the two together. (full profile: `.claude-audit/pass2/batch-19.md`) [NOT RE-READ]
  - C-0325 · audit 1 · look at · captured Orca reply; only references are tests/sweep/fixtures/SOURCES.md:12 and :33; no test loads it. [NOT RE-READ]
- `src/superclaude/cli/asks/decision_ingest.py` (strongest grade: low; only audit 2 names this file)
  - C-0474 · audit 2 · low · `src/superclaude/cli/asks/decision_ingest.py:221` · asked_code reads and validates the whole destination ledger once per relayed ask Evidence: `for event in read_source(dest).events:` [NOT RE-READ]
  - C-0475 · audit 2 · low · `src/superclaude/cli/asks/decision_ingest.py:1075` · The transcript cursor never drops entries for transcripts that are gone, and the whole file is rewritten for each changed transcript Evidence: `return {k: v for k, v in listed.items() if _entry_ok(v)}` [NOT RE-READ]
  - C-0651 · audit 2 · nit · `src/superclaude/cli/asks/decision_ingest.py:729` · Comments cite line numbers that no longer match the code Evidence: `CURSOR_FOLDER = "asks" # the asks module's folder under engine_dir ...` [NOT RE-READ]
- `src/superclaude/cli/engine/orca.py` (strongest grade: low; only audit 2 names this file)
  - C-0500 · audit 2 · low · `src/superclaude/cli/engine/orca.py:107` · Engine Orca resolver falls back to bare orca, which the sweep forbids Evidence: `for name in (configured,) if configured else ("orca-ide", "orca"):` [NOT RE-READ]
  - C-0694 · audit 2 · low · Orca calling and paging logic is copied in four places [NOT RE-READ]
- `src/superclaude/cli/engine/worker.py` (strongest grade: low; only audit 2 names this file)
  - C-0501 · audit 2 · low · `src/superclaude/cli/engine/worker.py:263` · end_group can return while the process group is still alive Evidence: `Returns only when no process of the group is left, so the caller can keep the lock ...` [NOT RE-READ]
- `src/superclaude/cli/evidence/secrets.py` (strongest grade: low; only audit 2 names this file)
  - C-0668 · audit 2 · low · Three separate secret-pattern lists exist [NOT RE-READ]
- `src/superclaude/cli/evidence/spool.py` (strongest grade: low; only audit 2 names this file)
  - C-0524 · audit 2 · low · `src/superclaude/cli/evidence/spool.py:291` · Every capture without --attempt leaves a lock file and a record file behind for good Evidence: `path = self.dir / f".{self.identity.key()}.lock"` [NOT RE-READ]
- `src/superclaude/cli/observe/collector.py` (strongest grade: low; only audit 2 names this file)
  - C-0550 · audit 2 · low · `src/superclaude/cli/observe/collector.py:460` · The collector thread has no guard: any unexpected exception in a cycle stops polling without a visible error Evidence: `result = self.run_once()` [NOT RE-READ]
- `src/superclaude/cli/observe/keys.py` (strongest grade: low; only audit 2 names this file)
  - C-0551 · audit 2 · low · `src/superclaude/cli/observe/keys.py:172` · After end of file on the terminal the key reader returns at once, so the main loop spins without waiting Evidence: `if not data:` [NOT RE-READ]
- `src/superclaude/cli/observe/parse.py` (strongest grade: low; only audit 2 names this file)
  - C-0552 · audit 2 · low · `src/superclaude/cli/observe/parse.py:242` · An oversized integer timestamp from Orca raises OverflowError and silently ends the observer's polling thread Evidence: `number = float(value)` [NOT RE-READ]
- `src/superclaude/cli/observe/sweepfile.py` (strongest grade: low; only audit 2 names this file)
  - C-0553 · audit 2 · low · `src/superclaude/cli/observe/sweepfile.py:239` · Symlink detection uses hard-coded Linux errno numbers Evidence: `if exc.errno in (40, 31):` [NOT RE-READ]
- `src/superclaude/cli/recommend/cache.py` (strongest grade: low; only audit 2 names this file)
  - C-0586 · audit 2 · low · `src/superclaude/cli/recommend/cache.py:86` · Cache surface hash includes machine-specific paths while the cache file is tracked in git Evidence: `matches.extend(f"installed:{p.as_posix()}" for p in root.glob(pattern))` [NOT RE-READ]
  - C-0587 · audit 2 · low · `src/superclaude/cli/recommend/cache.py:127` · Cache loader raises on a YAML file that is not a mapping Evidence: `if data.get("surface_hash") == surface_hash:` [NOT RE-READ]
- `src/superclaude/cli/recommend/commands.py` (strongest grade: low; only audit 2 names this file)
  - C-0588 · audit 2 · low · `src/superclaude/cli/recommend/commands.py:105` · Bad JSON on the cache put option ends in a traceback Evidence: `row = json.loads(row_json)` [NOT RE-READ]
- `src/superclaude/cli/sweep/asks.py` (strongest grade: low; only audit 2 names this file)
  - C-0641 · audit 2 · low · `src/superclaude/cli/sweep/asks.py:123` · Ask detection rescans the rest of the transcript for every record Evidence: `if any(_is_human_reply(r) for r in records[last + 1 :]):` [NOT RE-READ]
- `src/superclaude/cli/sweep/classify.py` (strongest grade: low; only audit 2 names this file)
  - C-0642 · audit 2 · low · `src/superclaude/cli/sweep/classify.py:296` · Stalled (proved) and fenced rules can never match Evidence: `and orca.worker_done_seen is False` [NOT RE-READ]
  - C-0662 · audit 2 · nit · `src/superclaude/cli/sweep/classify.py:611` · Fallback evidence text names eight rules; there are more now Evidence: `evidence = f"no rule 1 to 8 matched ({seen}; person_started {row.person_started})"` [NOT RE-READ]
- `src/superclaude/cli/sweep/ledger.py` (strongest grade: low; only audit 2 names this file)
  - C-0643 · audit 2 · low · `src/superclaude/cli/sweep/ledger.py:171` · Ledger build indexes Run rows without checking their shape or id Evidence: `run_id = run["id"]` [NOT RE-READ]
  - C-0644 · audit 2 · low · `src/superclaude/cli/sweep/ledger.py:254` · Ledger Orca call catches two exception types only Evidence: `except FileNotFoundError:` [NOT RE-READ]
  - C-0645 · audit 2 · low · `src/superclaude/cli/sweep/ledger.py:499` · One serial Orca call per Run ever kept on every ledger build Evidence: `_call(runner, ["orchestration", "task-list", "--run", run["id"], "--json"]),` [NOT RE-READ]
- `src/superclaude/cli/sweep/pr_source.py` (strongest grade: low; only audit 2 names this file)
  - C-0646 · audit 2 · low · `src/superclaude/cli/sweep/pr_source.py:28` · One repository name is hardcoded in installed package code Evidence: `WATCHED_REPO = "ironbellyorg/ironclaude"` [NOT RE-READ]
- `src/superclaude/cli/sweep/probes.py` (strongest grade: low; only audit 2 names this file)
  - C-0647 · audit 2 · low · `src/superclaude/cli/sweep/probes.py:2164` · One timeout value reused for several git calls of a worktree read Evidence: `timeout = budget.call_timeout()` [NOT RE-READ]
  - C-0648 · audit 2 · low · `src/superclaude/cli/sweep/probes.py:3368` · Every transcript file of each project folder is read on every tick Evidence: `for file_name in files:` [NOT RE-READ]
  - C-0695 · audit 2 · low · probes.py is one 3,400 line module and the sweep and watcher import each other [NOT RE-READ]
  - C-0664 · audit 2 · nit · `src/superclaude/cli/sweep/probes.py:2498` · Quadratic identity scan to list removed workers Evidence: `removed = [w for w in workers if not any(w is a for a in admitted)]` [NOT RE-READ]
- `tests/sweep/conftest.py` (strongest grade: low; only audit 2 names this file)
  - C-1075 · audit 2 · low · `tests/sweep/conftest.py:157` · Shared Orca fake skips its argument check if the checker is renamed Evidence: `check = getattr(probes, "check_orca_argv", None)` [NOT RE-READ]
- `src/superclaude/cli/asks/commands.py` (strongest grade: nit; only audit 2 names this file)
  - C-0650 · audit 2 · nit · `src/superclaude/cli/asks/commands.py:293` · The check command's size cap counts characters, not bytes Evidence: `raw = sys.stdin.read(CHECK_MAX_BYTES + 1)` [NOT RE-READ]
- `src/superclaude/cli/engine/cli.py` (strongest grade: nit; only audit 2 names this file)
  - C-0653 · audit 2 · nit · `src/superclaude/cli/engine/cli.py:62` · Workspace tick reports nothing_due when projects failed or were skipped Evidence: `"ran" if any(p.status == "ran" for p in result.projects) else "nothing_due"` [NOT RE-READ]
- `src/superclaude/cli/recommend/prompts.py` (strongest grade: nit; only audit 2 names this file)
  - C-0656 · audit 2 · nit · `src/superclaude/cli/recommend/prompts.py:23` · Comment gives a key range that does not exist Evidence: `# are eval-backed (iteration-1 evals 1,2,3,6); keys 5-10 are surface-derived` [NOT RE-READ]
- `src/superclaude/cli/sweep/contract.py` (strongest grade: nit; only audit 2 names this file)
  - C-0663 · audit 2 · nit · `src/superclaude/cli/sweep/contract.py:50` · Watcher contract list omits the lifecycle field the watcher reads Evidence: `WATCH_CONSUMED_FIELDS = (` [NOT RE-READ]
- `tests/sweep/test_probes_allowlist.py` (strongest grade: nit; only audit 2 names this file)
  - C-1088 · audit 2 · nit · `tests/sweep/test_probes_allowlist.py:1575` · Second half of the assertion can never matter Evidence: `assert elapsed == 90.0 and elapsed < 120` [NOT RE-READ]

## [/AGENT]

<!-- issue-template: standard -->
