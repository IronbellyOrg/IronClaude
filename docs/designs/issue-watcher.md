# Design: `superclaude issue-watch` GitHub issue watcher

**Status:** Implemented and merged in PRs #447 and #448; `enabled` ships as `false`; a `* * * * *` run-all schedule was read on one host on 2026-12-03, and successful cycles were not verified here. See the owner-run live test (FU-1), section 14.1 of [issue-watcher-setup.md](issue-watcher-setup.md) (`docs/designs/issue-watcher-setup.md`).
**Issue:** IronbellyOrg/IronClaude #331
**Branch:** `ironbelly/issue-331-github-issue-watcher`
**Source of truth:** `src/superclaude/` -> `make sync-dev` -> `.claude/` (never stage `.claude/`).
**Produced by:** `/sc:design @.dev/brainstorms/20261107-064825-github-issue-watcher/spec-final.md --type architecture --format spec`, 2026-11-07.

---

## 1. Purpose and scope

The binding requirements are `.dev/brainstorms/20261107-064825-github-issue-watcher/spec-final.md` (cited below as "spec", with section numbers and FR/NFR ids). `spec-refactor-log.md` in the same folder is context only. This document turns the spec into modules, interfaces, schemas, call contracts and tests. It contains no implementation code: signatures, dataclass field lists, JSON schemas and short pseudo-flow only.

**What is built.** A poller that runs inside one person's Coder workspace. On the schedule of its cron entry (the design assumed every 5 minutes, FU-2; a `* * * * *` run-all entry, every minute, was read on one host on 2026-12-03) it runs one cycle with that workspace's own `gh` login. A cycle finds issues on IronbellyOrg/IronClaude that are tagged, assigned exactly to the own login, approved by a person who passes the approver rule (the approver rule of section 4.2: on the approvers file or, with `approver_roles` on, a maintain or admin role holder, and not excluded), unchanged since approval and in one of the Project's allowed Status columns (Research, Spec, Plan, Implement, Debug or Ready; Backlog, In progress, In review and Done never act, and a status added to the board later is blocked until it is added to the allow-list). Implement acts only when the watcher last saw the issue in Backlog or In review (not Ready: Ready is the source of `/sc:recommend`, issue 1057), and a person's move to Implement from one of those Statuses re-arms an issue whose dispatch entry is `claimed` (the daily cap is unchanged and every approval, assignment, label and edit check still runs); see [section 14 of the status-pipelines design](issue-watcher-status-pipelines.md#14-implement-and-stepwise-status-movement-issue-891). This reverses the original issue 331 rule ("Issues must be in Backlog status"), by owner decision of 2026-11-18. For at most one such issue per cycle it starts one ordinary top-level agent session through `orca agent launch` with the prompt `/sc:issue --claim <N>`, after durably recording the dispatch.

**Guarantee (spec section 1).** At most one claim session per issue per intact, single dispatch store per login. A restored older backup (R11) or a second store on the same login (R12) breaks it; both are documented residual risks.

| Root cause (spec RC) | What this design does about it | Where |
|---|---|---|
| RC1 No "ready" signal exists | Trigger label plus the approval (the organization issue field `Approved`, carried inside the code by the default pseudo label), approval actor checked against an allow-list, Project Status one of `Research`, `Spec`, `Plan`, `Implement`, `Debug` | sections 6, 8 |
| RC2 The claim routes to whoever runs it | `is_intended_owner`: assignee set exactly {own login}; discovery pre-filters with `--assignee` | sections 5, 8 |
| RC3 Nothing enforces at-most-once | Local dispatch record written durably (`pending`, `launches` + 1) before the spawn, plus the claim marker | section 7 |

| In scope (this design; built and tested with mocks only) | Out of scope |
|---|---|
| Package `src/superclaude/cli/issue_watch/` (8 modules plus `__init__.py`) | Anything live: no deployment, no cron entry, no real run |
| Click group `superclaude issue-watch` registered in `src/superclaude/cli/main.py` after `reflect` | Any listener, port, webhook, GitHub Action or service |
| Tests under `tests/issue_watch/`, all mocked: no real `gh`, `orca` or network call in any test | The post-claim pipeline (what the claim session does next; since 2026-11-17 the claim ends after its comments and a coordinator starts the worker, see D2 below; the poller code and its tests still do not touch it) |
| This design doc, plus `docs/designs/issue-watcher-setup.md` (label, approver and scheduler setup, operator runbook) | The Coder template and its `coder_script` cron (FU-2) |
| `_assumed_shape` JSON fixtures standing in for unverified GitHub and Orca reply shapes | Writes to GitHub of any kind (NG-2), with one exception: the approval-cancelled notice comment of `issue_watch/notice.py`, posted by a step after the cycle (issue 775); Project writes (NG-3) |

**Deployment gate (spec section 1; T10).** No cron entry is enabled and `enabled` stays `false` until an owner-run live test (FU-1) shows the prompt running as a slash command, records the permission mode of each session kind it starts, and replaces every `_assumed_shape` fixture with captured replies under which `tests/issue_watch/` still passes. The agent that runs the test writes that record as `docs/designs/issue-watcher-live-test.md` from what it observed, with the owner's go given in chat; neither this design nor its implementation writes it.

## 2. Binding decisions

### 2.1 Owner decisions (verbatim from the seed brief, via spec section 2)

"D1 option A (workspace-side poller, pull); D2 claim-only; D3 only a validated integer issue number reaches a session prompt."

**Superseded 2026-11-14: D2 "claim-only" (the owner's Q2 decision, option 3).** The watcher still launches `/sc:issue --claim <N>` with no `--pipeline` value, but the claim command's default level is `worktree`, not "stop at `next-steps.md`". So the claim session assigns the issue, posts two comments, writes its summary files, then creates the Orca worktree `issue-<N>` and starts a second, governed agent that stops at a plan for a person. No code change was made (`--pipeline none` is not added). The owner reversed their own 2026-11-07 decision knowingly; their words: "3 ... Yes, first test session runs with permission checks off ... Amend document re: option 3". The old D2 wording is kept in the table below for history. This change does not alter what the first live test (FU-1) requires.

**Superseded again 2026-11-17 (Plan B, owner decision 6 = B): D2 is `claim-only again, with a coordinator handoff`.** The watcher's claim returns to `--pipeline none`: the prompt is now `/sc:issue --claim <N> --pipeline none` (`launch.build_claim_prompt`; since the zero-setup plan it also carries `--stage <stage>` and the level of the issue's Pipeline, `docs/designs/issue-watcher-status-pipelines.md`), the claim assigns the issue, posts its two comments and writes its summary files, and, at level `none`, it creates no worktree and starts no agent. A coordinator (opened by a person or started by a script) then runs the claim script's worktree step and starts the plan-writing worker with `worker-start --worktree path:<that worktree>`; the poller still never assigns, comments or moves Project items, and it never reads the approval. Guard decision (owner Q34): `no launch-level guard for the one test issue` (G1, written acceptance included); the guard is changed for a bound worker (G2, `docs/designs/issue-pipeline-guard-g2.md`) before any other issue runs through this flow. Two inputs approve the plan, both read by the coordinator through `stage-status`: the approval (the organization issue field `Approved`, carried inside the code by the default pseudo label; the Status move on the Project item is its visible sign, reported and not required) and an `approved` comment under the comment rules of the issue pipeline (the issue's assignee or a person who passes the approver rule, never edited, after the latest plan reply). Latency note (owner Q36, accepted): an approval given on GitHub waits until the coordinator's next gate or wake; an approval given in the coordinator session is immediate. Nothing starts while the coordinator is down, so this change merges only with or after the coordinator rules (`WORKER-CONTRACT.md` section 4) and a running coordinator. Separately, the claim command's own text (`src/superclaude/commands/issue.md`) says no governed claim (`worktree` or `full`) is used on a real issue until its hook checks OB-H1 item 1, OB-H2 and OB-H3 have passed, and that OB-H1 item 5 is needed before a claim at any level; those checks are that command's gate, not this design's.

| Decision | Consequence in this design | Enforced by |
|---|---|---|
| D1 option A | No listener, inbound port or address registry. A pull poller run by cron in each workspace. | Package shape (section 5); NG-1 |
| D2 claim-only (SUPERSEDED 2026-11-14 by option 3, then 2026-11-17 by `claim-only again, with a coordinator handoff`; see above) | Original wording: the job ends once the session has been asked to run `/sc:issue --claim <N>`. The claim stops at `next-steps.md`. **Still true:** the poller itself never assigns, comments or moves Project items; it only launches the claim session, and the claim session (not the poller) does the assigning and commenting. **History (2026-11-14, superseded):** the claim at its default `worktree` level also created worktree `issue-<N>` and started a governed agent that stopped at a plan for a person. **Now (2026-11-17, dated; the watcher has since selected the Pipeline level per issue, `launch.py:176-210`):** the claim at level `none` ends after its comments; a coordinator starts the worker. The poller still makes one launch per approved issue, and it starts no agent beyond that claim session. | NG-2 test over every argv and GraphQL constant (section 12); unchanged, it covers the poller only |
| D3 integer only | The prompt is built only by `launch.build_claim_prompt(n, status, pipeline)`, which accepts an `int` (not `bool`) in 1..999999999, one of the six allowed Statuses (Research, Spec, Plan, Implement, Debug, Ready) and a Pipeline value, and returns `/sc:issue --claim <n> --pipeline <level> --stage <stage>`, or, for Ready (Pipeline Worktree, Full or Full Submit only), `/sc:issue --claim <n> --pipeline <level>` with no stage (`docs/designs/issue-watcher-status-pipelines.md`, section 3). No other text reaches the prompt. | FR-012, NFR-001 property test (section 9) |

**Owner's review-and-approval flow (direction only; to be designed; not part of this change).** The owner intends that after the plan is ready it is posted as a reply on the issue, the issue moves to a review state, the assignee is mentioned and asked to approve, and the move to the next state counts as approval; the same approval could also be given inside Orca through the coordinator session or the TUI dashboard, with the risk of a double start between the two places reduced. Its mechanism is being explored separately and is not decided here.

### 2.2 Coder#477 statement (verbatim, spec section 9)

"Option A makes IronbellyOrg/Coder#477 unnecessary unless B or C is revisited. Options B and C, and Coder#477, return only on a revisit condition: the workspace cannot run a reliable cron, or one poller per login becomes unworkable."

### 2.3 Alternatives and revisit conditions (spec section 2)

| Alternative | Readiness criteria met / partly | Disposition |
|---|---|---|
| A: workspace poller | 2 / 8 | Owner-selected; this design |
| B: Action plus listener | 1 / 9 | Follow-up only; higher exposure and effort |
| C: central service plus listener | 0 / 10 | Follow-up only; extra hosting and webhook duties |
| D: label relay plus poller | 2 / 8 | First fallback if workspace Project access fails (FU-3) |

The nine revisit conditions (FU-7 tracks them): stopped workspaces cause excessive waiting; latency or API use becomes unacceptable; centralized approval or audit becomes necessary; duplicate claims persist; account binding becomes available; workspace tokens cannot read Projects; event-time Project changes matter; a shared ledger becomes necessary; recurring workspace execution proves impossible.

### 2.4 Other fixed spec decisions this design does not reopen

| Spec item | Fixed decision |
|---|---|
| Agent name | Module constant `launch.ORCA_AGENT`, pinned by a unit test to the `--agent` value of the seed brief's launch line. Not configurable. Its literal is not written in this document (PF-034). |
| Repository | Every repository-scoped `gh` call names `IronbellyOrg/IronClaude`; zero `SuperClaude-Org`, zero `{owner}` placeholder (NFR-003). |
| Process model | `gh`, `git` and Orca run as argv lists with `shell=False` (NFR-004). The poller is a plain process, never an Orca worker, so WC-13 ("workers never run `agent launch`", `src/superclaude/core/WORKER-CONTRACT.md:61`) does not apply to it. |
| Platform | Linux only; `once`, `check-config`, `init-state` exit 2 elsewhere. Network-FS deny-list for `state_dir`: nfs, nfs4, cifs, smb3, sshfs, fuse.sshfs, 9p. |
| Non-goals | NG-1 push designs B/C/D; NG-2 no GitHub write by the cycle (REST GET only; GraphQL POST only with a constant query without `mutation`), and the notice step after the cycle makes the one write, the approval-cancelled notice comment of `issue_watch/notice.py`; NG-3 no Project writes; NG-4 no session constraint beyond the deployment gate; NG-5 no daemon mode, no in-cycle retry, at most one automatic Orca replay, next cycle, gated; never a fresh launch. |
| Intended owner | Candidate 1: assignee set exactly {own login} (OD-3), stricter than the claim's own rule. |
| Project unreadable | Fail closed, no label-only mode (OD-4). |
| Open decisions OD-1..OD-11 | Taken at their recommended defaults; every [PROPOSAL] value is listed in section 14. |
| Refactor-log notes | PF-016 kept: a prompt `ValueError` is still recorded as pre-pending `failed` and retried. PF-019 kept: the launcher Protocol stays as the test seam. PF-047 kept: runbook steps 3, 7, 9 stay separate. PF-031 deferred to FU-11, PF-048 deferred to FU-12. |

## 3. Corrections to the issue text and earlier notes

Each row was checked against the code on this branch. "Assumed" is what the issue text, the brainstorm notes or the spec implied; "Actual" is what the code says; "Design consequence" is how this document absorbs it. These rows are also the list of code-versus-spec differences reported at hand-off.

| # | Assumed | Actual (verified) | Design consequence |
|---|---|---|---|
| C1 | The poller can reuse a GitHub CLI wrapper in `superclaude.pr_submit.ci` | `src/superclaude/pr_submit/ci.py` is a pure classifier (`classify_checks` line 25; `_evidence_is_zero` line 58); nothing under `pr_submit` runs a subprocess. | `issue_watch.runner` is new. `_evidence_is_zero` is only the precedent for an int-not-bool check (FR-012). |
| C2 | `find_orca` can be imported and injected | `src/superclaude/cli/install_user_setup.py:198-221` `find_orca() -> str \| None` is private, takes no argument, and calls `shutil.which` and `subprocess.run` directly (timeout 10 at line 213; caught exceptions at line 217; `orca-cli` topic check at line 219). | `launch.find_orca(runner, which)` mirrors it with injected seams. `_ORCA_CLIS` (line 35) is imported, not copied. `test_find_orca_parity.py` drives the original by monkeypatching `shutil.which` and `subprocess.run` and checks both agree. |
| C3 | `parse_origin_url` is an importable helper | It lives in a skill script, `src/superclaude/skills/sc-issue-protocol/scripts/origin_repo.py:86-99`, not in an importable package. Its regexes (lines 65-69) match `github.com` case-sensitively; only `check_claim` (line 102) compares owner/repo case-insensitively. `read_origin` (lines 156-174) runs `git remote get-url origin` with no `-C` and no timeout. | `launch.parse_origin` mirrors the parse rules. The poller runs `git -C <abs worktree> remote get-url origin` with a timeout and compares the parsed `owner/repo` case-insensitively with `ironbellyorg/ironclaude`. `test_origin_parity.py` loads the script with `importlib.util.spec_from_file_location` and checks both parsers on one table. |
| C4 | `write_prepared_bytes` gives full crash safety and the file modes | `src/superclaude/cli/engine/atomic.py` (re-exported by `cli/swarm/atomic.py`) `write_prepared_bytes(path: Path, data: bytes) -> int` writes a same-directory `mkstemp` file, fsyncs it and `os.replace`s it; it does not fsync the directory, does not chmod, and needs the parent to exist. | `record` calls it, then fsyncs the state directory itself (NFR-011). `mkstemp` already creates 0600. `init-state` creates the directory with mode 0700. |
| C5 | Paging can reuse `fetch_rest` as-is | `sc-pr-submit-protocol/scripts/poll-augment-review.sh:48-77` uses a 1000-page cap and the argv order `gh api <path> --method GET -F per_page=100 -F page=N`. | Only the paging rule is reused: a page under 100 ends the read, a repeated id fails, the read must complete. The 5-page cap and the argv order `gh api --method GET <path> ...` are the poller's own (spec section 3). |
| C6 | The claim and the watcher share one owner rule | `src/superclaude/skills/sc-issue-protocol/refs/claim.md:41-42`: another assignee means STOP, self-assigned means continue, and an unassigned issue is accepted (the claim then runs `--add-assignee @me`, line 47). | `predicates.is_intended_owner` is a strict subset: exactly {own login}. Confirms PF-001. |
| C7 | The claim reads the own login with `--include` | `claim.md:26` uses `gh api user -q .login`, no headers. | The `gh api user --include` header parse (status line, headers, blank line, JSON body) is the poller's own. Its exact output shape is UNVERIFIED (section 15). |
| C8 | `make lint` and `make lint-architecture` are separate gates | `Makefile:48` `lint: lint-architecture`, then `uv run ruff check .` (line 50). | Gate list in section 13 notes that `make lint` already runs `lint-architecture`. |
| C9 | The architecture lint checks import layers | `src/superclaude/tools/arch_lint.py` has three rules only: rebinding a `contracts.__all__` name (lines 164-186), a string literal equal to an `ID_PATTERNS` body (188-209, docstrings skipped), and redefining a canonical class (211-228). `Makefile:467-476` (Check 11) scans `src/superclaude/cli/`. | The NFR-014 dependency rules need a new AST test, `tests/issue_watch/test_module_boundaries.py`. The package must not rebind `ID_PATTERNS`, `THRESHOLDS` or any other `contracts.__all__` name and must not contain an `ID_PATTERNS` body literal such as `FR-\d+(?:\.\d+)?` (`contracts/__init__.py:64-77`). None of the poller's regexes collides. |
| C10 | A make target checks formatting | No make target runs `ruff format --check`; `make format` (Makefile:53-55) rewrites files. CI runs `ruff format --check src/ tests/` (`.github/workflows/test.yml:106`) with `ruff==0.15.20` (`pyproject.toml:54`). | The gate list adds `uv run ruff format --check src/ tests/`. |
| C11 | Tests run serially | CI runs pytest with `-n auto` (xdist, `test.yml:47`). | Every test uses `tmp_path`, `monkeypatch.setenv` and no shared global state; the two-process lock test uses its own state directory. |
| C12 | New pytest markers can be added freely | `pyproject.toml:114` sets `--strict-markers`. | No new marker. The existing `property_based` marker (`pyproject.toml:135`) may tag the NFR-001 property test. |
| C13 | The spec's gate list is complete | CI also runs `make verify-deps` (`test.yml:123`), `make lint-architecture` (135) and the format check (106). | Section 13 lists them. |
| C14 | `tests/issue_watch/test_cli.py` can sit in a package-less folder | `tests/cli_portify/test_cli.py` already exists; same basenames in two rootless folders collide under pytest's default import mode. | `tests/issue_watch/__init__.py` is required (as `tests/pr_submit/__init__.py`). |
| C15 | A property-testing library is available | `hypothesis` is not a dependency: `pyproject.toml` mentions it only in the `property_based` marker text (line 135). NFR-012 forbids a new dependency. | The NFR-001 property test is a table-plus-generator test over a fixed hostile corpus and seeded `random` strings, not `hypothesis`. |
| C16 | Orca's retry flag and unknown-outcome code are documented in the repo | `--retry-launch`, `agent_session_operation_unknown` and the launch reply JSON appear nowhere in the repository; it documents only `agent launch` and `--surface terminal` (`src/superclaude/core/CLAUDE.md:48-50`). `--retry-launch` is in the Orca 1.4.245 help. | The error code and reply JSON are UNVERIFIED (section 15), modelled by `_assumed_shape` fixtures, confirmed by FU-1. |
| C17 | The poller could live next to other CLI code as `select.py` or `filters.py` | No `issue_watch` or `issue-watch` name exists anywhere in the repo; a module named `select` would shadow the standard library module. | Module names follow NFR-014: `predicates.py`, `record.py`; no `select`. |
| C18 | Importing `write_prepared_bytes` is free of side effects | `import superclaude.cli.swarm.atomic` first runs `swarm/__init__.py`, which loads click and the `swarm.commands` tree. | Accepted (both are already loaded by `main.py`); `record` imports it lazily inside `save` so `status` and the unit tests of pure functions stay light. |
| C19 | `find_orca` rejects every malformed topic list | `install_user_setup.py:219` sits outside the `try`, so a topic list holding a non-dict raises an uncaught `AttributeError`. | `launch.find_orca` rejects a non-dict element; the parity test excludes that one input and pins the difference. |
| C20 | A retry is `<orca> agent launch --retry-launch op-1 --json` (FR-015) | `orca agent launch --help` (1.4.245): re-issue "the same command from the same directory on the same host with --retry-launch <operationId>". | Q2 answered A by the owner on 2026-12-02: the full-argv form (FR-015 is read this way). `status` prints the full original argv plus `--retry-launch <id>`, with `cwd` (section 10.2), while the retry gate is closed and the retry is not closed. The one automatic replay (W11, behind `launch.AUTO_RETRY_ALLOWED`, False) runs the same argv, built only by `launch.retry_argv` from stored values. |
| C21 | `--method GET` is style | `gh api --help` (2.103.3): the method becomes POST when parameters are added with `-F`/`-f`. | `--method GET` is mandatory on every G2 to G7 argv; a test rejects any `-F` argv without it. |
| C22 | `Retry-After` is readable on every rate-limited reply | Only G1 uses `--include`; G2 to G7 return bodies and stderr only. | A per-issue rate limit always clamps to 3600 s with `rate_limit_clamped` (FR-028). |
| S1 | FR-016's GWT, read literally, reaches a second candidate after a launch | FR-016's own text: "a second eligible candidate is never reached". | Section 6.3: the text wins; after one launch the remaining candidates get no stamp and no decision line. |

## 4. Command interface

### 4.1 Verbs (FR-026)

The Click group is `issue_watch_group`, exposed as `superclaude issue-watch`. Every verb takes `--config <path>` (default `~/.config/superclaude/issue-watch.json`); the spec names it for `once` (spec section 8) and the other verbs need the same file to find `state_dir`. There is no flag-only interface: labels, `project_id`, worktree, approvers file and `state_dir` come only from the config.

| Verb | Flags | Lock | Writes | External calls | Exit codes it can return |
|---|---|---|---|---|---|
| `once` | `--dry-run`, `--config <path>` | Non-blocking `flock`, whole cycle | `dispatch.json` (not in dry-run), `audit.jsonl`, `dry-run.json` (dry-run only) | `gh`, `git`, Orca probe, Orca launch (not in dry-run) | 0, 2, 3, 4, 5, 6, 7, 75 |
| `status` | `--json`, `--config <path>` | None (read-only) | None; no file's mtime changes (FR-021) | None | 0 healthy, 1 unhealthy (age above 900 s, no qualifying cycle, or three bad cycles in a row), 2 config invalid, 6 store unreadable |
| `slo` | `--json`, `--config <path>` | None (read-only) | None; no file's mtime changes, no audit file is created | None | 0 the report was computed (it is a report, not an alert), 2 config invalid, 6 store unreadable or missing |
| `check-config` | `--config <path>` | None | None | None | 0 valid, 2 invalid or platform unsupported or network-FS `state_dir` |
| `init-state` | `--config <path>` | Creates it | Creates `state_dir` (0700), `dispatch.json` (0600), `lock` (0600) | None | 0 created, 2 config or platform, 6 a store already exists or the directory is unwritable |
| `reset <N> --forfeit-guarantee` | `--config <path>` | Non-blocking `flock` | Removes entry N, or the compact tombstone row of N (section 7.4, T-13); appends its `consumed_at` to `consumed_log` (not for a blocked entry, whose start is given back, section 7.4, T-19); one audit line | None | 0 done, 2 usage (entry not `abandoned`/`unknown`, a compact claimed row, or flag missing), 6 store, 75 lock held |
| `reset --rate-limit` | `--config <path>` | Non-blocking `flock` | Clears `next_permitted_at`; one audit line | None | 0, 6, 75 |

`reset` with both `<N>` and `--rate-limit`, or with neither, is a usage error (exit 2). `reset <N>` without `--forfeit-guarantee` is a usage error. `reset <N> --forfeit-guarantee` prints, on success, that issue N may now be launched a second time. `status` exit 1 is this design's choice (the spec defines status content, not its code): it means the last completed cycle is too old, none completed, or three bad cycles ended in a row (section 10.2), so the FU-4 alert is a poller that runs `status` and alerts on a non-zero exit.

### 4.2 Configuration file (FR-027)

JSON, because Python 3.10 has no `tomllib` (`pyproject.toml:16` `requires-python = ">=3.10"`). Loaded by `cycle.load_config(path) -> Config`; validated by the same function `check-config` uses.

| Field | Type | Required | Default | Validation (failure gives exit 2, `config_invalid` unless noted) |
|---|---|---|---|---|
| `schema_version` | int | yes | none | Equals `1` |
| `enabled` | bool | no | `false` | A JSON boolean; `false` makes `once` exit 0 `not_enabled` before any external call |
| `labels.trigger` | string | no | `issue-watch:trigger` | Non-empty, at most 50 characters, no control characters; matched exact and case-sensitive |
| `labels.approval` | string | no | none | Do not set it: the approval is the organization issue field `Approved` set to `Yes` (R35). A config that sets it to anything other than the default pseudo label is rejected with `config_invalid` (the loader at `src/superclaude/cli/issue_watch/cycle.py:247-254` accepts only the default value, which stands for the field) |
| `project_id` | string | yes | none | Matches `^PVT_[A-Za-z0-9_-]{1,64}$` [PROPOSAL; Projects v2 node-id prefix is UNVERIFIED, FU-3] |
| `owner_account_id` | int | no | absent | If present, an `int` (not `bool`) in 1..10^20−1; a mismatch with `gh api user` `.id` is exit 2 `account_id_mismatch` at cycle time |
| `worktree` | string | yes | none | Absolute path, existing directory (`worktree_invalid`) |
| `approvers_file` | string | when `approver_roles` is `"off"` and there is no `approvers_source` | none | Absolute path; file rules below (`approvers_invalid`). Never given together with `approvers_source`. With `approver_roles` `"on"` a config may give neither key (roles only, the generated shape, issue 1715) |
| `approvers_source` | object | no | none | Retired (issue 1715). `{repo, branch, path}`: the only value accepted is repo `IronbellyOrg/IronClaude`, branch `integration` and a `path` under `.github/issue-watch-approvers/` ending `.txt`; anything else is `config_invalid`. With `approver_roles` `"on"` it is ignored; with `"off"` the list is read once per cycle (`setup` section 3.7). The text rules below apply to the text read; the file checks (owner, mode, symlink) apply only to the saved copy `approvers-cache.json` |
| `approval_excluded_ids` | list of int | no | empty | Account ids whose approval never counts; wins over every other source |
| `approver_roles` | string | no | `"off"` | `"off"` or `"on"`. `"on"`: holders of the maintain or admin role approve, the approvers file may hold no ids, and no list is needed |
| `approval_launch_account_allowed` | bool | no | `true` | By default the launch account approves through its role like any role holder; `false` opts out |
| `repo` | string | no | `IronbellyOrg/IronClaude` | `owner/name`, and the owner is `IronbellyOrg` or `IronbellyGroup`, compared ignoring case (`cycle.ALLOWED_ORGS`, issue 1715) |
| `state_dir` | string | no | `${XDG_STATE_HOME:-$HOME/.local/state}/superclaude/issue-watch/` | Absolute after expansion; not on a deny-listed filesystem (`state_dir_unwritable` is exit 6 only when writing fails; a network FS is exit 2 `config_invalid`) |

Unknown keys are rejected (exit 2), so a typo such as `enable` cannot silently leave the poller on its default. Timeouts, caps and the lease are module constants, not config (section 14): the spec makes them [PROPOSAL] values for the owner to confirm after the shadow run, not operator knobs.

**Approvers file rules (FR-027, T13).**

| Rule | Check |
|---|---|
| Exists and is a regular file | `os.lstat` then `stat.S_ISREG`; a symlink is rejected |
| Owned by the effective UID | `st_uid == os.geteuid()` |
| Not group- or other-writable | `st_mode & (stat.S_IWGRP \| stat.S_IWOTH) == 0` |
| Content | One ID per line matching `^[1-9][0-9]{0,19}$`; lines that are blank or start with `#` are ignored; any other line makes the file invalid |
| Non-empty | At least one ID after filtering, unless `approver_roles` is `"on"`, when a file with no ID is valid (`validate_approvers(path, allow_empty=...)`; the validator refuses an empty file only when the key is off); duplicates collapse into a `frozenset[int]` |

**Approver rule (issue 753).** The approvers file is no longer the only list of who can approve. `predicates.verdict(snapshot, actor_id)` is the one membership function, used by `approval_of`, `implement_mover_check`, the `stage-status` plan-approval route and `claim-status`. In order: an id that is not a positive integer is `invalid_actor`; an id in `approval_excluded_ids` is refused (`excluded`; exclusions win over every other source); an id in the approvers file is allowed (source `static`); the launch account is refused (`launch_account`) only when `approval_launch_account_allowed` is false (the default is true, so it otherwise follows the role rule below; with `approver_roles` off it is `not_member`); with `approver_roles` `"on"` an id in the snapshot's role holders is allowed (source `role`), and a snapshot that could not be read refuses with `roles_unreadable` (fail closed); every other id is `not_member`. With no local approvers file the launch accounts are dropped from the listed ids. A config with no list (roles only) can then approve the launch account only through its own role. A config that still reads the retired source runs with `approver_roles` off, so there the launch account cannot approve at all. A generated config has no list. The snapshot (`ApproverSnapshot`, built by `github.approver_snapshot`) is read once per watcher cycle and once per verb run and held in memory only. It is two `gh api` list calls of `repos/<owner>/<name>/collaborators`, one for each of `permission=maintain` and `permission=admin` (`-F affiliation=all -F per_page=100`, paged; `argv_role_holders`), so the staleness bound is one cron period plus the 240 s cycle deadline and the cost is 2 extra calls per cycle, at most 10. When the read fails on a config with no list, the cycle writes the warning, cleans up old entries and stops before it looks for an issue: exit 3 `approvers_unreadable`, or for a rate limit exit 5 with the wait stored. With a list the cycle goes on. The operator view of this rule is `docs/designs/issue-watcher-setup.md` section 3.

`check-config` prints the file's mtime (UTC ISO 8601; in source mode `approvers_source`, `approvers_commit` and `approvers_origin` instead, setup runbook section 3.3), then the lines of `cycle.roster_report`: the entry count (`approvers_file static_ids: <n>`, in source mode `approvers_source static_ids: <n>`; with no list the line `approvers: maintain and admin role holders only` instead, and no file time), `approver_roles: off|on`, the launch-account line and, with `--roles` or when the key is on, the role read and the transition report (setup runbook section 3.3). A config that names the retired source with roles on prints `note: approvers_source ignored (retired IronClaude list)`. It prints no ID from the file except in the lines `approvers_file_id_without_role`, `approver_gains_authority` and `approver_loses_authority`.

### 4.3 Exit codes (spec section 8)

| Code | Meaning | Reasons that produce it |
|---|---|---|
| 0 | Cycle complete (any number of launches), `disabled`, `disabled_mid_cycle`, `not_enabled` | `cycle_complete`, `disabled`, `disabled_mid_cycle`, `not_enabled`; every skip reason |
| 1 | An unexpected exception out of the cycle, written by `once` only ([PROPOSAL]) | `cycle_crashed` |
| 2 | Usage, config, platform, origin, Orca probe | `config_invalid`, `approvers_invalid`, `platform_unsupported`, `worktree_invalid`, `origin_mismatch`, `orca_not_found`, `account_id_mismatch` |
| 3 | GitHub auth, scope, timeout, non-JSON, approvers list unreadable (issue 900), or the role list unreadable on a config with no list (issue 1715) | `login_invalid`, `gh_auth_failed`, `gh_timeout`, `gh_non_json`, `project_read_failed`, `approvers_unreadable` |
| 4 | Discovery truncated or duplicated | `truncated`, `discovery_duplicate` |
| 5 | Rate limited | `rate_limited`, `rate_limit_clamped` |
| 6 | Store or lock | `store_invalid`, `store_missing`, `lock_missing`, `lock_invalid`, `state_dir_unwritable` |
| 7 | An entry was written `failed`, `unknown` or `abandoned` `spawn_error` this cycle | `prompt_invalid`, `revalidation_transient`, `launch_unknown`, `spawn_error` |
| 75 | Lock held or the lock inode changed | `lock_held` |

**Precedence (OD-10).** When several conditions hold, the cycle exits with the first of 2, 6, 7, 5, 3, 4. In practice most are mutually exclusive because each voids the cycle at once; the combinations that can occur are 7 with 5 (a `failed` entry was written, then a later read is rate limited: exit 7, both audited) and 7 with 3 (a `failed` entry, then a shared read times out: exit 7). Exit 75 applies only when the lock was not taken, or its inode changed, and nothing else ran. Precedence is computed by one pure function, `cycle.resolve_exit(conditions: frozenset[int]) -> int`.

## 5. Component architecture

### 5.1 Module diagram

```text
                       superclaude.cli.main  (registers issue_watch_group after reflect, line 561)
                                   |
                                   v
 +-----------------------------  cli.py  ------------------------------+
 | Click group + 7 verbs; maps CycleResult -> sys.exit code; no logic  |
 +---------------------------------------------------------------------+
            |                        |                         |
            v                        v                         v
 +--------------------+   +---------------------+   +--------------------+
 | cycle.py           |   | record.py           |   | audit.py           |
 | Config, Clock,     |-->| Store Protocol,     |   | AuditLog: append,  |
 | run_cycle(),       |   | FileStore, Lock,    |   | rotate, stderr     |
 | resolve_exit(),    |-->| transitions, sweep, |   | fallback, reason   |
 | budget + deadline  |   | DISABLED, migrate   |   | enum               |
 +--------------------+   +---------------------+   +--------------------+
   |        |      |                 |
   |        |      +-----------------|------------------------------+
   v        v                        v                              v
 +-----------------+   +------------------------+   +------------------------------+
 | github.py       |   | predicates.py          |   | launch.py                    |
 | typed reads:    |-->| frozen dataclasses +   |   | build_claim_prompt,          |
 | user, discovery,|   | pure Section 3 checks, |   | find_orca(runner, which),    |
 | events, issue,  |   | CLAIM_MARKER,          |   | parse_origin, check_origin,  |
 | comments, items;|   | is_intended_owner      |   | Launcher Protocol,           |
 | paging, rate    |   +------------------------+   | OrcaLauncher, ORCA_AGENT     |
 | limits, budget  |                                 +------------------------------+
 +-----------------+                                          |
        |                                                     |
        v                                                     v
 +------------------------------------------------------------------------+
 | runner.py: Runner Protocol, SubprocessRunner (argv list, shell=False,  |
 | timeout, stdin=DEVNULL, 500-byte stderr cap), CommandResult            |
 +------------------------------------------------------------------------+
        |
        v
   gh  /  git  /  orca-ide | orca      (subprocess; stubs on PATH or FakeRunner in tests)

 External reuse:  record.py   -> superclaude.cli.swarm.atomic.write_prepared_bytes
                  launch.py   -> superclaude.cli.install_user_setup._ORCA_CLIS
```

### 5.2 Responsibilities

| Module | Owns | Never does |
|---|---|---|
| `runner.py` | `CommandResult` dataclass; `Runner` Protocol; `SubprocessRunner.run(argv, timeout)` which rejects a `str` argv with `TypeError`, runs `subprocess.run(list, shell=False, capture_output=True, text=True, timeout=t, stdin=DEVNULL)`, truncates stderr to 500 bytes (T11), and maps `TimeoutExpired` to `CommandResult(timed_out=True)` and `OSError` to `CommandResult(spawn_error=...)` | Parse JSON; know about `gh` |
| `github.py` | Builds every `gh` argv from module constants (section 8); runs it through the runner with a timeout supplied by the cycle; parses JSON; follows paging; classifies replies into `ok`, `timeout`, `non_json`, `auth_failed`, `scope_missing`, `rate_limited`, `transient` (5xx), `failed`; counts calls against the per-cycle `CallBudget` | Decide eligibility; write state; read title, body or comment text |
| `predicates.py` | Frozen dataclasses (`Login`, `DiscoveredIssue`, `LabelEvent`, `IssueSnapshot`, `ProjectItem`, `MarkerEvidence`, `EditEvidence`); pure functions for each Section 3 definition; `CLAIM_MARKER`; `is_intended_owner`; `approval_of(events, ..., snapshot=...) -> ApprovalResult` (takes an `ApproverSnapshot`, not an approver set), `implement_mover_check(events, project_id, snapshot)` (same), `verdict(snapshot, actor_id)` (the one membership function) and the membership types; `eligibility_order(...)` | Any I/O or clock read; every time is a parameter |
| `record.py` | `Store` Protocol; `FileStore` (load, validate, migrate, save); `Lock` (open with `O_NOFOLLOW`, `flock`, inode check); `Entry` and `StoreDoc` dataclasses; one function per section 7 transition row; `sweep(store, now)`; `day_cap_count(store, now)`; `disabled_present(state_dir)`; `init_state(state_dir, now)` | Run commands; read the wall clock |
| `launch.py` | `ORCA_AGENT` constant; `build_claim_prompt(n)`; `find_orca(runner, which)`; `parse_origin(url)`; `check_origin(runner, worktree, timeout)`; `Launcher` Protocol; `OrcaLauncher.launch(...) -> LaunchOutcome` | Write state (it returns an outcome; the cycle writes) |
| `audit.py` | `AuditLog.append(line)` (one `os.write` on an `O_APPEND` fd), `AuditLog.rotate_if_needed()` (called only by a lock holder), `AuditLog.read_tail(budget_bytes) -> AuditTail` (a read-only, lock-free tail reader over `audit.jsonl` and `audit.jsonl.1`, bounded by `STATUS_TAIL_BYTES`), `AuditLog.read_history(budget_bytes) -> AuditTail` (the same reader over `audit.jsonl` and `audit.jsonl.1` to `.4`, bounded by `HISTORY_TAIL_BYTES`; both walk the files through one private method that skips a file whose `st_dev` and `st_ino` were already read), `stderr_fallback(line)`; the `REASONS` frozenset with kind and exit per reason; line builders `cycle_line(...)`, `decision_line(...)`, `warning_line(...)` | Contain issue text (the builders accept only typed scalar fields) |
| `cycle.py` | `Config` and `load_config`; `validate_approvers`; `Clock` Protocol and `SystemClock`; `Deadline` (240 s, 5 s floor, 120 s launch cutoff); `run_cycle(deps, dry_run) -> CycleResult`; `resolve_exit`; `status_report(store, audit, now)`; the pure reducers `classify_cycle`, `cycle_streak` (the three-bad-cycles rule of `status`), `shadow_acceptance` (the W6 shadow-run check) and the NFR-013 reducer `slo_numbers(lines, store, now)` with its reader `slo_report(store, audit, now)` | Call `subprocess` directly |
| `cli.py` | `issue_watch_group` and its verbs; builds the real `Deps` (runner, store, launcher, clock); prints `status` and `slo`; translates `CycleResult.exit_code` to `sys.exit` | Business logic |

`slo_numbers` lives in `cycle.py` because NFR-014 fixes the module list; it is a pure reducer. Its reader `slo_report` and the read-only verb `slo` (issue 820) read the audit files and print the four numbers (section 10.3).

### 5.3 Dependency rules (NFR-014)

Allowed intra-package imports. Anything not listed is forbidden; `tests/issue_watch/test_module_boundaries.py` walks each module's AST and fails on any other `superclaude.*` import.

| Module | May import from the package | May import from elsewhere in `superclaude` | Third-party |
|---|---|---|---|
| `runner` | none | none | none |
| `predicates` | none | none | none |
| `audit` | none | `superclaude.cli.engine.atomic` | none |
| `github` | `runner`, `predicates` | none | none |
| `record` | `predicates` (types only, for `Entry` fields that hold an issue number) | `superclaude.cli.swarm.atomic` | none |
| `launch` | `runner` | `superclaude.cli.install_user_setup` (`_ORCA_CLIS` only) | none |
| `cycle` | `runner`, `github`, `predicates`, `record`, `launch`, `audit` | `superclaude.cli.engine.atomic`, `superclaude.cli.engine.clock` | none |
| `notice` | `runner`, `github`, `predicates`, `record`, `audit` | `superclaude.cli.engine.atomic` | none |
| `read_token` | `generate` | none | none |
| `cli` | `cycle`, `record`, `audit`, `launch`, `runner`, `defaults`, `dispatch`, `generate`, `notice`, `read_token` | none | `click` (already a dependency, `pyproject.toml` dependencies) |

Import cost note (verified): `superclaude.cli.swarm.atomic` itself only re-exports from `cli/engine/atomic.py`, which imports only the standard library, but importing it executes `swarm/__init__.py`, which imports `click` (line 90) and the whole `swarm.commands` tree (line 164). `install_user_setup` imports `install_hooks` (line 31), which uses only the standard library. Both costs are paid once per `once` process and are acceptable for a 5-minute batch job; the alternative (copying 25 lines of `write_prepared_bytes`) would contradict NFR-014's "reuses". `cli.py` imports the package lazily from `main.py`, so `superclaude --help` is unaffected beyond today's eager imports.

Arch lint: `src/superclaude/tools/arch_lint.py` has three rules only, constant rebinding (lines 164-186), ID-pattern literal duplication (188-209) and class shadowing (211-228), all keyed to `superclaude.contracts.__all__`. No proposed name (`CLAIM_MARKER`, `ORCA_AGENT`, `REASONS`, `Store`, `Entry`, `Lock`) is in that `__all__` (`contracts/__init__.py:302-313`), and no proposed regex literal equals an `ID_PATTERNS` body (`contracts/__init__.py:64-77`). The lint therefore passes without an `# arch-lint: allow-duplicate` marker. It enforces no import layering, which is why the boundary test above exists.

### 5.4 Protocols and seams

Exactly four Protocols, as NFR-014 fixes. Signatures only.

```text
runner.py
  @dataclass(frozen=True)
  class CommandResult:
      argv: tuple[str, ...]
      returncode: int | None          # None when timed_out or spawn_error
      stdout: str
      stderr: str                     # at most 500 bytes
      timed_out: bool
      spawn_error: str | None         # OSError class name, never its message text
      duration_s: float

  class Runner(Protocol):
      def run(self, argv: list[str], timeout: float) -> CommandResult: ...

record.py
  class Store(Protocol):
      state_dir: Path
      def load(self) -> StoreDoc: ...                  # raises StoreError(reason)
      def save(self, doc: StoreDoc) -> None: ...       # atomic + dir fsync
      def lock(self) -> AbstractContextManager[None]:  # raises LockHeld / LockError(reason)
      def disabled(self) -> bool: ...
      def disabled_since(self) -> datetime | None: ...

launch.py
  class Launcher(Protocol):
      def launch(self, orca: str, worktree: Path, prompt: str,
                 timeout: float) -> LaunchOutcome: ...

  @dataclass(frozen=True)
  class LaunchOutcome:
      kind: Literal["launched", "unknown", "spawn_error"]
      operation_id: str | None
      detail: str                     # one of a fixed set: "exit_nonzero", "timeout", ...

cycle.py
  class Clock(Protocol):
      def now(self) -> datetime: ...                   # tz-aware UTC
      def monotonic(self) -> float: ...
```

| Seam | Production value | Test value | Used by |
|---|---|---|---|
| `Runner` | `SubprocessRunner()` | `FakeRunner(script: dict[tuple[str, ...], CommandResult \| Callable])`; any argv not in the script returns `returncode=99` and is recorded as unexpected (NFR-005) | `github`, `launch.find_orca`, `launch.check_origin`, `OrcaLauncher` |
| `Store` | `FileStore(state_dir)` | `FileStore(tmp_path)` (real files) or `CrashingStore` that raises at the k-th write (crash injection) | `cycle`, `cli` |
| `Launcher` | `OrcaLauncher(runner)` | `RecordingLauncher(outcomes)`; or the real `OrcaLauncher` over a `FakeRunner` | `cycle` |
| `Clock` | `SystemClock()` | `FakeClock(start, step)` with `advance(seconds)` | `cycle` (passes `now` into `record` and `predicates`) |
| `which` | `shutil.which` | a dict lookup | `launch.find_orca` |
| `Deps` bundle | `cli.build_deps(config)` | constructed directly in tests | `cycle.run_cycle(deps: Deps, dry_run: bool) -> CycleResult` |

`Deps` is a frozen dataclass (`runner`, `store`, `launcher`, `clock`, `audit`, `config`, `which`, `host`), not a Protocol. `host` is `socket.gethostname()` in production and a constant in tests.

## 6. Poll cycle

### 6.1 Sequence (non-dry-run, one launch)

```text
cron     cli        cycle          record/Store     github(gh)        launch(git/orca)    audit
 |  once  |            |                 |                |                   |              |
 |------->| load_config, platform, enabled, approvers, worktree (no external call)          |
 |        |--run_cycle->|                |                |                   |              |
 |        |            |--lock()-------->| flock NB, O_NOFOLLOW, inode check  |              |
 |        |            |--disabled()---->|                |                   |              |
 |        |            |--load()-------->| validate/migrate; next_permitted_at |              |
 |        |            |--user()------------------------->| gh api user --include (call 1)   |
 |        |            |--check_origin()------------------------------------->| git -C       |
 |        |            |--sweep(now)---->| pending->abandoned; lease report  |              |
 |        |            |--discover()--------------------->| gh issue list (call 2)           |
 |        |            | order candidates (considered map), local checks      |              |
 |        |            |  per candidate (<= 10):          |                   |              |
 |        |            |--events/comments/edits/items---->| GET pages (cap 35 incl. 5 reserved)
 |        |            |  first eligible candidate:       |                   |              |
 |        |            |--blocked-by list---------------->| GET pages         |              |
|        |            |--find_orca() (cached)------------------------------->| skills list  |
 |        |            |--build_claim_prompt(n)           |                   |              |
 |        |            |--re-read issue/events/items----->| 5 reserved calls  |              |
 |        |            |--blocked-by list again---------->| reserved call     |              |
|        |            |--day_cap_count(now)------------->|                   |              |
 |        |            |--disabled()---->|                |                   |              |
 |        |            |--check_origin() (not cached)------------------------>| git -C       |
 |        |            |--save(pending)->| launches=1, consumed_at, fsync     |              |
 |        |            |--launch()------------------------------------------->| orca agent launch
 |        |            |--save(launched|unknown|abandoned, considered)->|     |              |
 |        |            |--append decision lines, cycle line, rotate_if_needed----------------->|
 |        |<-CycleResult(exit)                               |                   |              |
 |<-exit--|            | lock released on context exit     |                   |              |
```

### 6.2 Steps

Each step lists the external calls it may make and its failure exit. "Stop" means: write any entry already decided, append the cycle line, release the lock, exit.

| # | Step | Calls | On failure | FR |
|---|---|---|---|---|
| 1 | Platform check (`sys.platform == "linux"`), `load_config`, `enabled` (skipped in dry-run), `validate_approvers` (only when there is a local approvers file), worktree absolute and a directory, network-FS check of `state_dir` via `/proc/self/mountinfo` | 0 | 2 (`platform_unsupported`, `config_invalid`, `approvers_invalid`, `worktree_invalid`); `enabled: false` exits 0 `not_enabled` | FR-001, FR-027, FR-013 |
| 2 | `store.lock()` | 0 | 75 `lock_held` (held, or inode changed); 6 `lock_missing`/`lock_invalid` | FR-017 |
| 3 | `store.disabled()` | 0 | 0 `disabled` | FR-018 |
| 4 | `store.load()`; migrate lower version; check `next_permitted_at` | 0 | 6 `store_missing`/`store_invalid`; 5 `rate_limited` if now < `next_permitted_at` | NFR-011, FR-028 |
| 5 | `github.user()`: login, id, `Date` header; login regex; `owner_account_id` compare; record skew | 1 | 3 `gh_auth_failed`/`gh_timeout`/`gh_non_json`/`login_invalid`; 2 `account_id_mismatch`; 5 on rate limit | FR-002 |
| 6 | `launch.check_origin(worktree)` | 1 git | 2 `origin_mismatch` | FR-025 |
| 7 | `record.sweep(store, now)`: every `pending` -> `abandoned` `pending_orphan`; every `launched` past `lease_expires_at` -> `abandoned` `claim_not_observed` (dry-run: report only) | 0 | none | Section 7 |
| 8 | `github.discover(login)` | 1 | 3; 4 `truncated`/`discovery_duplicate`; 5; warning at >= 80 | FR-003, FR-004 |
| 9 | Order candidates: never-examined first (ascending number), then by `considered[n]` ascending; drop to `max_candidates` | 0 | none | FR-023 |
| 10 | Per candidate, local checks: entry state (`already_dispatched`, `in_backoff`), day cap (`day_cap`) | 0 | skip | Section 3 Eligible, FR-024 |
| 11 | Per candidate, GitHub checks in order: marker (for every entry state that can reach `claimed`), approval events, edit timestamps, `projectItems`, then, after the Project and stage gates and before the ship gate, the `dependencies/blocked_by` list (G10): an open blocker is skipped `blocked`; a list that cannot be read in full writes one `blockers_unreadable` warning and the start goes on. A started entry with no claim marker that is due for T-19 reads the same list | 1 to 3 per read type, paged | skip with reason; 3 `project_read_failed` on missing scope; 5 on rate limit; `budget_exhausted` when the next read would breach 30 (35 minus 5 reserved) | FR-005 to FR-009, FR-022, NFR-009 |
| 12 | First fully eligible candidate: `find_orca` (cached), `build_claim_prompt`, re-read, then the blocker list again with a reserved call, day cap, DISABLED, origin re-check, `pending` write, spawn | probe 1 to 2; re-read 5 (issue, events, `Approved` field events, items, blocker list; one per page); git 1; orca 1 | probe: 2 `orca_not_found`; prompt: `failed` `prompt_invalid`; re-read: `blocked` (open blocker), `revalidation_failed` or `failed` `revalidation_transient`; DISABLED: 0 `disabled_mid_cycle`; origin: 2; launch outcome per section 8.4 | FR-010 to FR-014 |
| 13 | Final `store.save`: outcome entry, `considered` stamps (every examined candidate except `budget_exhausted`), pruned to the discovery set | 0 | 6 `state_dir_unwritable` | FR-023 |
| 14 | Health stamp: only an exit-0 cycle that is not DISABLED, `not_enabled`, `disabled_mid_cycle` or dry-run writes `last_completed_cycle_at` | 0 | none | FR-021 |
| 15 | Audit: decision lines, then the cycle line; `rotate_if_needed` before the first append (lock held) | 0 | stderr fallback | FR-020 |

`last_completed_cycle_at` is a store field this design adds (section 7.2) so `status` need not read the audit tail; it rides the step-13 save. `disabled_since` is the `DISABLED` mtime, read with `os.stat`.

Dry-run differences: step 1 ignores `enabled`; steps 7, 12 and 13 compute but do not write `dispatch.json`; step 12 stops before `find_orca` and reports `probe: skipped` and `would_launch: <n>`; the shadow `considered` map and shadow launch timestamps go to `dry-run.json` in step 13; step 14 is skipped; every line carries `"dry_run": true`.

### 6.3 Quantity flow

| Stage | Count in | Count out | Bound |
|---|---|---|---|
| Discovery reply | 0..99 issues (100 or more is exit 4) | same, de-duplicated (a duplicate is exit 4) | 1 call |
| Owner pre-filter | n | n (discovery already filters by `--assignee`; `is_intended_owner` re-checks) | 0 calls |
| Candidate ordering | n | min(n, 10) | `max_candidates` 10 |
| Local checks | k | k' (minus `already_dispatched`, `in_backoff`, `day_cap`) | 0 calls |
| GitHub checks | k' | eligible set E, examined until the first eligible | 30 calls (35 minus 5 reserved) |
| Launch | first of E | 0 or 1 | `max_launches_per_cycle` 1; day cap 50 per rolling 24 h |
| Re-read | 1 | 0 or 1 | 5 reserved calls |

Calls per cycle:

| Case | Shared calls | Per-issue calls | Total | Per hour at 12 cycles | Share of 5,000/h |
|---|---|---|---|---|---|
| Idle (no trigger issues) | 2 (`api user`, discovery) | 0 | 2 | 24 | 0.48% |
| Worst | 2 | 35 (30 for checks plus 5 re-read) | 37 | 444 | 8.88% |
| W workspaces on one login | ×W | ×W | ×W | ×W | ×W |

Orca probe calls (`skills list --json`) and `git` calls do not use the GitHub allowance and are not in the 35-call cap; they are bounded by the cycle deadline (section 8.4). Examined candidates in a cycle: k = min(10, floor((35 − 5) / r)) where r is the per-candidate read count (FR-016 GWT). With one page per read and r = 5 (marker, events, `Approved` field events, edit timestamps, items), k = min(10, 6) = 6. A candidate that reaches the blocker read spends one call more.

"Examined" stops at the first eligible candidate: after the launch, and after any launch-step outcome, later candidates are neither read nor stamped (FR-016, PF-029). A candidate skipped locally (step 10) is stamped, because it was examined.

**Spec tension resolved here (S1).** FR-016's GWT says cycle 1 with 15 eligible issues "examines k and launches 1"; the same requirement says "a second eligible candidate is never reached". This design keeps the safety sentence: k bounds a cycle in which every candidate skips. The FR-016 test has two cases: (a) 15 issues that all skip on a GitHub check: cycle 1 examines k, cycle 2 starts with the 15 − k unexamined; (b) 15 eligible: cycle 1 examines 1 and launches 1. Owner question Q1 (section 16).

## 7. Dispatch record

### 7.1 Files in `state_dir`

| File | Mode | Created by | Written by | Read by |
|---|---|---|---|---|
| `state_dir/` | 0700 | `init-state` (`os.makedirs(mode=0o700)`, then `os.chmod` to defeat umask) | none | all verbs |
| `dispatch.json` | 0600 | `init-state` | `once` (not dry-run), `reset` | `once`, `status`, `reset` |
| `lock` | 0600 | `init-state` (`O_CREAT \| O_EXCL \| O_NOFOLLOW`) | nobody (only `flock`ed) | `once`, `reset` |
| `audit.jsonl`, `.1`..`.4` | 0600 | first append (`O_CREAT \| O_APPEND`, mode 0600) | every exit of `once` and `reset` | `status`, `slo` |
| `dry-run.json` | 0600 | first dry-run | `once --dry-run` only | `once --dry-run` only |
| `DISABLED` | operator's choice | operator (`touch`) | nobody | `once`, `status` |

### 7.2 Store schema (`dispatch.json`, `schema_version` 4)

```text
{
  "schema_version": 4,                      # int; > 4 or not int -> exit 6 store_invalid
  "created_at": "2026-11-07T15:00:00Z",     # set once by init-state; approval floor (Section 3 (d))
  "next_permitted_at": null | "<UTC>",      # FR-028; cleared by reset --rate-limit
  "last_completed_cycle_at": null | "<UTC>",# design addition for FR-021 (section 6.2 step 14)
  "considered": { "<issue>": "<UTC>" },     # FR-023; keys are decimal strings (JSON object keys)
  "consumed_log": [ "<UTC>", ... ],         # FR-024; consumed_at of reset entries, pruned after 24 h
  "entries": { "<issue>": Entry },          # one per issue number
  "completed": { "<issue>": { "kind": "claimed" | "exhausted", "since": "<UTC>", "floor": "<UTC>", "approval_event_id": <int or null> } }
}                                           # issue 821: a finished issue as a compact row (T-17); an issue is in entries or completed, never both
```

Entry (every field always present; absent values are `null`):

| Field | Type | Set when | Mutable |
|---|---|---|---|
| `issue` | int 1..999999999 | entry created | no |
| `state` | `pending` \| `launched` \| `unknown` \| `failed` \| `abandoned` \| `claimed` | each transition | yes |
| `attempts` | int >= 0 | +1 on each pre-pending `failed` | yes (never reset except by entry removal) |
| `launches` | int 0 or 1 | +1 in the `pending` write | only by `reset` (entry removal) |
| `operation_id` | str \| null | `launched`, or `unknown` when Orca's reply carried one | yes |
| `approver_id` | int \| null | `pending` write, `claimed` from marker | yes (latest approval) |
| `approval_event_id` | int \| null | as above | yes |
| `approved_at` | UTC \| null | as above | yes |
| `launch_cwd` | absolute path str \| null | `pending` write | no |
| `launch_login` | str \| null | `pending` write | no |
| `launch_account_id` | int \| null | `pending` write | no |
| `consumed_at` | UTC \| null | `pending` write | no (immutable, FR-024) |
| `pending_at` | UTC \| null | `pending` write | no |
| `created_at` | UTC | entry created | no |
| `updated_at` | UTC | every write of this entry | yes |
| `lease_expires_at` | UTC \| null | `launched` (now + 60 min) | no after set |
| `last_reason` | reason from the closed enum | every write | yes |
| `retry_at` | UTC \| null | T-14 (the one retry allowance was closed at this time; not proof that a process ran); the schema 3 migration stamps an `unknown` entry with its own `updated_at` | no after set (only T-14 writes it) |
| `launch_prompt` | str of at most 200 characters \| null | `pending` write (T-4): the exact prompt the first launch sent | no |

Validation on load (`record.validate(doc) -> StoreDoc`, raising `StoreError("store_invalid")`): exact key set at both levels; types as above; `issue` equals its key; `launches` in {0, 1}; `launches == 1` implies `consumed_at` and `pending_at` non-null; `state == "failed"` implies `launches == 0`; every time string parses as an aware UTC datetime ending `Z`; each `completed` row has exactly the keys `kind` (`claimed` or `exhausted`), `since`, `floor` and `approval_event_id`, its key is a decimal issue number, and an issue is in at most one of `entries` and `completed`. Failure is exit 6 with the file untouched (NFR-011).

Migration: `record.MIGRATIONS: dict[int, Callable[[dict], dict]]` maps version v to a pure function producing v+1 (`record.migrate(doc, migrations=...)` is the test seam). It holds three steps. Step 1 to 2 adds the empty `seen_status` and `rearmed` maps. Step 2 to 3 (`_migrate_2_to_3`) adds `launch_prompt` (null) and `retry_at` to every entry: `retry_at` is the entry's own `updated_at` when its state is `unknown`, else null. The step has no clock. A legacy `unknown` entry therefore arrives with its retry allowance closed and no bound prompt, so it is inspection only and is never replayed. An `entries` value that is not an object, and an entry that is not an object or lacks `state` or `updated_at`, pass through unchanged, so validation rejects the file as `store_invalid`. Step 3 to 4 (`_migrate_3_to_4`, issue 821) adds the empty `completed` map and changes nothing else. A store above version 4 is refused with exit 6, so a schema 3 binary stops on a migrated store; going back to an older binary needs the file saved before the upgrade. A migrated store is saved under the lock before any other step.

`dry-run.json`:

```text
{ "schema_version": 1, "considered": { "<issue>": "<UTC>" }, "shadow_launches": [ "<UTC>", ... ] }
```

An unparseable `dry-run.json` is replaced with an empty shadow (it carries no safety meaning) and a warning line is written; a non-dry-run cycle never opens it.

### 7.3 State machine

```text
                      prompt ValueError / transient re-read
          (none) ------------------------------------------> failed --attempts=3--> abandoned(attempts_exhausted)
            |  \                                              |  ^ backoff elapsed: eligible again
            |   \ own marker newer than current approval      |  |
            |    +------------------------------------------> claimed <------------------+
            |                                                 ^   ^                       |
            | all checks passed               (failed: marker)|   | own marker newer      |
            v                                                 |   | than pending_at       |
          pending --exit 0 + non-empty op id--> launched -----+---+                       |
            |  \                                   | lease end, no marker                  |
            |   \--timeout/malformed/op_unknown/   v                                       |
            |      non-zero/no id--> unknown    abandoned(claim_not_observed) -------------+
            |                          |
            +--OSError before child--> abandoned(spawn_error)
            +--found at cycle start--> abandoned(pending_orphan)

  unknown or abandoned(claim_not_observed) --no claim marker 60 min after the start, and a blocker open or closed since it (T-19)--> abandoned(blocked)
  abandoned or unknown --reset N --forfeit-guarantee--> (entry removed; consumed_at -> consumed_log, except for abandoned(blocked))
  claimed or abandoned(attempts_exhausted) --compaction at the commit point (T-17)--> compact row in completed
  compact row --issue examined, or read by discover and status (T-18)--> its entry again
  compact tombstone row --reset N --forfeit-guarantee--> (row removed)
  claimed: ends the launch path (only a person's move to Implement re-arms it, as in issue 891); after 10 days and absence from a complete read, while the saved file is above 1 MiB, it is kept as a row, never dropped.
  unknown: leaves only via claimed, reset, the blocked mark to abandoned(blocked) (T-19, which needs a blocker), or the one gated replay to launched (T-15; never on the lease alone).
```

### 7.4 Transitions (spec section 7, one function and one test each)

| # | From | Trigger | To | Field effects | Function |
|---|---|---|---|---|---|
| T-1 | (none) | `prompt_invalid` or `revalidation_transient` | `failed` | `attempts` 1, `launches` 0 | `record.fail(doc, n, reason, now)` |
| T-2 | `failed` | now >= `updated_at` + 10 min and `attempts` < 3 | eligible | none (re-runs every check) | `record.backoff_elapsed(entry, now)` |
| T-3 | `failed` | `attempts` reaches 3 | `abandoned` | `last_reason` `attempts_exhausted` | inside `record.fail` |
| T-4 | (none) or `failed` | all checks passed | `pending` | `launches` 1, `consumed_at`, `pending_at`, `launch_*`, approval fields | `record.mark_pending(doc, n, ctx, now)` |
| T-5 | `pending` | outcome `launched` | `launched` | `operation_id`, `lease_expires_at` | `record.mark_launched` |
| T-6 | `pending` | outcome `unknown` | `unknown` | `operation_id` if any | `record.mark_unknown` |
| T-7 | `pending` | outcome `spawn_error` | `abandoned` | `last_reason` `spawn_error` | `record.mark_spawn_error` |
| T-8 | `pending` | found by the sweep | `abandoned` | `last_reason` `pending_orphan` | `record.sweep` |
| T-9 | `launched` | now >= `lease_expires_at`, no marker | `abandoned` | `last_reason` `claim_not_observed` | `record.sweep` |
| T-10 | `launched`, `unknown`, `abandoned` | marker at or after `pending_at` − 300 s | `claimed` | `last_reason` `claimed` | `record.mark_claimed` |
| T-11 | (none) | marker after current approval | `claimed` | `launches` 0, `consumed_at` null | `record.mark_claimed` |
| T-12 | `failed` | marker after current approval | `claimed` | `launches` 0 | `record.mark_claimed` |
| T-13 | `abandoned`, `unknown`, or a compact `exhausted` row | `reset N --forfeit-guarantee` | removed | `consumed_at` appended to `consumed_log` if non-null (a row has none), except a blocked entry's (T-19), so its start stays given back; a compact `claimed` row is refused | `record.reset_entry` |
| T-14 | `unknown`, `retry_at` null | the recovery pass (gate on) replays the entry, or closes its allowance with no replay | `unknown` | `retry_at` = now; `last_reason` `retry_started` (a replay follows) or `retry_not_attempted` (closed with no replay); `updated_at` unchanged | `record.mark_retry_closed(doc, n, reason, now)` |
| T-15 | `unknown`, `retry_at` set, `last_reason` `retry_started` | the result of the replay | `launched` on `retry_launched`, else `unknown` | `retry_launched`: `lease_expires_at` = now + 60 min, `updated_at` = now; `retry_unknown`, `retry_refused`, `retry_protocol_fault`, `retry_spawn_error`: only `last_reason` changes; `operation_id`, `retry_at` and `launches` are always kept | `record.mark_retry_outcome(doc, n, outcome_reason, now)` |
| T-16 | `failed`, `launches` 0, the launch fields null | the cycle's final save, with the saved size above 1,048,576 bytes, the backoff elapsed and a complete discovery read that lacks the issue | removed | only `entries` changes; `consumed_log` is untouched; the attempt count is lost | `record.trim_store(doc, discovered, now, limit)` |
| T-17 | `claimed`, or `abandoned` with `attempts_exhausted`, `launches` 0 and no `consumed_at`, `pending_at` or `operation_id` | the cycle's final save, with the saved size above 1,048,576 bytes and a complete discovery read that lacks the issue; for `claimed`, `updated_at` at least 10 days before now | compact row in `completed` | the entry leaves `entries`; the row keeps `kind`, `since` (= `updated_at`), the re-arm `floor` and `approval_event_id`; an in-window `consumed_at` moves to `consumed_log`, so the day-cap count is unchanged; the launch folder, prompt, operation id, launch times and approver fields are lost; rows are never dropped | `record.compact_store(doc, discovered, now, limit)` |
| T-18 | compact row | the issue is examined by a cycle, or read by `discover` or `status` | its entry again (a `claimed` entry, or the `attempts_exhausted` tombstone) | for a `claimed` row, `pending_at` = the row's `floor`; an `exhausted` row becomes the `attempts_exhausted` tombstone with `pending_at` and `approval_event_id` null; a cycle that is not a dry run saves the entry back and drops the row, a dry run keeps the restored entry in memory, and `discover` and `status` only read the entry and save nothing | `record.rehydrate(doc, n)`, `record.expand_completed(doc)` |
| T-19 | `unknown`, or `abandoned` with `claim_not_observed`, with `pending_at` set | the cycle examines the issue, finds no claim marker, at least 60 minutes have passed since the later of `pending_at` and `retry_at`, and a complete `dependencies/blocked_by` read shows a blocker that is open or closed after `pending_at` | `abandoned` | `last_reason` `blocked`, `updated_at` = now; every other field is kept; its `consumed_at` leaves the day-cap count until a claim marker makes it `claimed` (T-10); trimming (T-16) and compaction (T-17) leave it in place | `record.mark_blocked(doc, n, now)` |

Every function takes the document and `now` and returns a new `StoreDoc` (no in-place mutation), so a crash between computing and saving leaves the old file intact. Any other (state, trigger) pair raises `TransitionError`; `test_record.py` has one case per row plus a table-driven test that every other pair raises. T-10 on an `abandoned` entry whose `pending_at` is null (an `attempts_exhausted` tombstone) uses the current approval as the window floor, as T-12.

### 7.5 Lease, backoff, caps and windows

| Rule | Window or value | Half-open check (`now` from the clock) |
|---|---|---|
| Lease (reporting only) | 60 min after `launched` | expired iff now >= `lease_expires_at` |
| `failed` backoff | 10 min after `updated_at` | elapsed iff now >= `updated_at` + 10 min |
| Day cap | 50 in (now − 24 h, now] | count `t` with now − 24 h < t <= now over every entry's `consumed_at` (not a blocked entry's, T-19) and `consumed_log` |
| `consumed_log` pruning | drop t <= now − 24 h | done in every saving cycle and in `reset` |
| Marker window | at or after `pending_at` − 300 s; else after the current `approved_at` | `marker_time >= pending_at - 300s` |
| Clock skew warning | \|local now − `Date` header\| > 60 s | one `clock_skew` warning line |

The day-cap window is closed at `now` and open at `now − 24 h`, which is the same half-open rule written from the other side: a `consumed_at` exactly 24 h old no longer counts.

### 7.6 Atomic write and lock protocol

**Save** (`FileStore.save`): serialise with `json.dumps(doc, sort_keys=True, indent=2, ensure_ascii=True).encode() + b"\n"`; call `write_prepared_bytes(state_dir / "dispatch.json", data)`; then `os.chmod(path, 0o600)`; then open `state_dir` with `os.open(dir, O_RDONLY | O_DIRECTORY)`, `os.fsync(fd)`, close. `write_prepared_bytes` already fsyncs the file and uses `tempfile.mkstemp`, whose files are created 0600, so the `chmod` is a guard against a pre-existing wider file, not the primary control (`cli/engine/atomic.py`). Sorted keys make "byte-identical" (FR-019) a stable property.

**Lock** (`FileStore.lock`):

| Step | Call | Failure |
|---|---|---|
| 1 | `fd = os.open(lock, O_RDWR \| O_NOFOLLOW \| O_CLOEXEC)` | `FileNotFoundError`: 6 `lock_missing`; `ELOOP` (symlink): 6 `lock_invalid`; `EISDIR`: 6 `lock_invalid` |
| 2 | `st = os.fstat(fd)`; require `S_ISREG` and `st_uid == geteuid()` | 6 `lock_invalid` |
| 3 | `fcntl.flock(fd, LOCK_EX \| LOCK_NB)` | `BlockingIOError`: 75 `lock_held` |
| 4 | `ps = os.stat(lock, follow_symlinks=False)`; require `(ps.st_dev, ps.st_ino) == (st.st_dev, st.st_ino)` and `os.fstat(fd).st_nlink > 0` | release; 75 `lock_held` |
| 5 | yield; on exit `flock(LOCK_UN)` and close | none |

Python's `os.open` raises `IsADirectoryError` for `O_RDWR` on a directory, and `OSError(ELOOP)` for `O_NOFOLLOW` on a symlink; the design maps both to `lock_invalid`. `reset` uses the same lock. `status` and `check-config` never take it.

**Write order within a launch** (crash points for NFR-005):

| Point | Durable state after a crash here | Next cycle |
|---|---|---|
| C1 before `pending` save | no entry (or `failed`) | re-evaluates normally; may launch once |
| C2 during `write_prepared_bytes` | old file (tmp unlinked or orphaned `dispatch.json.*.tmp`) | as C1; an orphaned tmp file is ignored |
| C3 after `pending` save, before spawn | `pending`, `launches` 1 | sweep makes it `abandoned` `pending_orphan`; no launch |
| C4 after spawn, before outcome save | `pending`, `launches` 1 | as C3 |
| C5 after outcome save, before audit | final state | no launch; the missing audit line is the only loss |

At no point can a rerun see `launches == 0` for an issue whose spawn may have started, which is the at-most-once argument.

## 8. External call contracts

### 8.1 GitHub argv (every one built by `github.py`, every one counted by `CallBudget`)

`R` below is the literal `IronbellyOrg/IronClaude`, a module constant `REPO`; `N` is a validated `int` rendered with `str(n)`; `P` is the page number 1..5.

| Id | Purpose | argv | Projection and fields | Paged | Cap slot |
|---|---|---|---|---|---|
| G1 | Own login (FR-002) | `gh api user --include` | parse the status line, headers, blank line, then JSON; keep `.login`, `.id`, header `Date` | no | shared |
| G2 | Discovery (FR-003) | `gh issue list --repo R --state open --label <trigger> --assignee <login> --json number,labels,assignees,state -L 100` | `number`, `labels[].name`, `assignees[].login`, `state` | no (`-L 100` with 100 as the fail-closed bound) | shared |
| G3 | Events (FR-005, FR-006, renamed check) | `gh api --method GET repos/R/issues/N/events -F per_page=100 -F page=P --jq EVENTS_JQ` | `EVENTS_JQ` = `[.[] \| {id, event, label: .label.name, actor_id: .actor.id, actor_login: .actor.login, actor_type: .actor.type, created_at}]` | REST pages | per issue |
| G4 | Claim marker (FR-009) | `gh api --method GET repos/R/issues/N/comments -F per_page=100 -F page=P --jq MARKER_JQ` | `MARKER_JQ` = `[.[] \| {id, login: .user.login, created_at, updated_at, marker: (.body \| contains("<!-- sc:issue:claim -->"))}]` | REST pages | per issue |
| G5 | Edit timestamps (Section 3 Unchanged) | `gh api graphql -f query=EDITS_QUERY -F number=N [-f after=<cursor>]` | issue `createdAt`, `lastEditedAt`; comments `nodes{databaseId author{login} createdAt lastEditedAt}`, `pageInfo{hasNextPage endCursor}` | GraphQL cursor | per issue |
| G6 | Project items (FR-007) | `gh api graphql -f query=PROJECT_ITEMS_QUERY -F number=N [-f after=<cursor>]` | `projectItems(first:100, after:$after){nodes{isArchived project{id} fieldValueByName(name:"Status"){... on ProjectV2ItemFieldSingleSelectValue{name}}} pageInfo{...}}` | GraphQL cursor | per issue |
| G7 | Re-read issue (FR-011) | `gh api --method GET repos/R/issues/N --jq REREAD_JQ` | `{number, state, labels: [.labels[].name], assignees: [.assignees[].login]}` | no | reserved |
| G3', G6' | Re-read events and items (FR-011) | as G3 and G6 | as above | as above | reserved |
| G10 | Blocker list (issue 999) | `gh api --method GET repos/R/issues/N/dependencies/blocked_by -F per_page=100 -F page=P --jq BLOCKERS_JQ` | `BLOCKERS_JQ` = `[.[] \| {id, state, closed_at}]` | REST pages | per issue; reserved for the second check before the claim is saved |

Rules every GitHub argv follows:

- `--method GET` is written on every REST path call. `gh api --help` (gh 2.103.3) states the default method becomes POST once parameters are added, so `-F per_page=100` without it would be a POST (NG-2). `test_security_invariants.py` asserts that every recorded `gh api` argv other than G1 and `graphql` contains `--method GET`.
- Both GraphQL queries pass `owner` and `name` as literal strings inside the constant (`repository(owner:"IronbellyOrg", name:"IronClaude")`), so no `{owner}` placeholder and no `-f owner=` value exists. A test asserts no query constant contains `mutation` (NG-2) and every constant contains the literal repository.
- No argv names `title`, `body` or a comment body field as an output field. The only body access is `contains(<marker>)` inside `MARKER_JQ`, evaluated by `gh`'s embedded jq; the Python process receives a boolean (T1, NFR-002).
- `--jq` output of a REST page is still a JSON array of at most 100 items, so the page-length rule below works on the projection.
- Project ids are compared in Python (`project.id == config.project_id`); the id never enters an argv, so a hostile config value cannot alter a query.

`EDITS_QUERY` and `PROJECT_ITEMS_QUERY` field names follow the public GraphQL schema as the spec states them; their reply shapes are UNVERIFIED (FU-1, FU-3) and are pinned by `_assumed_shape` fixtures (section 12).

### 8.2 Paging, truncation and reply classification

Paging for G3 and G4 mirrors the rule of `fetch_rest` (`poll-augment-review.sh:48-77`), not its argv or its cap:

| Condition | Result |
|---|---|
| Page length < 100 | read complete |
| Page length = 100 | fetch page P + 1 |
| P would exceed 5 | `events_incomplete` (G3) or marker unknown (G4; never counts as claimed) |
| An `id` already seen on an earlier page (line 72's check) | incomplete |
| Reply not a JSON array, item missing a field, `id` not a positive int | `events_unreadable` / marker read failed |
| Budget would be exceeded before the next page | `budget_exhausted` (the candidate is not stamped) |

GraphQL (G5, G6) is complete only when `hasNextPage` is false; a repeated `endCursor` or an empty cursor with `hasNextPage` true is incomplete (mirrors lines 133-140). The cap is 5 pages per read.

`github.classify(result: CommandResult) -> Reply` maps every runner result before any field is read:

| Observation | Kind | Effect |
|---|---|---|
| `timed_out` | `timeout` | shared read: exit 3 `gh_timeout`; re-read: `failed` `revalidation_transient`; other per-issue read: skip with that read's reason |
| exit 0, stdout parses as JSON (G1 after the header block) | `ok` | continue |
| exit 0, stdout not JSON | `non_json` | shared: exit 3 `gh_non_json`; per-issue: skip |
| stderr contains `HTTP 401` or `gh auth login` | `auth_failed` | exit 3 `gh_auth_failed` |
| GraphQL `errors[].type == "INSUFFICIENT_SCOPES"` or stderr names `read:project` | `scope_missing` | exit 3 `project_read_failed` |
| stderr contains `HTTP 403` or `HTTP 429` together with `rate limit` (case-insensitive), or a GraphQL error of type `RATE_LIMITED` | `rate_limited` | exit 5 (FR-028) |
| stderr contains `HTTP 5` followed by two digits | `transient` | as `timeout` |
| anything else | `failed` | G1 or G2: exit 3 `gh_auth_failed` (FR-002's GWT maps a plain exit 1 to it); per-issue: skip with that read's reason |

The stderr substrings and the GraphQL error type names are UNVERIFIED (no repo code classifies `gh` stderr; `pr_submit/ci.py` classifies check rollups, not `gh` errors). They live in one table constant in `github.py` so the live test can correct them in one place.

### 8.3 Rate-limit time

`gh` without `--include` does not expose headers, so a rate-limited per-issue call yields no `Retry-After` value. `github.retry_after(result) -> int | None` reads it only when present (G1 is the one call with `--include`). The persisted time is:

| Input | `next_permitted_at` | Reason |
|---|---|---|
| `Retry-After: s`, 0 < s <= 3600 | now + s | `rate_limited` |
| `x-ratelimit-reset: epoch`, within 3600 s | that instant | `rate_limited` |
| larger, absent, or unparseable | now + 3600 s | `rate_limit_clamped` |

Absent is clamped, so a rate limit hit on any call other than G1 always waits the full hour. This is the conservative reading of FR-028 and is listed for the owner in section 16.

### 8.4 Orca contract

Probe (`launch.find_orca(runner, which) -> str | None`):

| Step | Detail |
|---|---|
| Candidates | `install_user_setup._ORCA_CLIS` (`orca-ide`, then `orca`), resolved with the injected `which` |
| argv | `[<path>, "skills", "list", "--json"]`, timeout min(10, remaining) |
| Accept | exit 0, stdout is a JSON object, `topics` is a list, and some element is a `dict` whose `name == "orca-cli"` |
| Reject | anything else; a non-dict element is skipped, as in the original (changed with issue 1766, part 03: until then such a list was rejected) |
| Cache | per cycle, in the `OrcaLauncher` instance |

`orca skills list --help` (Orca 1.4.245) confirms the probe "reads bundled guide metadata locally without contacting the Orca runtime" and prints "a topics array", so the probe is safe before any GitHub call.

Launch argv (FR-013), 12 elements, or 14 with exactly `--retry-launch <id>` before `--json` when the cycle sends its own id; the 12-element list is built by `launch.launch_argv(orca, worktree, prompt) -> list[str]` and the 14-element form is `launch.retry_argv`, the same list with `"--retry-launch", <id>` before `"--json"`. The id is watcher-made (`launch.new_operation_id`: 13 digits of UTC milliseconds, a dash, 32 lowercase hex digits), saved with the `pending` entry before the call and kept when the launch ends `unknown`. A client-made id rests on the Orca source (`cli/agent-launch-request.js` lines 52-62 and 79-103) and on the live rows of the live-test record, so it is observed behaviour and not a promised contract. Caller-identity limit: a replay from another caller identity may be admitted as a new session (UNVERIFIED). The 12-element list:

```text
[orca, "agent", "launch", "--agent", ORCA_AGENT, "--worktree", "path:" + worktree,
 "--surface", "terminal", "--prompt", prompt, "--json"]
```

Every flag is listed by `orca agent launch --help` (Orca 1.4.245): `--agent`, `--worktree` with the `path:<path>` selector, `--surface chat|terminal`, `--prompt`, `--json`. The runner is called with `cwd=worktree` so a later operator retry from `launch_cwd` matches the help's rule "re-issue the same command from the same directory on the same host".

Outcome mapping (`LaunchOutcome.kind`):

| Child result | Kind | Entry |
|---|---|---|
| `OSError` raised by the runner before the child exists (`FileNotFoundError`, `PermissionError`) | `spawn_error` | `abandoned` `spawn_error` |
| `timed_out` (120 s) | `unknown` | `unknown` `launch_unknown` |
| exit 0, JSON object, operation id a non-empty `str` | `launched` | `launched`, `operation_id` |
| exit 0 without that id, non-JSON, non-zero exit, `agent_session_operation_unknown` anywhere in stdout or stderr | `unknown` | `unknown`, `operation_id` kept if one was parsed |

The JSON path of the operation id in a success reply is VERIFIED by the live test of 2026-12-02 (U2): `result.operationId`, pinned by the captured fixture `tests/issue_watch/fixtures/captured/orca_launch_success.json`. The path in a lost-reply error (`error.operation_id`) is still UNVERIFIED: the help says the id comes "from the error" when a reply is lost, and no lost reply could be produced (U3); the real error replies seen carry only `error.code` and `error.message`. `launch.OPERATION_ID_PATHS` is a tuple of the two key paths; the second is pinned by an `_assumed_shape` fixture.

### 8.5 Timeouts and the deadline

`cycle.Deadline(clock, total=240)` exposes `remaining()`. Every runner call gets `timeout = min(configured, deadline.remaining())`.

| Call | Configured | Guard |
|---|---|---|
| `gh` | 20 s | not started when `remaining() < 5` (the read is `budget_exhausted` per issue, or exit 3 `gh_timeout` when shared) |
| probe | 10 s | as `gh` |
| `git` origin | 10 s | as `gh` |
| Orca launch | 120 s, never shortened | not started when `elapsed() > 120`; the step ends with no entry and no reason other than a `budget_exhausted` decision line |

The worst case is therefore 120 s of reads, then a 120 s launch, ending at 240 s, inside the 300 s cadence; the final save and audit write need no external call. The notice step that `once` runs after the cycle (issue 775) uses what is left of the same 240 s and makes no call when nothing is left.

## 9. Security design

### 9.1 Threat controls and their tests

| # | Control in this design | Where | Test |
|---|---|---|---|
| T1 | Prompt from `build_claim_prompt(n)` only; G2 to G7 project no text; marker is a jq boolean | `launch.py`, `github.py` constants | `test_security_invariants.py::test_prompt_regex_property`, `test_no_text.py` |
| T2 | Latest `labeled` approval event; the actor passes `predicates.verdict` on the cycle's snapshot (approvers file, or role holder with `approver_roles` on, exclusions win); later `unlabeled` voids it | `predicates.approval_of` | `test_predicates.py` (outsider relabel, unlabel after approval) |
| T3 | `actor_type == "User"` and login not ending `[bot]` | `predicates.approval_of` | `test_predicates.py` (Bot type, `x[bot]` login) |
| T4 | Body, non-own comments and `renamed` events all older than the approval | `predicates.unchanged_since(approval, edits, events)` | `test_predicates.py` (edit 1 s after approval skips) |
| T5 | `REPO` constant; literal repository in GraphQL constants | `github.py` | argv scan: no `SuperClaude-Org`, no `{owner}` (NFR-003) |
| T6 | `Runner.run(argv: list[str])` raises `TypeError` on `str`; `shell=False` literal | `runner.py` | `test_no_shell.py` (AST), `test_runner.py` |
| T7 | `host` (`socket.gethostname()`) and `login` on every line | `audit.py` | audit schema test |
| T8 | 0600/0700; `created_at` floor; exit 6 on damage | `record.py` | `test_record.py`, truncated and missing fixtures |
| T9 | Only G1 to G7 forms | `github.py` | `FakeRunner` exits 99 on any other argv; NFR-002 prefix test |
| T10 | Deployment gate; no permission flag in the argv; the mode itself is the recorded verdict per session kind (runbook section 14.1.2) | runbook | launch argv equality test (12 elements, or 14 with exactly `--retry-launch <id>` before `--json` when the cycle sends its own watcher-made id, no extra flag; the id is saved with the `pending` entry before the call and kept when the launch ends `unknown`; client-side id source `cli/agent-launch-request.js` lines 52-62 and 79-103; a replay from another caller identity may be admitted as a new session: UNVERIFIED) |
| T11 | Closed audit schema; stderr capped at 500 bytes and kept out of audit lines | `runner.py`, `audit.py` | `test_no_text.py` with a `PWNED-TITLE` stderr |
| T12 | `max_candidates`, call cap, day cap, exit 4 at 100 | `cycle.py`, `record.py` | `test_cycle.py` budget and acceptance tests |
| T13 | `lstat`, `S_ISREG`, `st_uid`, mode `& 0o022 == 0`, line regex, at least one ID (none is allowed when `approver_roles` is `"on"`) | `cycle.validate_approvers` | `test_cycle.py` (0664, empty, foreign owner, login line, symlink) |
| T14, T15 | none in v1 (residual) | n/a | n/a |
| T16 | runbook step 10 | `docs/designs/issue-watcher-setup.md` | none (procedure) |
| T17 | `orca-cli` topic required; non-dict topics rejected | `launch.find_orca` | `test_find_orca_parity.py` (screen-reader stub answering non-JSON) |

### 9.2 What crosses each trust boundary

| Data | From | Reaches Python as | Reaches the prompt | Reaches audit or store |
|---|---|---|---|---|
| Issue number | discovery | `int` after `type(x) is int` and 1..999999999 | yes, as digits | yes |
| Label names | discovery, events | `str`, compared for equality with config labels | no | no |
| Assignee logins | discovery, re-read | `str`, compared with the own login | no | no |
| Actor login, id, type | events | `str`, `int`, `str` | no | `approver_id` (int) only |
| Comment author login | G4, G5 | `str`, compared with the own login | no | no |
| Comment or issue body | never fetched as text | `bool` (`marker`) | no | no |
| Blocker list | G10 | `int` id, `state` compared with `open` and `closed`, `closed_at` as a `datetime` after strict ISO parse | no | no |
| Timestamps | G3 to G5 | `datetime` after strict ISO parse | no | `approved_at` |
| Project id, Status option | G6 | `str`, compared with config and the allowed Status names (`Research`, `Spec`, `Plan`, `Implement`, `Debug`) | no | no |
| `gh` stderr | runner | `str`, at most 500 bytes | no | no (stderr fallback lines carry a reason only) |
| Orca stdout | launch | parsed JSON; only the operation id kept | no | `operation_id` after `^[A-Za-z0-9._:-]{1,128}$` |

The operation id regex is a design addition: the id is printed by `status` as part of a shell command the operator copies, so it must not carry shell metacharacters. An id that fails it is stored as `null` and the outcome is `unknown`.

### 9.3 D3 enforcement path

The prompt is built from the `int` held in the candidate's `DiscoveredIssue.number`, which `github.discover` produced with `type(v) is int and 1 <= v <= 999_999_999` (a `bool` fails `type(v) is int`). `build_claim_prompt` repeats the check and returns `f"/sc:issue --claim {n} --pipeline {level} --stage {stage}"`. Nothing else is passed to `launch_argv` except constants, the resolved Orca path and the configured worktree. The property test draws `n` from integers, hostile strings, floats and booleans, and asserts every recorded `--prompt` matches `^/sc:issue --claim [1-9][0-9]{0,8} --pipeline (?:none|worktree|full(?: --submit)?) --stage (?:research|spec|plan|implement|debug)$` or, for a Ready claim, `^/sc:issue --claim [1-9][0-9]{0,8} --pipeline (?:worktree|full(?: --submit)?)$`. Because hypothesis is not a dependency (C15), the property test is a seeded `random.Random(331)` loop of 2,000 draws plus the FR-012 edge list, tagged with the existing `property_based` marker (C12).

## 10. Observability

### 10.1 Audit line schema

One JSON object per line, written with one `os.write` on an `O_WRONLY | O_APPEND | O_CREAT` fd (mode 0600). Keys are sorted; `ensure_ascii=True`.

| Key | Cycle line | Decision line | Warning line | Type |
|---|---|---|---|---|
| `kind` | `"cycle"` | `"decision"` | `"warning"` | str |
| `ts` | yes | yes | yes | UTC str |
| `host`, `login` | yes | yes | yes | str, str or null |
| `cycle_id` | yes | yes | yes | `uuid4().hex` |
| `dry_run` | yes | yes | yes | bool |
| `exit` | yes | no | no | int |
| `reason` | yes | yes | yes | enum (`audit.REASON_TABLE`, 77 names) |
| `gh_calls`, `duration_ms` | yes | no | no | int |
| `blocker_reads` | yes (the requests made for blocker lists) | no | no | int, 0 or more |
| `issue` | no | yes | optional | int |
| `state` | no | yes, when an entry was written | no | enum |
| `approver_id`, `approval_event_id`, `approved_at` | no | yes (null when not reached) | no | int, int, str |
| `discovery_count` | optional | no | `discovery_count` warning | int |
| `clock_skew_s` | yes | no | `clock_skew` warning | int |
| `note` | no | `"re-approved"` when the approval event changed | no | str |

`rate_remaining`, titles, bodies, label names and stderr text are never keys (NFR-006, T11). `audit.REASONS` is a `frozenset` of the 59 keys of `audit.REASON_TABLE`, which are the spec's reason table plus the two [PROPOSAL] names `cycle_complete` and `cycle_crashed` added during the build (the full table, grouped by exit code, is in section 10.2 of [issue-watcher-setup.md](issue-watcher-setup.md)); `audit.line(...)` raises `ValueError` on any other reason, so a typo fails the first test that hits it.

Rotation (`AuditLog.rotate_if_needed`, called only with the lock held): if `audit.jsonl` is at least 5 MiB, `os.replace` `.3` to `.4`, `.2` to `.3`, `.1` to `.2`, current to `.1`, then a directory fsync. The exit-75 path appends and never rotates.

Stderr fallback (`audit.stderr_fallback(reason, exit)`): one JSON line with `kind`, `ts`, `host`, `exit`, `reason` only, used for a crash, an exit 2 before `state_dir` is known, and exit 6 `state_dir_unwritable`.

### 10.2 `status` output

`status` reads local files only, with plain `open(..., "rb")` (no lock, no write): `dispatch.json`, the `DISABLED` mtime, the kept launch prompts beside the store, and the tail of `audit.jsonl` (and `audit.jsonl.1` with the remaining budget), at most 256 KiB in total (`STATUS_TAIL_BYTES`). The tail is read once, by `cycle._status_tail` through `AuditLog.read_tail`, and that one read feeds `cycle_streak`, the retry reasons, `approver_roles_warning` and the two objects `last_discovery` and `skip_counts`. `status` calls neither GitHub nor Orca. The audit read creates, renames and touches no file. Exit 0 when healthy and no alert; 1 when unhealthy (age above 900 s or never completed) or when three bad cycles ended in a row; 2 when the configuration is invalid; 6 when the store is unreadable. Exits 2 and 6 are unchanged: the store is read first, so exit 6 wins over the audit rule.

`status --json` fields:

| Field | Type | Source |
|---|---|---|
| `healthy` | bool | age <= 900 |
| `last_completed_cycle_age_seconds` | int or null | now − `last_completed_cycle_at` |
| `disabled_since` | UTC str or null | `DISABLED` mtime |
| `next_permitted_at` | UTC str or null | store |
| `counts` | object state -> int | entries |
| `day_cap_used` | int | `record.day_cap_count(doc, now)` |
| `stale` | list of `{issue, state, last_reason, updated_at}` | `unknown` or `abandoned` `pending_orphan` older than 24 h |
| `blocked` | list of `{issue, updated_at}` | entries `abandoned` with reason `blocked` (T-19); `counts` still shows them under `abandoned`. The text form prints `blocked: N` and, per issue, that the cause is not proven and that the person confirms no claim session runs before `reset <n> --forfeit-guarantee` |
| `retry` | list of `{issue, operation_id, cwd, argv, retry_state, retry_at, retry_reason}` | `unknown` entries with an `operation_id` and a stored launch directory |
| `cycle_streak` | object: `count` (0 to 3), `alert` (bool), `last_bad_reason` (an audit reason, `unknown_reason` or null), `window_complete` (bool), `skipped_lines` (int), `unknown_exits` (int), `evidence` (`complete`, `error`, `missing`, `limited` or `short`) and, only after a read error, `read_error` (`audit_unreadable`) | the audit tail, through `cycle.cycle_streak` |
| `approver_roles_warning` | object (`role_read_kind`, `wait_s`) or null | the newest `approver_roles_unreadable` warning of the last cycle in the audit tail, through `cycle._roles_warning` |
| `last_discovery` | object: `count` (int or null), `sample` (`latest`, `previous` or `unknown`), `warning` (bool or null; true when `count` is `DISCOVERY_WARN`, 80, or more) and `evidence` (`error`, `missing`, `partial`, `limited` or `complete`) | the newest valid `discovery_count` of a real `cycle` line in the audit tail, through `cycle._tail_facts` |
| `skip_counts` | object: `by_reason` (reason -> int, or null when no audit file was read), `evidence` (as above) and `ignored_lines` (int) | the real `decision` lines of the audit tail whose reason is of kind `skip` in `audit.REASON_TABLE`, through `cycle._tail_facts` |

`retry[].argv` is the original 12-element launch argv with `--retry-launch <operation_id>` inserted before `--json`, rebuilt from the entry, `ORCA_AGENT` and `build_claim_prompt(issue)`; the text form prints it with `shlex.join`. This follows `orca agent launch --help` ("re-issue the same command ... with --retry-launch"), which differs from the spec's shorter form (section 3, C20). The `<orca>` element is the first `_ORCA_CLIS` name on PATH, resolved with `shutil.which` and no probe, so `status` stays read-only.

`cycle_streak` is the FU-4 rule: `alert` is true when the newest three counted `cycle` lines of the audit tail ended in a bad exit with no good cycle in between. `cycle.classify_cycle` sorts each `cycle` line, in this order:

| Order | Line | Class |
|---|---|---|
| 1 | `dry_run` is true | neutral: a dry run neither raises nor clears |
| 2 | `exit` is 3, 4, 5, 6 or 7 (`ALERT_EXITS`) | bad |
| 3 | `exit` is 0 and `reason` is `cycle_complete` | good: only a completed cycle clears a run |
| 4 | `exit` is 0 with any other reason (`disabled`, `not_enabled`, ...) | neutral: a planned stop cannot clear an alert |
| 5 | `exit` is 1, 2 or 75 | neutral by default (exit 2 can hide a 3 or 4 of the same cycle, because `resolve_exit` keeps one exit per cycle; the owner may add 2 to `ALERT_EXITS`) |
| 6 | any other integer | neutral, counted in `unknown_exits` |

A line whose `exit` is not exactly an integer, or whose `dry_run` is not exactly a boolean, is counted in `skipped_lines` and decides nothing. The walk goes from the newest line to the oldest and ends at the first good line or the third bad line; `count` stops at 3, and there is no time window (the 900 s age rule is the only time guard). An undecided window never raises the alert: `evidence` says why (`missing`: no audit evidence; `limited`: the budget cut the window; `short`: everything readable was read and it was not enough; `error`: an unreadable log). The rule is level-triggered and `status` stores nothing: a run cleared by one good cycle is forgotten, so the poller must run `status` at least once per cycle period (at most one cycle period apart) or it can miss an alert that a later good cycle cleared. Cycles the rule cannot see (exit 1 `cycle_crashed` and the exit 2 and exit 6 paths that write only to stderr) are covered by the age rule, not by this one.

### 10.3 SLO helper

`cycle.slo_numbers(lines: Iterable[dict], doc: StoreDoc, now) -> SloNumbers` reduces `audit.jsonl.4` to `audit.jsonl` (oldest first) plus the store to NFR-013's four numbers: (a) p95 of the `launched` decision `ts` minus its `approved_at`; (b) share of exit-0 cycle lines over 7 days, excluding `disabled`, `not_enabled` and `dry_run`; (c) share of `launched` entries that reached `claimed` before `lease_expires_at`; (d) count of `stale` entries. It is a pure reducer with a fixture test. Issue 820 (W12, FU-10) added its reader and a verb:

- `AuditLog.read_history(budget_bytes=HISTORY_TAIL_BYTES) -> AuditTail` reads `audit.jsonl` and `audit.jsonl.1` to `.4` and returns the lines oldest first, under the same rules as `read_tail` (section 10.2): read-only, lock-free, plain `open(..., "rb")`, no gap bridged when a file was cut, `OSError` becomes `read_error`. `HISTORY_TAIL_BYTES` is the whole rotation set (five files of `ROTATE_BYTES`) plus 1 MiB, 27262976 bytes.
- Design constraint DC-1 (the race argument of the reader needed a budget below `ROTATE_BYTES`) is met by a handle-identity guard: `read_tail` and `read_history` walk the files through one private method that keeps every handle open and skips a file whose `(st_dev, st_ino)` equals one already read. A rotation between two `open` calls then cannot count a line twice, and a budget above `ROTATE_BYTES` is safe.
- `cycle.slo_report(store, audit, now) -> dict` reads the store first (a `StoreError` is raised before any audit file is opened), then `read_history`, and returns the four numbers with `window_days`, `lines_read`, `skipped_lines`, `files_read`, `oldest_line_ts`, `evidence` and `read_error`: typed scalars and file names only. `evidence` is `error` when the reader set `read_error`, else `missing` when no audit file was read, else `limited` when the budget cut a file before its start, else `complete`. `window_days` is the window of (b) only: (a) and (c) use every launched line that was read.
- `superclaude issue-watch slo [--json]` prints that report. It is read-only like `status` (no lock, no write, no audit file created). It exits 0 whenever the report was computed, 2 for an invalid configuration and 6 for a missing or unreadable store: it is an operator report and not an alert sink.

`status` keeps `read_tail` with its small budget, because a poller runs it every cycle. Who posts the numbers, whether a `status` field replaces the verb, and the first live enable date are open owner decisions (FU-10, section 16).

## 11. Files to create or change

| Path | Purpose |
|---|---|
| `src/superclaude/cli/issue_watch/__init__.py` | Package marker; exports nothing |
| `.../issue_watch/runner.py` | `Runner` Protocol, `SubprocessRunner` (argv list, `shell=False`, timeout, 500-byte stderr cap) |
| `.../issue_watch/github.py` | `REPO`, argv builders G1 to G7, jq and GraphQL constants, paging, `classify`, `CallBudget` |
| `.../issue_watch/predicates.py` | Pure eligibility checks (approval, owner, unchanged, project, marker window) |
| `.../issue_watch/record.py` | `Store` Protocol, schema, migrations, transitions, lock, atomic save |
| `.../issue_watch/launch.py` | `Launcher` Protocol, `find_orca`, `parse_origin`, `build_claim_prompt`, `launch_argv`, outcome parse, `ORCA_AGENT` |
| `.../issue_watch/audit.py` | `REASONS`, line builders, `AuditLog` append and rotation, the readers `read_tail` and `read_history`, stderr fallback |
| `.../issue_watch/cycle.py` | `Clock` Protocol, `Deadline`, `run_cycle`, `slo_numbers`, `slo_report` |
| `.../issue_watch/cli.py` | click group `issue_watch_group` and the seven verbs; exit-code mapping only |
| `src/superclaude/cli/main.py` | Two lines after line 561, same pattern as `reflect_group` (lines 559 and 561) |
| `tests/issue_watch/__init__.py`, `conftest.py` | Package marker (C14); `FakeRunner`, `FakeClock`, `FakeLauncher`, `tmp_state` fixtures |
| `tests/issue_watch/test_{runner,github,predicates,record,launch,audit,cycle,cli}.py` | One file per module |
| `tests/issue_watch/test_{cli_e2e,security_invariants,crash_injection,concurrency,no_shell,no_text,origin_parity,marker_contract,find_orca_parity,module_boundaries,slo_helper}.py` | Spec-named and design-added cross-cutting tests |
| `tests/issue_watch/fixtures/_assumed_shape/*.json` | Assumed `gh` and Orca replies, replaced by FU-1 |
| `tests/issue_watch/stubs/gh`, `stubs/orca` | Executable PATH stubs for `test_cli_e2e.py` |
| `docs/designs/issue-watcher-setup.md` | Runbook steps 1 to 10 for the owner |

Not changed: `pyproject.toml` (no dependency, no marker, no entry point), `Makefile`, CI, any file under `.claude/`. `docs/designs/issue-watcher-live-test.md` is written by the owner during FU-1. No primitive is added, so the installed-path rule is not engaged.

## 12. Tests

No test runs a real `gh`, `orca`, `git` or network call. Every external effect goes through a fake or a PATH stub.

| Seam | Fake | Rule |
|---|---|---|
| `Runner` | `FakeRunner(script: dict[tuple[str, ...], Reply])` | records every argv; unknown argv returns exit 99 and fails the test at teardown |
| `Clock` | `FakeClock(now, mono)` with `advance(s)` | the only time source; no `sleep` |
| `Launcher` | `FakeLauncher(outcomes)` | records argv and cwd; can raise |
| `Store` | `CrashingStore(real, crash_at="C1".."C5")` | raises `SystemExit` at the named point (section 7.6) |
| PATH | `stubs/gh`, `stubs/orca` (bash; scenario file in, argv log out) | stub dir prepended to `PATH` as in `tests/pr_submit/test_conflict_e2e.py`; a guard asserts `shutil.which("gh")` is the stub |

| Test | Checks |
|---|---|
| `test_crash_injection.py` | per C1 to C5, run, crash, rerun: total fresh launches per issue ≤ 1 (NFR-005) |
| `test_concurrency.py` | two `multiprocessing` processes on one `tmp_path` store: one exits 75 `lock_held`, one launch total |
| `test_cycle.py::test_fifty_cycles` | 50 cycles over a changing fixture: `launches` never exceeds 1 per issue |
| `test_cycle.py::test_acceptance_property` | for N in {1, 2, 49, 50, 51, 99}: at most 1 launch per cycle; after 24 h of cycles exactly min(N, 50) launched and the rest `day_cap`; after +24 h the freed slots launch min(N − 50, 50) more |
| `test_no_shell.py` | AST: no `shell=True`, no `os.system`, no `subprocess` outside `runner.py` |
| `test_no_text.py` | hostile titles, bodies and stderr (`PWNED-TITLE`) never appear in audit, store, prompt or stdout |
| `test_module_boundaries.py` | AST import graph matches section 5.3; no module named `select` |
| `test_marker_contract.py` | `CLAIM_MARKER` occurs in `refs/claim.md` and `templates/claim-comment.md`, read through the dual surface |

## 13. Gates, sync and packaging

| Gate | Source | Note |
|---|---|---|
| `uv run pytest tests/issue_watch/ -v` | spec line 366 | fast loop |
| `make test` | `Makefile:13-15` | CI uses `-n auto` (`test.yml:47`), C11 |
| `make lint` | `Makefile:48-50` | includes `lint-architecture` (C8); ruff 0.15.20, select `E,F,I,N,W,TID`, line length 88, py310 (`pyproject.toml:54,174-184`) |
| `uv run ruff format --check src/ tests/` | `test.yml:106` | no make target (C10) |
| `make verify-deps` | `Makefile:356-358`, `test.yml:123` | passes with no new dependency |
| `make verify-sync` | `Makefile:166`, `test.yml:131` | unaffected: nothing under skills, agents, commands, hooks or templates changes |
| `make sync-dev` | `Makefile:109` | preparation, not a gate |

The Python floor is 3.10 (`pyproject.toml:16`, CI `test.yml:22`): no `tomllib`, no `datetime.UTC` (use `timezone.utc`). Packaging needs nothing: hatchling includes the new package under `src/superclaude/`, and the `superclaude` entry point (`pyproject.toml:71`) reaches it through `main.py`.

## 14. Defaults ([PROPOSAL] values)

| Value | Default | Reason |
|---|---|---|
| `max_launches` per issue | 1 | one poller launch per approval (at level `none` the claim session it starts ends after its comments and a coordinator starts the worker; D2 superseded 2026-11-14 and 2026-11-17) |
| `max_launches_per_cycle` | 1 | caps blast radius of a bad cycle |
| `max_candidates` | 10 | OD-11 (alternatives 5, 8); at r = 5 the call cap already limits k to 6 (section 6.3), so 10 is a ceiling |
| call cap | 35, 5 reserved | worst cycle 37 calls, 8.88% of 5,000 an hour |
| page cap per read | 5 | 500 events or comments; beyond is `events_incomplete` |
| day cap | 50 per rolling 24 h | bounds sessions the owner must review |
| `max_attempts`, backoff | 3, 10 min | transient Orca faults clear within minutes |
| lease | 60 min | a claim normally lands within minutes; reporting only |
| timeouts | gh 20 s, probe 10 s, git 10 s, Orca 120 s, deadline 240 s | fits the 300 s cadence (section 8.5) |
| skew tolerance | 300 s | equals the cadence |
| rate-limit clamp | 3600 s | primary limit window |
| stderr cap | 500 bytes | enough for classification, too small for a body |
| audit rotation | 5 MiB, 4 files | about 60 days of cycle lines per file at about 300 bytes a line |
| health age, stale age | 900 s, 24 h | three missed cycles; NFR-013 (d) |
| shadow run | 24 h | covers one day-cap window |
| state dir | `${XDG_STATE_HOME:-$HOME/.local/state}/superclaude/issue-watch/` | XDG convention |
| operation-id regex | `^[A-Za-z0-9._:-]{1,128}$` | design addition (section 9.2) |

## 15. Commands and flags cited

| Command or flag | Source | Status |
|---|---|---|
| `gh api --method GET`, `-F`, `-f`, `--include`, `--jq` | `gh api --help`, gh 2.103.3 | verified; POST default with parameters (C21) |
| `gh issue list --repo --state --label --assignee --json --limit` | `gh issue list --help`, gh 2.103.3 (`--limit` default 30) | verified; the JSON field names `number`, `labels`, `assignees` are UNVERIFIED: check `gh issue list --json` with no value lists them |
| `gh api user --include` output layout | none | UNVERIFIED: capture one reply, confirm status line, `Date`, `Retry-After`, blank line, JSON body |
| REST events fields (`event`, `actor.id`, `actor.type`, `label.name`, `created_at`, `id`) | none in repo | UNVERIFIED: capture `repos/IronbellyOrg/IronClaude/issues/<n>/events` |
| GraphQL `userContentEdits`, `projectItems`, `fieldValueByName` | none in repo | UNVERIFIED: run `EDITS_QUERY` and `PROJECT_ITEMS_QUERY` once with `gh api graphql` |
| Rate-limit and auth stderr substrings | none | UNVERIFIED: record real stderr for 401, 403 secondary limit and 429 |
| `gh label create --repo IronbellyOrg/IronClaude` | spec runbook step 2 | UNVERIFIED: `gh label create --help` |
| `orca agent launch --agent --worktree path:<abs> --prompt --surface terminal --json`, `--retry-launch` | `orca agent launch --help`, Orca 1.4.245-aidev02 | verified flags; reply JSON (`outcome.kind`, `receipt.detail`, operation id path) UNVERIFIED |
| `agent_session_operation_unknown` | none (C16) | UNVERIFIED: provoke a lost reply in FU-1 |
| `orca skills list --json` (`topics`, `orca-cli`) | `orca skills list --help`; `install_user_setup.py:198-221` | verified |
| `git -C <abs> remote get-url origin` | `origin_repo.py:156-174` (without `-C`) | verified form; `-C` is standard git |
| `fcntl.flock`, `os.O_NOFOLLOW`, `os.O_CLOEXEC` | Python standard library, Linux | verified for Linux; other platforms exit 2 `platform_unsupported` |
| make targets and CI steps | section 13 | verified |

The implementer records each UNVERIFIED answer in the matching `_assumed_shape` fixture name and in `issue-watcher-live-test.md`.

## 16. Follow-up and owner questions

| Id | Item | Trigger |
|---|---|---|
| FU-1 | Live test; replace every `_assumed_shape` fixture; trace Orca's default agent arguments | before any cron entry |
| FU-2 | Cron `"0 */5 * * * *"` (six fields, seconds first) as designed; the entry read on one host on 2026-12-03 is `* * * * *` (five fields, every minute) | after FU-1 and the shadow run |
| FU-3 | Fine-grained token scope: the code reads an optional read-only token for the reads (`docs/designs/issue-watcher-setup.md` section 1.1); it has not been run live | when the owner creates the token |
| FU-4 | Alerting after three bad cycles | built: exit-code sink; transport left to the operator |
| FU-5 | ETag conditional reads | call budget pressure |
| FU-6 | Per-actor permission checks in launched sessions | after #722 gives agents their own login |
| FU-7 | Revisit D1 and D2 (D2 was revised twice: 2026-11-14 claim at its default level, then 2026-11-17 claim-only again, with a coordinator handoff) | spec section 2 conditions |
| FU-8 | Automatic `--retry-launch`: built as W11 (issue 819, T-14 and T-15), behind `launch.AUTO_RETRY_ALLOWED`, which is False; the live test steps U1 to U12 have not been run | C20 argv confirmed in FU-1; the gate opens only by a reviewed commit after the live test |
| FU-9 | The role check is built (issue 753; T14). What is left: confirm that the token of every watcher host can list collaborators (gate U-3 was confirmed once, for one host's `gh` credential, on 2026-12-03; `docs/designs/issue-watcher-setup.md` section 3.6) | before `approver_roles` is set to `"on"` on a host |
| FU-10 | DEFERRED: the seven-day review itself waits for the first live enable (steps U5, U9 and U11 of `issue-watcher-live-test.md` are not run yet). SLO review with the `issue-watch slo` verb (reader built, issue 820). Open owner decisions: who posts the numbers; where the reader lives (the verb is the plan's default, a `status` field is the other option); the first live enable date | after 7 days live |
| FU-11 | Tombstone bound for `entries`: built by issue 821 in two parts. Launch-free `failed` entries are trimmed above 1 MiB (pull request 1611). Finished tombstones and aged claimed entries are compacted into rows in `completed` that are never dropped (T-17). Still unbounded: `launched`, `unknown`, `pending`, `abandoned` with `pending_at`, `failed` in backoff, any claimed entry younger than 10 days or still discovered, and the rows themselves. The owner reviewed the defaults on 2026-12-23: he chose 10 days for a claimed entry (not 30) and kept the record inside `dispatch.json`, the tombstone finished at once and rows that are never dropped | store above 1 MiB |
| FU-12 | Local-filesystem allow-list for `state_dir` | per-host facts gathered |

Owner questions: Q1 accept the S1 reading (section 6.3). Q2 accept the full-argv retry form (C20) in place of FR-015's short form (A, answered by the owner on 2026-12-02). Q3 accept the 3600 s clamp for per-issue rate limits (C22). Q4 accept that the stderr classifier stays UNVERIFIED until FU-1, with unknown stderr mapped to `gh_auth_failed` on shared reads.

## 17. Acceptance criteria

All criteria run under `uv run pytest tests/issue_watch/` with fakes or PATH stubs only.

| AC | Criterion | Ids |
|---|---|---|
| AC-1 | One `once` runs the FR-001 order; `FakeRunner` sees G1 first and no argv after an exit decision | FR-001, FR-002 |
| AC-2 | Discovery argv equals the FR-003 literal; 100 results or a repeated number exits 4 | FR-003, FR-004 |
| AC-3 | Approval table: outsider, bot, unlabel, relabel, incomplete history, edit after approval each skip with their reason | FR-005, FR-006 |
| AC-4 | Project and owner tables: wrong project, a status that is not Research, Spec, Plan, Implement, Debug or Ready, unassigned, other assignee skip | FR-007, FR-008 |
| AC-5 | An own-login marker comment yields `claimed` and no launch | FR-009 |
| AC-6 | `pending` with `launches` 1 is saved before the launcher is called; the re-read failure skips | FR-010, FR-011 |
| AC-7 | Every recorded prompt matches the D3 regex over the hostile corpus; non-int input raises | FR-012, NFR-001 |
| AC-8 | Launch argv equals the 12-element list, or the 14-element list with exactly `--retry-launch <id>` before `--json` when the cycle sends its own id (the id is watcher-made, 13 digits of UTC milliseconds, a dash, 32 hex digits, saved with the `pending` entry before the call and kept when the launch ends `unknown`; source `cli/agent-launch-request.js` lines 52-62 and 79-103; a replay from another caller identity may be admitted as a new session: UNVERIFIED); outcome table maps to `launched`, `failed`, `unknown`, `abandoned` | FR-013, FR-014 |
| AC-9 | While `launch.AUTO_RETRY_ALLOWED` is False the cycle never replays; with it True, an `unknown` entry is replayed at most once (T-14 is saved before the call, T-15 records the result), in the next cycle, never as a fresh launch, and a replay re-reads the issue's edits and comments against the approval before it calls Orca (an edit after the approval closes the allowance unspent, `edited_after_approval` then `retry_not_attempted`; the check runs twice, once at step 4 and again right before the durable save, and a change made after the second read, while the claim runs, is a known limit until a snapshot hand-off exists); `status` lists `retry_state`, `retry_at` and `retry_reason`, and the full retry argv only while the gate is closed and the retry is not closed | FR-015, FR-021 |
| AC-10 | Budget, day cap and `consumed_log` hold through `reset`; acceptance property passes | FR-016, FR-023, FR-024, NFR-009 |
| AC-11 | Second process exits 75; symlinked or foreign lock exits 6 | FR-017 |
| AC-12 | `DISABLED` and `enabled: false` exit 0 before any external call | FR-018, FR-027 |
| AC-13 | Dry-run writes only `dry-run.json` and audit; the real store is byte-identical | FR-019 |
| AC-14 | Every exit writes a schema-valid audit line or the stderr fallback; rotation keeps 4 files | FR-020, NFR-006 |
| AC-15 | Shared-input failures map to exits 2, 3, 5, 6, 7 with the precedence 2, 6, 7, 5, 3, 4 | FR-022, NFR-007 |
| AC-16 | Origin mismatch exits 2; parity table agrees with `origin_repo.py` | FR-025, NFR-003 |
| AC-17 | Each verb's exit codes match section 4; `check-config`, `status` and `slo` write nothing | FR-026, FR-021 |
| AC-18 | Rate limit persists `next_permitted_at`, clamps to 3600 s, and `reset --rate-limit` clears it | FR-028 |
| AC-19 | A sleeping stub ends with `gh_timeout`; no launch starts after 120 s | FR-029, NFR-008 |
| AC-20 | Argv prefix scan: only G1 to G7, `--method GET`, no upstream name | NFR-002, NFR-003 |
| AC-21 | `test_no_shell.py` passes | NFR-004 |
| AC-22 | Crash points C1 to C5 and 50 cycles never exceed one launch per issue | NFR-005, NFR-010, NFR-011 |
| AC-23 | No new dependency; gates in section 13 pass | NFR-012 |
| AC-24 | `slo_numbers` returns the four values on a fixture log | NFR-013 |
| AC-25 | Module-boundary and parity tests pass | NFR-014 |

## 18. Traceability

| Id | Sections |
|---|---|
| FR-001, FR-002 | 6.1, 6.2, 8.1 (G1) |
| FR-003, FR-004 | 8.1 (G2), 8.2 |
| FR-005, FR-006 | 5.2, 8.1 (G3, G5), 9.1 (T2 to T4) |
| FR-007, FR-008 | 8.1 (G6), 3 (C6) |
| FR-009 | 8.1 (G4), 7.4 |
| FR-010, FR-011 | 6.2, 7.4, 7.6, 8.1 (G7) |
| FR-012 | 9.3 |
| FR-013, FR-014 | 8.4, 7.4 |
| FR-015 | 10.2, 3 (C20), 16 |
| FR-016, FR-023 | 6.3, 7.5 |
| FR-017 | 7.6 |
| FR-018, FR-027 | 4.1, 4.2 |
| FR-019 | 7.2 (`dry-run.json`) |
| FR-020 | 10.1 |
| FR-021 | 10.2 |
| FR-022 | 4.3, 8.2 |
| FR-024 | 7.2, 7.5 |
| FR-025 | 3 (C3), 8.4 |
| FR-026 | 4.1 |
| FR-028 | 8.3, 3 (C22) |
| FR-029 | 8.5 |
| NFR-001 | 9.2, 9.3 |
| NFR-002, NFR-003 | 8.1, 9.1 (T5, T9) |
| NFR-004 | 5.4, 9.1 (T6) |
| NFR-005, NFR-010, NFR-011 | 7.3 to 7.6 |
| NFR-006 | 10.1 |
| NFR-007 | 4.3, 8.2 |
| NFR-008 | 8.5 |
| NFR-009 | 6.3, 8.2 |
| NFR-012 | 11, 13 |
| NFR-013 | 10.3 |
| NFR-014 | 5.1 to 5.4 |

## 19. Zero-setup additions (plan `TASK-WF-requirements-20261119-143917-2`)

This section records what the zero-setup work added. The per-status commands, the launch levels and the end Status are decided in `docs/designs/issue-watcher-status-pipelines.md`; the first-time setup of a host is in section 0.1 of `docs/designs/issue-watcher-setup.md` (its section 17 points there).

### 19.1 The `run-all` loop and its caps

`superclaude issue-watch run-all` (module `dispatch.py`) runs one sweep over every Orca repository and starts one `once` child per enabled repository. Caps: the whole sweep stops starting children after about 270 seconds (`LOOP_CAP_S`, read again right before each child starts, so slow setup cannot push a child past it; a child that starts just under the cap still runs up to 255 s, so one sweep can last about 525 s and the locks skip one cron tick), one child is killed after 255 seconds (`CHILD_TIMEOUT_S`, longer than the 240 second cycle deadline), and the sweep stops after the first child that reports `launched:` or `attempted:`, so one sweep starts at most one agent. The start repository rotates between sweeps (file `<state dir>/issue-watch/rotation.json`). A second sweep exits 75 through the lock file `<state dir>/issue-watch/run-all.lock`. When a child ends with the plain reason `rate_limited` the loop writes `<state dir>/issue-watch/account-rate-wait.json` and starts no child until that time; the clamped reason `rate_limit_clamped` writes nothing. `--dry-run` lists each repository and its decision, takes no lock and writes no config, rotation file or label. Exit codes: 0 clean, 1 a child failed, a config was refused or the repository list could not be read, 2 a configuration problem of the loop itself, 75 another sweep holds the lock. The overall line is the first of these that applies: `sweep: error <reason>`; `sweep: unhealthy (a config was refused)` (a config was skipped as `config_invalid` or `config_unreadable`); `sweep: waiting until <time>`; `sweep: unhealthy (a child failed)`; `sweep: clean`. Only repositories of `IronbellyOrg` and `IronbellyGroup` are served: any other owner is `skipped foreign_owner`, printed with its reason text, and a config of an owner this computer leaves out is skipped the same way before any first-run retry.

### 19.2 Configuration folder, defaults file, generator and first run

Each repository has its own file `~/.config/superclaude/issue-watch.d/<name>.json`; it holds no approvers list, and nothing is added to the IronClaude repository for a project (issue 1715). The central defaults file `~/.config/superclaude/issue-watch-defaults.json` (module `defaults.py`; built-in values apply when it is absent) holds the approver logins (still accepted, no longer used by generation), the trigger label, the `Approved` field name and option, the allowed owners and a map of repository to Project id. The allowed owners are `IronbellyOrg` and `IronbellyGroup`; the file may leave one out and naming any other owner is `config_invalid`. The generator (`generate.py`) writes a missing config from two reads (launch account, the one Project; no roster read and no list read), mode 600, with `enabled: false`, `"approver_roles": "on"` and `"approval_launch_account_allowed": true` (the watcher reads the role holders itself in every cycle). A config that exists is never overwritten. The first-run check (`first_run.py`) enables the config only after seven steps pass in order: config, approvers, label, state, dry run, lock test (a second cycle ends 75 while the lock is held) and restart test (the state reloads and `dispatch.json` is unchanged). The `approvers` step fails when nobody can be shown to be able to approve (`approvers_unreadable` when the role list could not be read, else `no_approver_evidence`) and is retried hourly. Its report is `<state dir>/first-run.txt`. The config has a `repo` key (strict `owner/name`); every GitHub read and the coordinator's `stage-status --repo` use it, so a repository other than IronClaude is read as itself.

### 19.3 Writers

Only three modules may write to GitHub: `issue_pipeline/complete.py` (the completion update), `issue_watch/repo_init.py` (creating the trigger label once per repository, from the first run only; the loop itself never creates a label) and `issue_watch/notice.py` (the approval-cancelled notice comment, posted by a step after the cycle; the cycle itself makes no write). `tests/issue_watch/test_security_invariants.py` scans for any other writer.

### 19.4 The `Approved` issue field is the approval (R35)

The approval is the organization issue field `Approved` set to `Yes`, not a label. The watcher reads the issue's field-change events, turns each into a label-style event with the pseudo label `issue-field:Approved`, and runs the existing approval logic on it. Only a person who passes the approver rule of section 4.2 counts: someone on an approvers list (a local file, or the retired file read from the repo with roles off) or, with `approver_roles` `"on"`, someone who holds the maintain or admin role, and never an id in `approval_excluded_ids`. The launch account counts through its role like any role holder, unless the config sets `approval_launch_account_allowed` to false. The event id is the event time in whole epoch seconds, so two approval events on one issue within one second share an id. The old label `issue-watch:approved` is no longer read.

### 19.5 Approval-void rule and the Task 4 observation

Task 5 built a rule (R31) that voided an approval when the Status or the Pipeline value changed after it. Owner decision R36 of 2026-11-20 withdrew it, and the pass of `.dev/releases/backlog/issue-watcher-zero-setup/amendment-r36-withdraw-r31.md` removed it: `value_changed_after`, its two calls, its tests and the value-time reads are gone. An approval still counts after a later Status or Pipeline change. Only the edit rule (`unchanged_since`: body, comment or title edited after the approval) and, if the ship gate is closed again, `level_gated` hold back a Pipeline raised after approval (owner decision R37: no re-approval is required after a Pipeline change). The re-read before the launch still compares the examined Status and Pipeline with the re-read ones (`revalidation_failed`). Task 4's observation of the value times (`t4-updatedat-observation.md` in the plan's artifacts) is kept as history; it decides nothing now.

### 19.6 The `Coordinator` worktree, completion update and ship gate

Each repository has a worktree `/home/coder/workspaces/worktrees/<repo>/Coordinator` on branch `Coordinator`; the sweep checks that it exists, is a git checkout and that `origin` names the repository, and skips the repository with `worktree_invalid`, `worktree_not_git` or `origin_mismatch` otherwise. The coordinator (not the worker, not the watcher) moves the Project Status to `In review` when a run ends `succeeded`, with `issue-pipeline complete` (`complete.py`), compare-and-set from Research, Spec, Plan, Implement or Debug on the configured item (for a Ready claim the coordinator passes `--began-at ready` and it is Ready or In progress instead). It posts one result comment carrying a per-run marker keyed on the approval event id, so a retry never posts twice. Only the allowed Statuses (Research, Spec, Plan, Implement, Debug, Ready) act.

The ship gate is the constant `GOVERNED_LEVELS_ALLOWED` in `launch.py`, one boolean for all levels. It is `True` since the reviewed commit of issues 394 and 441 (2026-11-25), which also un-skipped the launch-level observations OB-H1 items 1 and 5, OB-H2, OB-H3 and OB-CTX in `tests/hooks/test_launch_level_observations.py`; a coupling test enforces the pairing, and the gate also waits for OB-CTX. While it is `False` only Pipeline None launches and any other level ends with the skip reason `level_gated`. No config key or environment variable is the switch. The observations that ran and the ones that did not (OB-H1 items 2, 3, 4, 6, 7, 8 and 9; `/clear`, auto mode, persistent cwd, PID reuse; Task, Workflow, RemoteTrigger and MCP push-class tools; the L2 pre-push hook's own live refusal; a real merge conflict through `/sc:pr-submit`; LIM-1 Monitor, LIM-2 `setsid` and LIM-3 killed supervisor as documented limits) are listed in `docs/designs/sc-issue-launch-level-hook.md` section 19.8, together with the three over-block findings of run FS (SendMessage refused inside `/sc:adversarial`, a quoted `.claude/` in a grep pattern refused as tamper, a piped `git push` refused as a push form).

### 19.7 New reason words and warnings

| Word | Meaning |
|---|---|
| `level_gated` | The issue's Pipeline asks for a level above None while the ship gate is closed (`GOVERNED_LEVELS_ALLOWED` set back to `False`; it is `True` as committed, so this word does not occur now); nothing launched. |
| `blocked` | A skip word. Before a start: the issue has an open blocker (GitHub's "blocked by" link), read from `dependencies/blocked_by` before the launch and again before the claim is saved; nothing is saved and a later cycle checks again. The approval rules are unchanged while an issue waits: a comment by an account other than the watcher's own login, or a title or body edit, still cancels the approval, so the issue must be approved again. After a start: the entry is a started claim that the watcher marked as stopped by a blocker (T-19). Its daily start is given back, it stays skipped after the blocker closes, and it leaves only by `reset` or by a claim marker. |
| `blockers_unreadable` (audit warning) | The blocker list of an issue could not be read in full. Before a start an open blocker seen in it still skips the issue; otherwise the start goes on. On a started entry nothing is marked. One line per issue per cycle. |
| `warning: approver_is_launch_account (static_list)` | The approvers file lists the account the watcher launches with, so that account could approve its own issue; printed by `check-config` and in `first-run.txt`; a warning only. |
| `warning: approver_is_launch_account (static_list_ignored)` | The same, with `approvers_source` (issue 900): the list is shared by every host, so the watcher drops the launch account from it and that account does not approve by the list; printed with the same lines; a warning only. Neither form is printed when the launch account is in `approval_excluded_ids`. |
| `warning: approver_is_launch_account (role)` | A config with no list (issue 1715): the account named by `owner_account_id` can approve through its own role. |
| `launch_account: unknown`, `warning: owner_account_id_unset` | `owner_account_id` is not set, so the check cannot name the launch account (the second line only when `approver_roles` is on). |
| `approver_roles_read: readable (<n> holders)`, `approver_roles_read: token cannot list`, `approver_roles_read: unreadable (<kind>)` | The result of the role read of `check-config --roles` (or of `check-config` with `approver_roles` on). The transition lines `approver_gains_authority` and `approver_loses_authority` follow a readable read, and `transition: incomplete (<kind>)` follows any other. A config with a list also prints `approvers_file_ids_without_role` (a count, or `unknown (<kind>)`) before them; a config with no list never prints that line. |
| `warning: no_approver_evidence`, `warning: approver_roles_on_unreadable` | Under the config's own roles setting none of the listed ids and role holders can be shown to be able to approve; the key is on and the roster was not readable. |
| `approver_roles_unreadable` (audit warning) | One line per cycle when the key is on and the role read failed, with `role_read_kind` and, for a rate limit, `wait_s`. Role-only approvals are refused; with a list the cycle goes on, and a config with no list stops (exit 3, or 5 for a rate limit). `status` shows the latest (`approver_roles_warning`). |
| `status_moved_by_person` | `complete` found the Status already moved by someone else, left it alone and only commented. |
| `refused:bad_outcome`, `bad_issue`, `bad_project_id`, `bad_repo`, `bad_run`, `bad_summary` | `complete` was given an invalid argument and wrote nothing. |
| `refused:project_missing`, `project_ambiguous`, `status_option_missing` | The Project, or its `In review` option, could not be found exactly once; nothing was changed. |
| `failed:*` | A GitHub call of `complete` failed; run it again. |

Notes on `blocked` (issue 999):

- `blocked` here is not the `blocked` handoff outcome of issue 985.
- A claim stopped by a blocker is an exception to gap row 3 of issue 761.
- The seven-day review (issue 820) counts `blocked` apart from `launch_unknown`; a window that spans the merge of this change says so.
- A marked entry writes one `blocked` decision line every time it is examined.

Loop skip reasons (`SKIP_REASONS` in `dispatch.py`) include `foreign_owner`, `config_unreadable`, `config_invalid`, `not_enabled`, `worktree_invalid`, `origin_mismatch`, `label_missing`, `approved_field_missing` and the Project reasons; each repository that is skipped is printed with its word.

### 19.8 Guard refusals and version 2

The launch-level guard (`src/superclaude/hooks/scripts/launch-level-guard.sh`, mirrored in `plugins/superclaude/hooks/scripts/`) now refuses every `gh issue` verb except view, list and status, and every `gh label` and `gh project` write, at every level including Full Submit (`project item-list` and `project field-list` are allowed). `issue-pipeline complete` is coordinator-only. The token `*.config/superclaude*` guards the watcher's own configuration. The guard's version stamp is 2, so each host runs `superclaude install --force` once.

### 19.9 Rollback of each remediation finding

Each line says how to undo it; none is needed unless the finding's change misbehaves.

- Q-1 (writes by Full Submit agents): revert the guard and its mirror to stamp 1; Full Submit agents can then write to issues again.
- Q-2 (ship gate): the constant was flipped to `True` by one reviewed commit (2026-11-25); reverting that commit, or setting `GOVERNED_LEVELS_ALLOWED = False`, closes the gate again (the coupling test then still passes).
- Q-3 (the value-time rule): R36 withdrew it and the code is removed (19.5); nothing to roll back. Owner decision R37 (2026-11-20): no re-approval is required after a Pipeline change, so the level-specific approval label of the proposal is not built.
- Q-4 (reread order): restore the earlier order in `_revalidate`; two reasons may then be reported for one reread.
- Q-5 (Status move on the wrong item): remove the compare-and-set in `complete.py`; the move then trusts the first item.
- Q-6 (per-run marker): revert to the shared marker; a second run's comment would then be suppressed.
- Q-7 (acceptance of the prompt task): move a `tests/issue_watch` file that pins `--pipeline none` back to the later task; that task's acceptance then fails until the file is updated.
- Q-8 (variable types in the GraphQL query): restore the literal repository in the query and the old assertion in `test_security_invariants.py`; the repo parameter then stops working.
- Q-9 (which sessions the guard governs): remove the unbound-session guard test and its wording; the guard itself does not change.
- Q-10 (ordering and dependency edges): wording and plan ordering only; revert the lines.
