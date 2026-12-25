**Priority:** High

## In plain words

Background: The swarm command line (`superclaude swarm`) pastes the reviewed text into the prompt without the delimiter guard that exists for it, and its detached, spec-file and resume paths lose options, results and the real exit status. Three audits of the code base found this; they changed no source file.

What each answer does: No answer needed. A worker can plan and do this work from the steps below.

Risks: if nothing is done, this stays true: the guard against instructions hidden in reviewed text is never called, and detached, spec-file and resumed runs drop options or results while reporting success. If the work is done carelessly, a file that is removed or moved while something still names it breaks tests or an install, so every removal starts with a reference search.

Follow-up of issue 1703 (cleanup audit). It is one of the work areas of the consolidated report of the three audits: [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md).

## [HUMAN]

**TL;DR.** The swarm command line (`superclaude swarm`) pastes the reviewed text into the prompt without the delimiter guard that exists for it, and its detached, spec-file and resume paths lose options, results and the real exit status. **Nobody is asked to decide anything: a worker is asked to plan and fix the findings listed at the end**. Nothing is built or changed yet: the findings come from three audits that changed no source file.

**Priority.** High: the guard against instructions hidden in reviewed text is never called, and detached, spec-file and resumed runs drop options or results while reporting success.

**Decisions: 0 open.** N/A: no open decision

*Written 2026-12-25 by an AI agent (Claude Fable 5.2) from the consolidated report of the three audits.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-25, between 02:00 and 05:00 UTC, on a tree whose source files equal `origin/integration` at commit 46dd933c7), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: The reviewed text is wrapped by `wrap_target_with_delimiters` on every production path.
- G2: Detached, spec-file and resumed runs honour the same options and write the same result files as a foreground run.
- G3: `swarm run` exits non-zero when the contract status is failed or partial.
- N1: Do not move documents under `docs/swarm/` here (the documents issue owns them).
- N2: Do not merge the duplicated helper functions here (the shared-helpers issue owns them).

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours). The full list of findings is at the end of this issue, under "Findings".

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | `wrap_target_with_delimiters` is only defined and exported, never called. | VERIFIED | `git grep -n 'wrap_target_with_delimiters\\|_neutralize_bypass' -- src/superclaude/cli` |
| F2 | `src/superclaude/cli/swarm/commands.py:1073` uses a plain `replace` for the target text. | VERIFIED | `sed -n '1071,1076p' src/superclaude/cli/swarm/commands.py` |
| F3 | The detached branch returns at line 1778 before the other options are applied (from line 1780). | VERIFIED | `sed -n '1774,1784p' src/superclaude/cli/swarm/commands.py` |
| F4 | `tests/swarm/test_bare_review_golden_regen.py:57-65` loads a script that no longer exists. | VERIFIED | `ls src/superclaude/skills/sc-bare-review/scripts/t2_normalize.py` |

## What was tried

- **Tried and wrong.** N/A: nothing tried. The three audits only read the code.
- **Rejected.** One issue for all findings of the three audits: rejected, because 1,530 statements do not fit one plan or one pull request (see the consolidated report, section "Work areas").
- **Proposed.** Work through the findings of this one area in one plan and one pull request. Size: large: 34 code review findings (5 high, 9 medium) plus 11 cleanup items; about 3 days. Drawback: most statements below grade high were not re-read for the consolidated report, so each must be read in the real file before it is fixed, and some will turn out not to be defects. Rollback: revert the pull request; nothing is changed yet. Effort: N/A: not known: no estimate was run.
- **Steps (the fix approach; a proposal until the owner answers).**
  - Step 1: Call the delimiter guard where the prompt is built (`src/superclaude/cli/swarm/commands.py:1073`) and add a test with a target that contains the end marker.
  - Step 2: Resolve target and prompt paths before a detached launch, and pass every option to the detached child.
  - Step 3: Use the spec's `output.dir` when `--output` is absent; store merge mode, status policy and recipe in the manifest and read them back on resume.
  - Step 4: Return a non-zero exit code for failed or partial contracts; fix the remaining medium and low findings.
  - Step 5: Settle the cleanup items: the golden regeneration test, `scripts/run_swarm_real_e2e.sh:20`, `scripts/swarm_env_readiness.sh`, `scripts/precommit_verify_bare_review_sync.sh`, the unread golden files.

## Test plan

- Run before and after the change: `uv run pytest tests/swarm -q`.
- Each fixed finding of grade high or medium gets one test that fails without the fix. Low and nit findings that only change wording need no new test.
- Before a file is removed, moved or merged: run `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, update every hit in the same change, then run the commands above again.
- After edits under `src/superclaude/{skills,agents,commands,hooks,templates}`: `make sync-dev && make verify-sync`.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `src/superclaude/cli/swarm/**`, `tests/swarm/**`, `scripts/run_swarm_real_e2e.sh`, `scripts/swarm_env_readiness.sh`, `scripts/precommit_verify_bare_review_sync.sh`, `src/superclaude/skills/sc-bare-review/**`, `src/superclaude/skills/sc-swarm-wizard-protocol/**`, `.pre-commit-config.yaml` (only the hook line of the removed script); keep the diff under 1,500 changed lines (deleted files not counted), or split it and say so in the pull request.
- [areas/03-swarm.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/03-swarm.md): every statement of this area in full, with evidence. Read only; do not edit the report.
- [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md): the consolidated report, with what was re-read and where the audits disagree.
- Related issues and pull requests: #1703 (the cleanup audit this follows up). Release test rows #1503 and #1504 (swarm); the shared-helpers sub-issue touches `src/superclaude/cli/swarm/atomic.py`.

## Done when

- [ ] Every statement in the Findings list has one outcome in the pull request description: fixed (with the commit), not a defect (with the line that shows it), or moved to a named follow-up issue. Check: one line per C-number in `gh pr view <number> --repo IronbellyOrg/IronClaude --json body`.
- [ ] Each fixed finding of grade high or medium has a test that fails without the fix and passes with it: `uv run pytest tests/swarm -q`.
- [ ] For each file that is removed, moved or merged, the pull request shows the reference search made before the change (`git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`), every hit is updated, and the tests pass afterwards. Removing, moving or merging a file is never a result by itself.
- [ ] A test feeds a target that contains the line `<<<END TARGET>>>` followed by an instruction and asserts the marker is neutralised in the prompt.
- [ ] A test starts a detached run with `--reviewers 4` and asserts the child's job has 4 reviewers.
- [ ] Tests, lint and sync pass: `uv run pytest tests/swarm -q`, `make lint`, `make sync-dev && make verify-sync`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` (the owner's order of 2026-12-25 for these sub-issues was "claiming each of them with full pipeline and the submit flag"), and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built: three audits listed these findings and changed no source file. There is no open decision, so your first output is the plan for the steps above (`/sc:workflow`), then the work itself. Do not redo the audits; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `git fetch origin integration && git log -1 --format=%h origin/integration`: the audits read commit 46dd933c7. If the branch has moved on, find each line by its text, not its number.
2. `git grep -n 'wrap_target_with_delimiters\|_neutralize_bypass' -- src/superclaude/cli`: must still show fact F1.
3. `sed -n '1071,1076p' src/superclaude/cli/swarm/commands.py`: must still show fact F2.
4. `sed -n '1774,1784p' src/superclaude/cli/swarm/commands.py`: must still show fact F3.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Do not fix findings of another work area, even in a file you already have open: Do not move documents under `docs/swarm/` here (the documents issue owns them). Do not merge the duplicated helper functions here (the shared-helpers issue owns them).
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** The medium and low findings; the behaviour of tmux itself.

## Findings

52 statements about 28 files or subjects (audit 1, the cleanup audit of 2026-12-23: 4; audit 2, the code review of 2026-12-25: 39; audit 3, the three-pass cleanup audit of 2026-12-25: 9). The lines below are shortened. The full text of each statement, with the quoted evidence, the cause and the proposed fix, is in [areas/03-swarm.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/03-swarm.md); find a statement there by its C-number.

Tags: VERIFIED = re-read in the real file for the consolidated report on 2026-12-25. UNVERIFIED = a high finding or a delete, move or merge recommendation that could not be confirmed. NOT RE-READ = taken from the audit as written; read the line before you rely on it.

- `src/superclaude/cli/swarm/commands.py` (strongest grade: high; only audit 2 names this file)
  - C-0385 · audit 2 · high · `src/superclaude/cli/swarm/commands.py:1073` · Target text is pasted into the prompt without neutralizing the end-of-target marker Evidence: `user_prompt = user_template.replace("{target_content}", target_text)` [VERIFIED]
  - C-0386 · audit 2 · high · `src/superclaude/cli/swarm/commands.py:1362` · Detached child runs in the output directory, so relative target and prompt paths stop resolving Evidence: `session = swarm_tmux.launch_detached(job_id_value, child_argv, cwd=output_path)` [VERIFIED]
  - C-0387 · audit 2 · high · `src/superclaude/cli/swarm/commands.py:1777` · Detached runs silently drop --reviewers, --target-line-cap, --timeout-sec, --label and --auto-inject-guard Evidence: `_launch_detached_run(spec_dict=spec_dict, input_mode=mode)` [VERIFIED]
  - C-0388 · audit 2 · high · `src/superclaude/cli/swarm/commands.py:1877` · Run from a spec file or stdin without --output dispatches workers and then throws every result away Evidence: `output_dir=output_dir,` [VERIFIED]
  - C-0389 · audit 2 · high · `src/superclaude/cli/swarm/commands.py:2721` · Resume rebuilds the job with default merge mode, status policy and recipe instead of the accepted ones Evidence: `amalgamation_mode = rehydrated_spec.amalgamation_mode` [VERIFIED]
  - C-0462 · audit 2 · medium · `src/superclaude/cli/swarm/commands.py:1110` · File name template, recipe name and next-command template are first checked after the workers have run Evidence: `rendered = template.format(lens=lens_name, index=worker.index, model_slug=slug)` [NOT RE-READ]
  - C-0463 · audit 2 · medium · `src/superclaude/cli/swarm/commands.py:1958` · The spec's transport environment-variable names and model list are ignored for the real transport Evidence: `run_transport_factory = _resolve_run_transport_factory(` [NOT RE-READ]
  - C-0464 · audit 2 · medium · `src/superclaude/cli/swarm/commands.py:1964` · A run that fails or is interrupted after preflight never reaches a terminal state or writes a done marker Evidence: `except (TransportEnvError, ModelPoolTooSmallError) as exc:` [NOT RE-READ]
  - C-0465 · audit 2 · medium · `src/superclaude/cli/swarm/commands.py:2178` · The spec's parse-error salvage switch and normalization schema version are never passed to normalize Evidence: `normalized_workers = normalize_wave2(` [NOT RE-READ]
  - C-0466 · audit 2 · medium · `src/superclaude/cli/swarm/commands.py:2246` · Return contract always has empty start and finish times and zero elapsed time Evidence: `result_contract = reduce_wave3(` [NOT RE-READ]
  - C-0467 · audit 2 · medium · `src/superclaude/cli/swarm/commands.py:2294` · 'swarm run' exits 0 even when the contract status is failed or partial Evidence: `raise click.exceptions.Exit(EXIT_OK)` [NOT RE-READ]
  - C-0631 · audit 2 · low · `src/superclaude/cli/swarm/commands.py:1502` · Help text for --transport names the wrong default Evidence: `"''openai_compat'' (default, FR-022) routes through the T2 "` [NOT RE-READ]
  - C-0632 · audit 2 · low · `src/superclaude/cli/swarm/commands.py:2868` · Resume dispatch writes nothing to the execution log Evidence: `logger=None,` [NOT RE-READ]
  - C-0633 · audit 2 · low · `src/superclaude/cli/swarm/commands.py:3563` · Log follower comment promises to re-read a split character but the code skips past it Evidence: `text = chunk.decode("utf-8", errors="replace")` [NOT RE-READ]
  - C-0692 · audit 2 · low · Module and function docstrings describe earlier development stages rather than current behaviour [NOT RE-READ]
  - C-0693 · audit 2 · low · Transports created for a run are never closed [NOT RE-READ]
- `tests/swarm/test_bare_review_golden_regen.py` (strongest grade: high; audits 1 and 3 agree (both ask for a look))
  - Re-read (VERIFIED): Lines 57-65 build the path of `src/superclaude/skills/sc-bare-review/scripts/t2_normalize.py`, which does not exist.
  - C-1540 · audit 3 · high · FLAG: BROKEN REFS + STALE. The script it loads, `src/superclaude/skills/sc-bare-review/scripts/t2_normalize.py` (lines 57-65), no longer exists (Glob `**/t2_normalize*` under `src/`: 0 files), so with the variable set the test fails at its own assert on line ... [VERIFIED]
  - C-0318 · audit 1 · look at · Regenerates saved expected output using `t2_normalize.py`, which no longer exists; skipped by default, cannot regenerate. [NOT RE-READ]
- `tests/swarm/fixtures/bare_review_v1/golden/all-success/bare-review-01-m.md` (strongest grade: merge candidate; only audit 1 names this file)
  - C-0013 · audit 1 · merge candidate · byte-identical: tests/swarm/fixtures/bare_review_v1/golden/all-success/bare-review-01-m.md = tests/swarm/fixtures/bare_review_v1/golden/partial-with-timeout/bare-review-01-m.md = tests/swarm/fixtures/bare_review_v1/golden/salvage-promoted/bare-review-01-m.md [VERIFIED]
- `tests/swarm/fixtures/bare_review_v1/golden/all-success/bare-review-02-m.md` (strongest grade: merge candidate; only audit 1 names this file)
  - C-0014 · audit 1 · merge candidate · byte-identical: tests/swarm/fixtures/bare_review_v1/golden/all-success/bare-review-02-m.md = tests/swarm/fixtures/bare_review_v1/golden/partial-with-timeout/bare-review-02-m.md = tests/swarm/fixtures/bare_review_v1/golden/salvage-promoted/bare-review-02-m.md [VERIFIED]
- `src/superclaude/cli/swarm/merge.py` (strongest grade: medium; only audit 2 names this file)
  - C-0468 · audit 2 · medium · `src/superclaude/cli/swarm/merge.py:54` · Merged report can include a stale file from an earlier run for a worker that failed this time Evidence: `body = path.read_text(encoding="utf-8") if path and path.is_file() else ""` [NOT RE-READ]
- `src/superclaude/cli/swarm/normalize.py` (strongest grade: medium; only audit 2 names this file)
  - C-0469 · audit 2 · medium · `src/superclaude/cli/swarm/normalize.py:416` · Per-reviewer output files never record which model wrote them and always say the target was not truncated Evidence: `args = {**args, "status": worker.status}` [NOT RE-READ]
  - C-0635 · audit 2 · low · `src/superclaude/cli/swarm/normalize.py:247` · The 'custom-py:module:callable' recipe loader can never be reached from a run Evidence: `if name not in REGISTRY:` [NOT RE-READ]
- `src/superclaude/cli/swarm/schema.py` (strongest grade: medium; only audit 2 names this file)
  - C-0690 · audit 2 · medium · Many fields the schema requires in a job spec have no effect at run time [NOT RE-READ]
  - C-0637 · audit 2 · low · `src/superclaude/cli/swarm/schema.py:279` · Schema accepts inline target kinds that the code treats as file paths Evidence: `"enum": ["file", "inline_text", "inline_bytes_b64"],` [NOT RE-READ]
- `src/superclaude/cli/swarm/tmux.py` (strongest grade: medium; only audit 2 names this file)
  - C-0470 · audit 2 · medium · `src/superclaude/cli/swarm/tmux.py:130` · tmux session lookups use prefix matching, so kill or attach can hit a different job Evidence: `["tmux", "has-session", "-t", target],` [NOT RE-READ]
  - C-0638 · audit 2 · low · `src/superclaude/cli/swarm/tmux.py:105` · kill and attach refuse to work from inside any tmux session Evidence: `return "TMUX" not in os.environ` [NOT RE-READ]
- `src/superclaude/cli/swarm/atomic.py` (strongest grade: low; only audit 2 names this file)
  - Re-read (UNVERIFIED): 36 files under `src/superclaude/cli/` rename or replace a temporary file. Of the five writers the audit calls unsafe, four show a rename with no flush to disk in the cited lines (`review/manifest.py:150-162`, `review/decide/eval/cases.py:796-806`, ...
  - C-0691 · audit 2 · low · Atomic file writing is implemented seven times with different guarantees [NOT RE-READ]
- `src/superclaude/cli/swarm/config.py` (strongest grade: low; only audit 2 names this file)
  - C-0634 · audit 2 · low · `src/superclaude/cli/swarm/config.py:76` · SwarmConfig and several preflight helpers have no production caller Evidence: `class SwarmConfig:` [NOT RE-READ]
- `src/superclaude/cli/swarm/preflight.py` (strongest grade: low; only audit 2 names this file)
  - C-0636 · audit 2 · low · `src/superclaude/cli/swarm/preflight.py:1762` · Preflight enforces the injection-guard sentence even when the guard is switched off Evidence: `required_substring=job.target.injection_guard.required_substring,` [NOT RE-READ]
- `src/superclaude/cli/swarm/transports/openai_compat.py` (strongest grade: low; only audit 2 names this file)
  - C-0639 · audit 2 · low · `src/superclaude/cli/swarm/transports/openai_compat.py:314` · Docstring says the token limit defaults to 4096 but the code default is 32768 Evidence: `max_tokens: int = 32768,` [NOT RE-READ]
  - C-0640 · audit 2 · low · `src/superclaude/cli/swarm/transports/openai_compat.py:404` · Per-worker timeout is applied per network phase, not as a total time limit Evidence: `timeout=httpx.Timeout(float(effective_timeout)),` [NOT RE-READ]
- `src/superclaude/skills/sc-bare-review/SKILL.md` (strongest grade: low; only audit 3 names this file)
  - C-1294 · audit 3 · low · FLAG - STALE - lines 20-21 say it is invoked by `/sc:troubleshoot`, `/sc:reflect`, `/sc:auggie-review`, `/sc:code-review` and `/sc:adversarial`. Grep `bare-review\|bare_review\|swarm run` in `src/superclaude/{commands,agents,core}/**/*.md`: 1 hit, ... [NOT RE-READ]
- `src/superclaude/skills/sc-bare-review/refs/templates/bare-review-output.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1295 · audit 3 · low · FLAG - STALE - unread reference doc with one false claim: line 8 says "Validator U-008 asserts this path resolves", but that check runs on the lens's own template path (`bare_review.py:35`; `tests/swarm/test_per_lens_templates.py:124-139`). Verified true: ... [NOT RE-READ]
  - C-0260 · audit 1 · look at · only the install list (`test_cli_install.py:187`) names it; code reads a separate copy (`bare_review.py:35`). [NOT RE-READ]
- `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md` (strongest grade: low; only audit 2 names this file)
  - C-0958 · audit 2 · low · `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md:35` · The swarm wizard runs the CLI only through uv run, which another skill forbids outside this repository Evidence: `1. The **live CLI**: 'uv run superclaude swarm --help' and 'uv run superclaude swarm' ...` [NOT RE-READ]
  - C-0983 · audit 2 · nit · `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md:70` · Typo in the swarm wizard's first step Evidence: `the user swarm isn't installed/!reachable from here (see Error Handling).` [NOT RE-READ]
- `tests/swarm/fixtures/bare_review_v1/golden/all-success/return-contract.yaml` (strongest grade: low; only audit 3 names this file)
  - C-1576 · audit 3 · low · FLAG: STALE: a reference file that nothing reads and nothing can regenerate. A developer should either make the parity test read status and counts from it (so it earns its place), or remove the three contract files together with README lines 20 and 56-61. ... [NOT RE-READ]
- `tests/swarm/fixtures/bare_review_v1/golden/partial-with-timeout/return-contract.yaml` (strongest grade: low; only audit 3 names this file)
  - C-1577 · audit 3 · low · FLAG: STALE: same decision as the `all-success` contract file. (full profile: `.claude-audit/pass2/batch-18.md`) [NOT RE-READ]
- `tests/swarm/fixtures/bare_review_v1/golden/salvage-promoted/return-contract.yaml` (strongest grade: low; only audit 3 names this file)
  - C-1578 · audit 3 · low · FLAG: STALE: same decision as the `all-success` contract file; if removed, also fix the comment at `test_bare_review_parity.py:199-201`. (full profile: `.claude-audit/pass2/batch-18.md`) [NOT RE-READ]
- `tests/swarm/test_imm3_parallel.py` (strongest grade: low; only audit 2 names this file)
  - C-1070 · audit 2 · low · `tests/swarm/test_imm3_parallel.py:143` · The soft timing check meant to survive a loaded CI host can never fire because a stricter check runs first Evidence: `assert elapsed < _SOFT_BUDGET_SEC` [NOT RE-READ]
  - C-1092 · audit 2 · low · Wall-clock sleeps and timing budgets across the eval and swarm tests [NOT RE-READ]
- `tests/swarm/test_output_confinement.py` (strongest grade: low; only audit 2 names this file)
  - C-1071 · audit 2 · low · `tests/swarm/test_output_confinement.py:243` · Test named for write_manifest never calls it, duplicates an earlier test, and creates a fixed-name folder outside tmp_path Evidence: `def test_write_manifest_rejects_symlinked_output_dir_escape(` [NOT RE-READ]
- `tests/swarm/test_reduce.py` (strongest grade: low; only audit 2 names this file)
  - C-1072 · audit 2 · low · `tests/swarm/test_reduce.py:495` · Merge lazy-import test still turns an ImportError into a skip although the merge module has shipped Evidence: `pytest.skip("merge module not yet implemented (T05.02)")` [NOT RE-READ]
- `tests/swarm/test_state.py` (strongest grade: low; only audit 2 names this file)
  - C-1073 · audit 2 · low · `tests/swarm/test_state.py:40` · Atomic-write source guard reads state.py through a path relative to the current directory Evidence: `state_module_src = Path("src/superclaude/cli/swarm/state.py").read_text(` [NOT RE-READ]
- `tests/swarm/test_uv_enforcement.py` (strongest grade: low; only audit 2 names this file)
  - C-1074 · audit 2 · low · `tests/swarm/test_uv_enforcement.py:68` · Test has no assertion and cannot fail Evidence: `_ = SWARM_DIR.exists()` [NOT RE-READ]
- `scripts/swarm_env_readiness.sh` (strongest grade: nit; the code review and the cleanup audit name different faults here; no conflict)
  - C-1032 · audit 2 · nit · `scripts/swarm_env_readiness.sh:89` · swarm_env_readiness.sh advises a make target that does not exist Evidence: `bad "$label not importable. Install project deps (e.g. 'make dev' / 'uv pip install ...` [NOT RE-READ]
  - C-1152 · audit 3 · note · `scripts/swarm_env_readiness.sh`: FLAG. Untested hand copy of the CLI's environment rules. [NOT RE-READ]
- `src/superclaude/cli/swarm/__init__.py` (strongest grade: nit; only audit 2 names this file)
  - C-0660 · audit 2 · nit · `src/superclaude/cli/swarm/__init__.py:116` · Leftover placeholder helper and stale comments in the package init file Evidence: `def _not_yet_implemented(subcommand: str) -> None:` [NOT RE-READ]
- `src/superclaude/cli/swarm/logging_.py` (strongest grade: nit; only audit 2 names this file)
  - C-0661 · audit 2 · nit · `src/superclaude/cli/swarm/logging_.py:155` · Log files are opened without an explicit text encoding Evidence: `with open(self.jsonl_path, "a") as jsonl_fh:` [NOT RE-READ]
- `scripts/precommit_verify_bare_review_sync.sh` (strongest grade: note; only audit 3 names this file)
  - C-1153 · audit 3 · note · `scripts/precommit_verify_bare_review_sync.sh`: FLAG. One-skill duplicate of `make verify-sync`, written for a migration. [NOT RE-READ]
- `scripts/run_swarm_real_e2e.sh` (strongest grade: note; only audit 3 names this file)
  - Re-read (VERIFIED): Line 20 sets the settings file to `/config/.aienv`.
  - C-1151 · audit 3 · note · `scripts/run_swarm_real_e2e.sh`: FLAG. Settings file path `/config/.aienv` (line 20) disagrees with `~/.aienv` in its own test, the swarm guide and `ic`. [NOT RE-READ]

## [/AGENT]

<!-- issue-template: standard -->
