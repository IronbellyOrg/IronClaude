# Review RV-B: workstream B technical docs
Verdict: PASS

Anchor: /tmp/pr-anchor-51f0c9a1 (master 51f0c9a1313ca5cbf2eb5a1ac64b12acf58fa998 = `origin/master`; tag `v6.1.0` is in its history, 1005 commits back). Real CLI: /tmp/pr-anchor-venv/bin/superclaude, run with `HOME=/tmp/pr-RV-B`.
Note on WT: the worktree HEAD (8ba750f63) is ahead of the anchor (359 files; `tests/paid` and one line pair of `HOW-WE-WORK.md` differ). Every claim below was checked at the anchor, not at WT HEAD.

## Checked (52 claims)

| # | file:line (diff hunk) | claim | how verified | result |
|---|---|---|---|---|
| 1 | SUPERVISED-ORCH §1.1 | WORKER-CONTRACT.md is 531 lines | `wc -l` at anchor | holds |
| 2 | §1.1 | rules WC-2 to WC-21, no WC-1 | grep of `WC-[0-9]+` ids: 2..21 present, no WC-1 | holds |
| 3 | §1.1 | WC-16 Coordinator loop, WC-17 plan approval, WC-18 peer question, WC-19 project scope, WC-20 DECISION NEEDED marker, WC-21 escalation checks | headings/bullets read in the contract | holds |
| 4 | §1.1 | "Run rule" and "Issue pipeline duties" headings exist; headings "4. Coordinator rules", "5. Coordinator brief template" | grep `^#` | holds |
| 5 | §1.1 | 38 command files (39 `.md` minus README) | `ls commands/*.md` = 39, README is one | holds |
| 6 | §1.1 | 23 with `## Unattended mode` (13 P1 + 10 P2) | grep -l = 23; `P1_COMMANDS` has 13 names, `P2_COMMANDS` 10 names; `UNATTENDED_EXPECT` 23 keys | holds (the test comment says "twelve" for P2 but the tuple has 10; doc matches the tuple) |
| 7 | §1.1 | the 15 without the section, listed by name | loop over commands/*.md; same 15 names | holds |
| 8 | §1.1 | never-as-worker list = 11 entries; 4 files with no section and not on the list (implement, post-release, validate-tests, spec-panel-stoprule) | `NEVER_AS_WORKER` tuple (11) and contract line 24; set difference 15 - 11 = those 4 | holds |
| 9 | §1.1, 5.x edits | guard version 5 at `launch-level-guard.sh:10`; `GUARD_VERSION_LINE` in orca_worktree.py | `sed -n 10p`; grep (orca_worktree.py:1021) | holds |
| 10 | §1.1 | sizes: guard 977, identity 590, require-orca 358, hooks.json 203, orca_worktree.py 2,292, install_hooks.py 622, issue_watch/launch.py 602 | `wc -l` | holds (all seven) |
| 11 | §1.1 | hooks.json registrations unchanged at `:63-71`, `:105-114`, `:115-124`, `:125-134` | `sed -n` on hooks.json; block boundaries match | holds |
| 12 | §1.1 | Stop hook at hooks.json 191-200, timeout 5; `_FRESHNESS_SCRIPTS` entry at install_hooks.py:104 | sed; grep | holds |
| 13 | §1.1 | worker-stop-guard: version 2, log-only, always exit 0, only Orca call `worker-list`, writes `~/.claude/state/worker-stop/decisions.jsonl`, invalid mode = log; tests `tests/hooks/test_worker_stop_guard*.py` | read script header and mode resolver; `ls tests/hooks` | holds |
| 14 | §1.1 | `enforcement_preflight` at 1137, `PENDING_PARTS` 973, `SHIM_TITLE` 979 | grep -n | holds |
| 15 | §1.1 | plugin mirror: only workflow.md and recommend.md carry the section; `plugins/superclaude/core/` has no WORKER-CONTRACT.md and no CLAUDE.md | grep -rl; ls | holds |
| 16 | §1.1 | `/sc:coordinator` v1.0.0, no flags, "Will Not: Run as a worker", only Wave 0 built, skill folder = 15 files (SKILL.md, 10 refs, 1 script, 3 templates) with the ten ref names | read coordinator.md; `find` on the skill folder | holds |
| 17 | §1.1 | `/sc:closeout` v1.0.0 args, skill files `scripts/branch-landed.sh`, `settle.sh`; coordinator wave 8 calls it | read closeout.md; `find`; coordinator SKILL.md line 67 | holds |
| 18 | §1.1 header | "1005 commits after tag v6.1.0"; version metadata 6.1.0 | `git rev-list --count v6.1.0..HEAD` in anchor = 1005; pyproject version | holds |
| 19 | §5.1 edit | launch-gate text "version: 5 (3 on 2026-11-12 after #825)" | same evidence as #9 | holds |
| 20 | Dev guide 7.7 | `ALLOWED_ORCA` 12 templates over 7 verbs on master, 10 at tag v6.1.0 | counted tuple at anchor (12) and `git show v6.1.0:` (10); code comment says 12 templates, 7 verbs | holds |
| 21 | Dev guide 7.7 | `SECTIONS` 13 functions on master, 12 at v6.1.0 | counted at anchor (13) and at tag (12) | holds |
| 22 | Dev guide 7.7 | `asks.py`, `scope.py`, `ledger.py` exist on master and not in tag v6.1.0; scope.py stdlib only; ledger Orca runner has a 30 s timeout; ledger file/lock names | `git ls-tree v6.1.0` (6 sweep files, none of the three); imports; `ORCA_TIMEOUT_SECONDS = 30`; `LEDGER_NAME`, `LOCK_NAME` | holds |
| 23 | Dev guide 7.7 | ledger Orca reads are `run-list`, `worktree list`, `task-list` | read `build_ledger` | WRONG in part: it also calls `orchestration worker-list` (ledger.py:261-278, docstring 319-320). Medium M1 |
| 24 | Dev guide 4.1 | agents policy: 17 agents without `tools:` carry `disallowedTools: Artifact, ArtifactComments, ArtifactData`; plugin lacks debate-orchestrator and merge-executor | grep counts (17); `ls plugins/superclaude/agents`; test `_ARTIFACT_BLOCKED` tuple has 17 | holds |
| 25 | Dev guide 4.1 | `omitClaudeMd: true` only on audit-comparator, audit-validator, evidence-validator; no `memory: project`; `_MEMORY_PROJECT` empty; body-pin tests `test_every_agent_file_has_a_body_pin_and_every_pin_a_file`, `test_agent_body_is_unchanged` | grep; test file read | holds |
| 26 | Dev guide 3.1, tech-arch, contributing-code | complexity values in use: basic, standard, enhanced, advanced, low, moderate, high, meta | `grep -h '^complexity:'` over commands: exactly these 8 | holds |
| 27 | contributing-code | `tests/skills/test_model_alias_policy.py` fails an agent without a `model:` line | test at lines 188-199 ("agent files with no model line") | holds |
| 28 | contributing-code | "no test in tests/ checks the value" of `complexity:` | grep of tests | holds in substance (one test asserts the `/sc:issue` file's own value is `advanced`; none checks the allowed set). Note N3 |
| 29 | tech-arch | counts at master: 45 agents, 38 commands, 30 skill folders, 20 hook scripts; at tag: 48, 34, 26, 17 | `ls` at anchor; `git ls-tree v6.1.0` (49 `.md` minus README = 48; 34; 27 entries minus `__init__.py` = 26; 17) | holds |
| 30 | tech-arch | `superclaude --help` shows 19 top-level commands (16 at v6.0.0), with the 19 names listed | ran `--help`; counted `add_command` + `@main.command` in `git show v6.0.0:.../main.py` (10 + 6) | holds |
| 31 | tech-arch | `asks`, `contract`, `estimate` not in tag v6.1.0 | `git ls-tree -r v6.1.0` on cli/asks, cli/contract.py, cli/estimate: 0 files | holds |
| 32 | tech-arch | install `--force` and `update` save a differing file as `<name>.bak.<UTC stamp>` first (e.g. `RULES.md.bak.20261208T101500Z`); skip when the save fails; skills and hooks overwritten with no copy | `install_keep.py` header and `_backup_target` (`%Y%m%dT%H%M%SZ`); `_copy_tree` failure branch; main.py `update` passes `force=True`; only 6 modules import `backup_if_differs` | holds |
| 33 | tech-arch | hook list: `freshness-subagent-start.sh` injects Bash policy unless subagent already gets it via CLAUDE.md; `run-ledger-record.sh` PostToolUse(Bash) appender, not in hooks.json; `estimate-agent-guard.sh` declared in the issue-estimator agent frontmatter, not in hooks.json | read the three script headers; grep hooks.json (no hit for the last two); `issue-estimator.md` frontmatter `hooks:` block | holds |
| 34 | tech-arch | stale lines in "Moved from CLAUDE.md": 8 dependencies in pyproject (adds pyyaml, jsonschema, jinja2, pexpect, httpx), `docs/plugin-reorg.md` missing, `tests/pm_agent/` missing | read pyproject; `ls` | holds |
| 35 | codegraph-integration | installer files and hook script unchanged since v6.0.0; in `main.py` only additions after the cited lines | `git diff --stat v6.0.0 HEAD` (empty for the 5 files); `main.py` hunks at 589 and 606 only; cited main.py lines are all below 589 | holds |
| 36 | codegraph-integration | CHANGELOG headings under `[5.0.0]`: "Added: codegraph installed by default", "Added: codegraph in commands, skills and agents", "Added (retire step)" | `grep -n` (5.0.0 starts line 369; headings at 444, 451, 470) | holds |
| 37 | codegraph-integration | test fixture `tests/cli/test_update_command.py:506` holds `1.6.2` (was :367) | `sed -n 506p` | holds |
| 38 | review-severity-rule | S1-S5 now at `pragmatic.md:241-245`, verdict bullet :240, independent-reader/zero-finding :237-238, extra bullets :246-247 | `grep -n ''` on the file | holds |
| 39 | review-severity-rule | test function names map (b),(a),(c),(d),(e),(j),(f),(g),(h),(i),(k); cap-edit 52 and sweep-edit 25 rows asserted; (g) lists only `skill_template.md` | grep `def test_`, `len(rows) ==`; read lines 366-376 | holds. The quoted string in the (g) row says "no conditional pass" with a comma; the test string has an em dash. Note N2 |
| 40 | review-severity-rule | `install_output_styles` in install_user_setup.py, `_copy_tree`, `backup_if_differs` in install_keep.py | grep | holds |
| 41 | review-severity-rule | CHANGELOG sub-heading "Reviews: minor findings never fail a review; review loops capped at 2 fix cycles" and bullets "The rf-qa, rf-qa-qualitative", "At the cap", "`/sc:implement` drops its second A2" | grep (lines 385, 392, 393, 395) | holds |
| 42 | session-memory | `pm-agent.md` lines 21 (heading), 23, 33-37, 56, 69; `pm.md:12`, `pm.md:16`, `pm-agent.md:13` wording | `sed`/grep on the anchor files | holds |
| 43 | session-memory | sc-reflect-protocol section 6.3 "Memory pattern", "Handoff files (retired in 6.1.0)", Step 0.7; tag v6.1.0 already carries the retired text | grep at anchor; `git show v6.1.0:` line 588 | holds |
| 44 | release-procedure | `test.yml:3-7` triggers; `test-summary` job `:191-200` | `sed`/grep -n (test-summary at 191, `exit 1` at 200) | holds |
| 45 | CONTRIBUTING:78 | `/sc:issue --claim`: CLICKUP_API_TOKEN and CLICKUP_WORKSPACE_ID; two comments; creates or reuses worktree `issue-<N>`; coordinator starts the agent; `--pipeline none` skips the worktree; `E-ORCA-REQUIRED`; `--create` has 4 templates, issue type, Complexity field, mode label only when it exists, no ClickUp task; never stages or commits `.dev/issues/`; anchor `#scissue---github-issue-claim-and-create` | read issue.md lines 16-17, 108-116, SKILL.md 95, 102, 196; heading at commands.md:315 | holds (sentence order is loose about `E-ORCA-REQUIRED`; Note N4) |
| 46 | orca-run-use-test | result file has `Verdict: PASS`, `Date: 2026-12-02`; link target exists | read result file; `ls` | holds |
| 47 | paid-tests.md | folder contents, 7 case names, `tests/paid` absent from tag v6.1.0 | `ls tests/paid`; grep `def test_c`; `git ls-tree -r v6.1.0 tests/paid` = 0 | holds |
| 48 | paid-tests.md | the two switches (`--paid-run`, `IRONCLAUDE_PAID_RUN=1`), marker in pyproject, skip in `tests/conftest.py` | grep | holds |
| 49 | paid-tests.md | caps: 25 USD, 600 calls, admission 22 USD / 540 calls, 2 failed cases, 2 retries, Opus stop, unknown cost stops, five env overrides (retries and Opus have none), `EXPECTED_USD` C0..C6 = 0.5/1.0/2.0/1.0/1.5/2.0/2.0, `RELAY_EVERY_S = 300`, `BASE_REF = origin/integration`, coordinator `sonnet`, workers `haiku` (sonnet for selection) | read budget.py, harness.py, test file | holds |
| 50 | paid-tests.md | free run reports "158 passed, 8 skipped" | ran `uv run pytest tests/paid -q` in WT = 158 passed, 8 skipped; same tests against the anchor files = 157 passed, 8 skipped | holds for WT, 157 at the anchor. Note N1 |
| 51 | orchestration-cli-internals.md | `main.py` registrations at lines 591 (contract), 595 (asks), 608 (estimate) | grep -n | holds |
| 52 | orchestration-cli-internals.md | contract keep options, 1 MiB limit, 0700 folder, receipt fields, `unchanged:` message, `--check` takes only `--dispatch` and `--root`, failure phrases; asks relay (110 s sweep timeout, `--to run:<id>`, `--type status`, `[ASK-RELAY]`, exit 0/1/3 rules, `--check`/`--send` UsageError), ledger (`SUPERCLAUDE_ASK_LEDGER`, XDG path, 300 s `relaying` TTL, conflict quarantine, delivery and resolution values), net (name `ironclaude-ask-net`, `*/5 * * * *`, `--model sonnet`, 120 s precheck, 600 s limit, `exists/created/would-create/failed`), estimate (15 files, 7 subcommands, `ROOT = .dev/estimation`, policy-hash refusal, `--rescan-transcripts`/`--projects`, table path) | `--help` of every group run at the anchor; grep of contract.py, asks/*.py, estimate/*.py | holds |

Also confirmed: `CLAUDE.md` is untouched (`git status` shows no change, `git diff HEAD -- CLAUDE.md` is empty), so every ABSOLUTE RULE paragraph is byte-identical to HEAD. Links in README.md and documentation-index.md (agent-dispositions.md, branch-protection-multi-repo.md, git-standards-protocols.md, orca-run-use-test-result.md, user-guide/run-ledger.md, section anchors `#3-commands-deep-dive`, `#77-orca-orchestration-commands-as-workers`, `#8-development-workflow`, `#what-runs-code`) all resolve.

## Blocking findings
None. (table: id | file:line | what is wrong | evidence | corrected text)

| id | file:line | what is wrong | evidence | corrected text |
|---|---|---|---|---|
| - | - | - | - | - |

## Medium (follow-up candidates)
- **M1** `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`, section 7.7, bullet "Read-only rule": it lists the ledger's Orca reads as `orchestration run-list`, `worktree list` and `orchestration task-list`. `ledger.py` also calls `orchestration worker-list` (`_fetch_workers`, ledger.py:261-278; docstring at 319-320 names all four). The read-only conclusion is unchanged, but the list is presented as complete. Suggested text: "its Orca reads are `orchestration run-list`, `worktree list`, `orchestration task-list` and `orchestration worker-list` (`ledger.py`)".
- **M2** (cross-partition, not a file of this partition) `uv run pytest tests/docs -q -p no:cacheprovider` ends `1 failed, 76 passed`. The failure is `tests/docs/test_tavily_doc_alignment.py::test_docs_no_default_params_duplication`, caused by the new untracked file `docs/testing/master-51f0c9a1/user/D02-mcp-servers.md` (line 172 quotes `DEFAULT_PARAMETERS={"search_depth":"basic","max_results":10}`; the test forbids `"search_depth"` and `max_results: 10` anywhere under `docs/`). If that file is committed, the `Tests` workflow goes red. The owner of workstream D should reword line 172 to point at `src/superclaude/mcp/MCP_Tavily.md` or drop the literal value. None of my partition's files trigger it.

## Notes
- **N1** `paid-tests.md`: "In this checkout that run reported 158 passed, 8 skipped". True for WT HEAD; at master 51f0c9a1 the same run gives 157 passed, 8 skipped (WT HEAD added tests to `tests/paid/test_harness.py`). The page already says the count will change; saying "157 at master 51f0c9a1" would match its own anchor statement.
- **N2** `review-severity-rule.md` row (g): the quoted string "Only PASS or FAIL, no conditional pass." differs from the test constant `"Only PASS or FAIL — no conditional pass."` (em dash in the test).
- **N3** `contributing-code.md`: "no test in tests/ checks the value" of `complexity:`; `tests/commands/test_issue_command.py:74` asserts `/sc:issue`'s own value is `advanced`. No test checks the allowed set, so the sentence is right in substance.
- **N4** `CONTRIBUTING.md:78`: `E-ORCA-REQUIRED` fires for every claim, including `--pipeline none` (SKILL.md:102 "it runs for `--pipeline none` too"). The sentence reads as if only the worktree path needs Orca. Not decision-changing.
- **N5** The test comment in `tests/skills/test_worker_contract.py` says "twelve commands" for P2 while `P2_COMMANDS` holds 10. The doc follows the tuple (10), which is right.
- **N6** WT HEAD is ahead of the anchor. Doc line citations were checked at the anchor, as the brief says; they will be correct for master and only for branches that have not moved those files (the only `src/` difference is `core/HOW-WE-WORK.md`, which no cited line in this partition depends on).

## What I could not check
- Orca-side claims in the supervised reference (`IronOrca/...`, preamble line ranges): Orca source is not in the anchor. The doc marks them as the 2026-11-12 record.
- The untouched 2026-11-12 `file:line` citations in the supervised reference (the doc marks them as stale and not re-verified; I did not re-derive them).
- Whether `.dev/tasks/done/TASK-WF-planTheFixForIss-20261202-181322/` holds the pass/fail evidence the paid-tests page points to (the page says it was not read; I did not read it either).
- A paid run of `tests/paid` (costs money; the page itself marks it UNVERIFIED) and the contents of `.dev/estimation/` (not in the anchor).
- `superclaude sweep ledger` behaviour end to end (checked by reading code only).

## Tests run
- `uv run pytest tests/docs -q -p no:cacheprovider` (from WT): **76 passed, 1 failed** (the failure is M2, outside this partition).
- `uv run pytest tests/core/test_project_claude_md_absolute_rules.py tests/skills/test_run_use_procedure.py tests/skills/test_closeout_protocol.py -q -p no:cacheprovider` (the other tests that name these docs): 421 passed.
- `uv run pytest tests/paid -q -p no:cacheprovider`: 158 passed, 8 skipped in WT; 157 passed, 8 skipped against the anchor's `tests/paid`.
