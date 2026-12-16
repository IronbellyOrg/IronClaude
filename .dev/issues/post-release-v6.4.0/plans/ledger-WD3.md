# Ledger WD3 (D09-D13 refresh, D14-D16 new) for v6.4.0 (tag f06c16c61)

Status: DONE. Writer WD3. Tree == tag (HEAD f06c16c61). Old guides under docs/testing/master-51f0c9a1/ untouched. No git add/commit, no `make`, no edits outside the eight files below. All commands ran as `env -i HOME=/tmp/pr-640/work/WD3/home ...` (editable install via /tmp/pr-640/work/WD3/bin wrappers); the real ~/.claude was never read or written by a guide step. Scratch dirs (/tmp/d09..d16, /tmp/eval-runs/d11.*) removed afterwards; run scripts and raw outputs stay in /tmp/pr-640/work/WD3/.

## Files created (all under /home/coder/workspaces/worktrees/IronClaude/post-release-6-4-0/docs/testing/v6.4.0/user/)

| File | What it is |
|---|---|
| D09-reflect.md | Copy of master-51f0c9a1 D09, anchor/version/path updates, new "what changed" section, new Step 21 (`--t2-engine`, UNVERIFIED) |
| D10-swarm.md | Copy of D10, anchor/version updates, "what changed" section, Step 8 gains the `artifacts:` block check |
| D11-eval-harness.md | Copy of D11, anchor/version/path/run-id updates, "what changed" section |
| D12-init-lite-ic.md | Copy of D12, anchor/version updates, 19 -> 20 commands, `pyproject.toml:71-72`, wrapper-line note in Step 13 |
| D13-cleanup-audit-swarm-wizard.md | Copy of D13, anchor/version updates, command list with `engine`, 19 -> 20, install counts 41/45/33 (+ core 15, templates 53) |
| D14-review-cli.md | NEW, 13 steps (plain host Steps 1-12 run for real; Step 13 UNVERIFIED) |
| D15-spec-panel-stoprule.md | NEW, 13 steps (plain host Steps 1-8 run for real via stoprule.py; Steps 9-13 UNVERIFIED, need Claude) |
| D16-git-modular-ops.md | NEW, 17 steps (plain host Steps 1-8 run for real via vcs.py; Steps 9-17 UNVERIFIED, need Claude) |

## Verification method (honesty record)

- D09 to D13: every Tier A and Tier B step and every `[FREE]`/`[LOCAL-WRITE]` edge-case row was re-run at the tag, output compared line by line with the old expected results. All matched except the version line, install path, run ids and dates (updated). D11 was run on both branches (empty ~/.claude: `no matcher`; and a settings.json built from src/superclaude/hooks/hooks.json: grep printed `1`, coverage gate exit 2). D10 TUI step ran under `script`; tmux steps ran with real tmux. D12 `ic` steps ran under `script` (pty). D09 stand-in `claude` used for Tier B as the guide says.
- Steps NOT re-run (still marked UNVERIFIED in the guides, as in the old ones): D09 Tier C Steps 18-21; D10 Tier C Step 17 and the interactive `swarm attach`; D11 Step 15 and edge rows for Ctrl-C, non-Linux, `/sc:cli-eval`; D12 Tier C Step 14; D13 Tier C Steps 10-16.
- D14, D15, D16: the `Do` blocks were extracted from the written guide with awk and executed as one script; the output was diffed against the `text` blocks of the guide (D14: ALL MATCH; D15: ALL MATCH after masking the random nonce and ledger hash; D16: one 3-character cut-width difference fixed, then matched). The guides call `uv run --no-project python` as users would; I ran them with the same command against the source tree.

## Scan rows applied (S5 section b/d)

- BLANKET-1 for D09-D13 (version, anchor, "1005 commits", `[Unreleased]`): applied (guides carry `v6.4.0 (tag f06c16c61)`; no CHANGELOG `[Unreleased]` citation existed in these five guides).
- D09: coverage gap `--t2-engine legacy|shadow|panel` -> new Step 21 (UNVERIFIED); reflect-reviewer cap noted.
- D10: swarm return-contract `artifacts` block -> Step 8 check added and verified (4 paths filled, `done_sentinel: ''`).
- D11: no coverage gap; version/anchor only.
- D12: line "19 commands" -> 20; `pyproject.toml` cite 70-72 -> 71-72.
- D13: command list now has `engine`; "Nineteen"/19 -> 20; `Commands: 38/Skills: 30` -> 41/33.
- D14, D15, D16: written from S5 section d specs; every expected result re-derived from a live run (see above).

## Scan rows declined or corrected (with evidence)

1. S5 D14 step 7 said "reference G03 rows, do not copy (FROM catalogue, not re-run)". I re-ran the same fixtures myself (D14 Step 7) and extended them (`--unattended`, unreadable, empty); the G03 text matched.
2. S5 D14 step 8 (write path) was "UNVERIFIED: not run"; I built working fixtures and ran `merge`, `ledger revise|verdict|capture|defer`, `manifest init|validate|advance` (D14 Steps 8, 9, 11). They work as the leaf help says.
3. S5 D14 step 3 `launch` field: confirmed `"launch": "sonnet"` for the first reviewer with `--env anthropic-only`. Without `--env`, my shell (T3Model01 set) chose `gateway`; the guide therefore always passes `--env anthropic-only` and says why. (The scan did not mention this host dependence.)
4. S5 D16 cited `CHANGELOG.md:86-89` for the git/commit-tasks entry. Wrong at the tag: the entry is `CHANGELOG.md:99-102` (6.4.0 section). Guide uses 99-102.
5. S5 D09: "`agents/reflect-reviewer.md` now says fix cycles 3 (line 120)". At the tag it is line 121 (`grep -n 'fix cycles'`). Guide cites 121.
6. S5 D09 coverage gap wording implied `--t2-engine` is a `reflect run` option. It is not: `superclaude reflect run --help` has no such option, and `commands/reflect.md:10` argument-hint omits it. It is a skill-level option only (`SKILL.md:87,309-311`). Guide says so.
7. S5 D16 spec named `vcs.py` run as `uv run --no-project python`. Confirmed; but `python -I` breaks `vcs.py` (see gap G3).
8. S5 D15 step 1 expected `review: 1 of 4` as a report header: that is model-written prose (UNVERIFIED). The script-side evidence (`begin: review 1 of 4`, sentinel `review=1/4`, exit 4 after review 4) is verified and in D15 Steps 3 to 8.

## New gaps found (workstream D)

| # | Gap | Evidence | Remedy |
|---|---|---|---|
| G1 | `/sc:reflect` argument-hint and command text do not list `--t2-engine`, which the skill reads (default `panel`). | src/superclaude/commands/reflect.md:10 (no `t2-engine`); src/superclaude/skills/sc-reflect-protocol/SKILL.md:87,309; `superclaude reflect run --help` has no such option | Add the option to the command argument-hint/options table (product text; not edited by WD3) |
| G2 | swarm `return-contract.yaml` `artifacts.done_sentinel` is always `''` (contract is written before `done.json`), although the dataclass docstring says all five fields are stamped absolute paths. | models.py:1531-1578 docstring vs reduce.py:644-660 (only four files captured); real run D10 Step 8 and after `--resume` | Either fill it after `done.json` is written or fix the docstring; D10 documents current behaviour |
| G3 | `vcs.py` cannot run under `python -I` (isolated mode drops the script folder: `ModuleNotFoundError: No module named 'vcs_plan'`), unlike `stoprule.py`. The skill text itself runs it without `-I`, so this is a trap for hand testers and for any plan that copies the `-I` form. | real run at the tag; SKILL.md:50-52 runs without `-I` | Noted in D16; consider a sys.path insert in vcs.py |
| G4 | `commands/spec-panel-stoprule.md:267` says `--re-review` without `--baseline` is "a first review ... with `baseline: missing` noted", but `stoprule.py begin --re-review X` without `--baseline` exits 5 (`--re-review needs --baseline <saved copy ...>`). Which one a session shows is unverified. | command line 267 vs real run (D15 Step 6) | Align command text with script, or the script with the text; D15 Step 10 asks the tester to record what they see |
| G5 | `review merge --round` help says "Review number (1 to 4)" but the option accepts any integer >= 1; the refusal comes later from the ledger (`the ledger expects round N` or `the review cap is 4 reviews`). | merge_cmd.py:36-42 (`IntRange(min=1)`), ledger.py:143-153; D14 Step 9 | Cosmetic; reword help or add a max |
| G6 | On this Coder host `claude` is a wrapper that prints `claude: ccsession-orca not found, starting claude without session naming` on stderr when ccsession-orca is absent; it shows in D12 Step 13 output. Host effect, not product. | real run | Noted in D12 header |
| G7 | Still present at the tag (carried): D09 Step 13 `--isolate-reviewers` misses a lone unstaged edit (` M app.txt` -> `verdict: pass`, `audit_tree_dirty: false`); D13 swarm-wizard reference text still says inline runs write no `done.json` (SKILL.md:149,197; refs/cli-contract.md:94,100,124; refs/run-monitor-summarize.md:62,106) while Step 9 prints `done.json present`. | real runs | Product fixes; recorded as observed-as-coded in the guides |
| G8 | 17 slash commands still have no hand guide (adversarial, agent, analyze, auggie-review, brainstorm, business-panel, cleanup, design, document, explain, release-split, research, spec-panel, task, test, validate-tests, post-release); spec-panel-stoprule and git are now covered by D15 and D16. | S5 section c2 | Carry to the report |

## UNVERIFIED items written into the new guides (with reason)

- D14 Step 13: `cluster`/`verify-citations` with real reviewer cards, `telemetry append` with a valid record, full nine-stage `manifest advance`, `panel resolve --env gateway` as a fixed expectation (reason: no valid card/record fixture built; gateway result depends on shell and tier file).
- D15 Steps 9-13: every `/sc:spec-panel-stoprule` session step (needs Claude and model calls): header `review: 1 of 4`, `--re-review` without baseline, `E-SKILL-MISSING`, unattended contract and refusals, review-4 FAIL escalation.
- D16 Steps 9-17: every `/sc:git` session step (needs Claude): status, add, commit, refusals, branch, outside-a-repo, authorization refusal, submodules (no submodule fixture built), `/sc:implement --commit-tasks`. `operation-in-progress` and `git-too-old` preflight refusals not provoked.
- D09 Step 21, plus all earlier Tier C steps of D09-D13 as listed above.

## Tests run

`uv run pytest tests/skills/test_model_alias_policy.py tests/skills/test_post_release_contract.py tests/skills/test_post_release_manifest.py tests/skills/test_release_testing_coverage.py -q` -> 369 passed (15.53 s). No test reads the new guide files (grep of tests/ for the file names and for `docs/testing/v6.4.0` found none); the only test that opens an old guide is tests/skills/test_model_alias_policy.py:333 (v5.0.0 D12), unaffected.
