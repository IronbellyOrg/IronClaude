# Review panel: caller map and entry points

Checked against `origin/integration` at commit `9487f5482a4a7211bed003f362dd3ba42d351b00` on 2026-12-03 (after pull requests 1064, 1067, 1068, 1070, 1072, 1073 and 1110 landed). Every file and line cited below was reread at this commit, except the `ledger.py` and `ledger_files.py` citations, which were reread for issue 1040 on 2026-12-30. Line numbers drift, so every line range below sits beside a section or symbol name; reread the target when they disagree. The cited files were checked again at the `v6.4.0` tag (re-read on 2026-12-15). Since the previous check (the untagged commit 51f0c9a1) only the `ledger.py` line numbers (cited in the shared-layer table) moved, by 5 lines, because of the new review-cap check in `merge_round`.

This page shows how four callers (spec-panel, reflect, workflow, cli-eval) reach the shared review helpers in `src/superclaude/cli/review/`, under which conditions, and who decides the verdict. It also explains the different meanings of "ledger" in this repository and the retired command surfaces. It documents, and it is checked by one test, `tests/review/test_review_cross_caller.py` (section "Cross-caller test"); it changes no code, skill, prompt, finding model or default engine.

Which models a test or eval may seat twice is set by one rule: [Seating models in tests and evals](review-panel-live7.md#seating-models-in-tests-and-evals). The grader commands are described on the same page, under [Graders](review-panel-live7.md#graders).

## Shared CLI layer (`src/superclaude/cli/review/`)

| File | Role |
|---|---|
| `__init__.py` | Creates the `review` Click group (`review_group`, lines 14-16), then imports each name in the tuple at lines 19-33 and registers its `command` (lines 34-40). Modules are optional: an absent one is skipped. |
| `panel_cmd.py`, `panel.py` | `review panel resolve` and `review panel validate` (`resolve_cmd`, `validate_cmd`), and `review panel grader` and `aggregate` ([Graders](review-panel-live7.md#graders)). `panel.py` loads the panel template and tier file and resolves them into the reviewer list (`resolve`, schema `review-panel-resolution/1`). |
| `merge_cmd.py` | `review merge`: merges the reviewer reports of one round into the ledger and prints verdict, decision and Reviser brief ids as JSON (`command`, calls `merge_round`, then saves the ledger). |
| `ledger_cmd.py`, `ledger.py` | `review ledger revise`, `defer`, `verdict` and `capture` (`ledger_cmd.py`). `ledger.py` owns the typed finding rows and statuses (`STATUSES`) and the loop decision PASS, REVISE or ESCALATE (`_decision`, lines 124-127, `merge_round`, `apply_revision`). Only the review scripts change a finding's status: `review merge` (`merge_round`) creates rows as `open` (line 277; `ledger_files.py`, line 311, for several files), marks a refound resolved row `regressed` (lines 325-327; `ledger_files.py`, line 286) and clears an absent `resolved_check` row to `resolved` (lines 344-345); `review ledger revise` (`apply_revision`) moves applied rows to `resolved_check` (`mark_fixed`, line 429); `review ledger defer` marks a row `deferred` (line 478). A new ledger holds a cap of 4 reviews (3 fix cycles): `new_ledger` (line 64) defaults `cap_reviews` to 4, `review merge --cap` defaults to 4 (`merge_cmd.py`, used when round 1 creates the ledger), and `merge_round` raises `LedgerError` for a round past the cap (lines 171-175). `ledger_files.py` holds what only a review of several files needs (see [Review ledger for several files](#review-ledger-for-several-files)). |
| `telemetry.py` | A separate `review-telemetry/1` record (`SCHEMA_VERSION`, line 18). It is not another name for the finding ledger. |

Other modules in the same package (`cluster_cmd.py`, `verify_cmd.py`, `manifest_cmd.py`, `safety_cmd.py`, `fixcheck_cmd.py`, `telemetry_cmd.py`, `grader_eval_cmd.py`) are registered the same way. Reflect's shadow steps, which its panel steps reuse, call `manifest`, `cluster` and `verify-citations` from this list.

## Review ledger for several files

`review merge --doc FILE` writes a `review-ledger/1` ledger about one document. `review merge --files LIST` writes a `review-ledger/2` ledger about several files. A ledger keeps the kind it was created with. No caller in the table below uses `--files` yet.

`LIST` has one line per file: the repository-relative path, one tab, then the file holding its content (absolute, or relative to the folder of the list). Each row of a `/2` ledger carries `path`, `path2` and `quote`, and each round stores the sha256 of every file. Two findings are compared by file first, then by lines.

In a `/2` round every report needs a valid findings block, every reviewer named by `--resolution` needs a report, and the list names every known file with its newest content (an empty list is accepted only when every reviewed file has been deleted). `review ledger revise --old-files LIST --new-files LIST --fixmap FILE` records a fix: the old list names every known file, the new list names each with its content or `-` for deleted, and may add files. A finding whose file or lines are unknown cannot be cleared by a revision. When only such blocking findings are left to revise, the merged report lists them under "Needs a person" (at the last allowed review it shows the Escalation section instead).

Findings that quote the same text and whose lines are unknown share one row when they name the same file, or when the file is unknown for all of them. Such a row keeps one claim, although the findings in it may describe different defects. `review ledger defer` on it defers all of them, so read each member's finding in its reviewer report first.

## Caller table (panel-resolution routes)

Every row is an instruction that an agent follows, not a Python import: the kernel is reached by an agent running `superclaude review ...` commands.

| Caller | Checked chain | Condition | Who decides the verdict |
|---|---|---|---|
| spec-panel | `src/superclaude/commands/spec-panel.md`, section "Review-loop prompts (hard gate)" (lines 266-268) requires reading `src/superclaude/rules/prompts/document_review_loop_prompts.md`. Its section "Review panel" (line 69, text at line 71) tells the agent to run `superclaude review panel resolve`, `superclaude review merge` and `superclaude review ledger revise`. | Before any re-review and before writing or accepting a review or revise brief. If the `superclaude` command is not installed, one reviewer runs and the loop summary says so (same section). | The merged report and the ledger the scripts keep give the verdict and the Reviser brief ids (prompt, section "Review panel"). |
| reflect (shadow and panel engines) | `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, section 4.3a "T2 engine selection" (line 309). Shadow-mode steps (line 338 onward) run `review panel resolve` with `--template @reflect-pre` (step 1, line 340), `review manifest init` and `advance`, `review cluster` and `review verify-citations` (step 6, line 345). Panel-mode steps (line 351) reuse the shadow steps by number but resolve `@wonsol`, not `@reflect-pre` (step (a), line 362; owner decision d5), the same template spec-panel gets. | UC-1 only, only after the final tier is 2 (line 313). The flag accepts `legacy`, `shadow` and `panel` (line 87). The default engine is `panel` (issue 1007: pull request 1073 added it, pull request 1110 made it the default); `legacy` is the opt-out and, with `--t2-engine legacy`, never calls the panel (line 311). `--t2-engine shadow` runs the panel offline next to the legacy rotation. UC-2 accepts and ignores the flag (line 311). `--depth quick`, `--tier 1`, `--no-escalate` and a T1 run stopped by the rubric never read the flag (rule D1, line 317). | Under `panel` (the default) the panel's reviewers and findings replace the legacy Wave 3 rotation, while calibration, debate, verdict, evidence validator and contract builder stay legacy; contract 1.9.0 is unchanged (line 311, line 351). Under `legacy` and `shadow` the legacy Tier 2 rotation and the Wave 4 debate stay authoritative (line 311, line 338); shadow only adds measurement under `<output>/panel/` and telemetry. |
| workflow | `src/superclaude/skills/sc-workflow-protocol/SKILL.md`, section "Wave 4 — Reflect" (line 87), invocation at line 91: `/sc:reflect --mode pre --spec <pkg>/source.md --tasklist <pkg>/<id>.md` with defaults for every other flag and no `--remediate`. Workflow passes no explicit panel flag (owner answer D2-b); it relies on reflect's default engine. Issue 520 item 4 was recorded as not covered until reflect's default changed; the default is now `panel` (pull request 1110), so the call reaches the panel through reflect's defaults. | Workflow has no direct arrow to the kernel. The call reaches reflect's default engine, which is `panel`, so when the final tier is 2 the panel runs. When the workflow depth is `quick` the call adds `--depth quick`, so the review stays in Tier 1 and never reaches the panel (line 91; rule D1, reflect line 317). The call is advisory (line 95). | Reflect's panel engine for reviewers and findings, with its legacy debate and stable contract. Workflow's own `status` is never changed by findings (line 95). |
| cli-eval | `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md`, section "W2 — Critique with the multi-expert panel (REUSE)" (line 81). The call is at lines 83-84: the `/sc:spec-panel` command with `@<stem>-spec.md --mode critique --focus requirements,architecture`. Line 85 only tells the agent to fold findings back, and line 86 adds the `--unattended` flags. | CREATE path only. spec-panel is command-only: there is no `sc:spec-panel` skill (lines 83-84), and under `--unattended` it runs as a command, never through the `Skill` tool (line 86). The route reaches the kernel indirectly, through the spec-panel row above. | Whatever the spec-panel route decides; cli-eval only folds the findings back into the design spec (line 85). |

## Which environment a caller gets

The default environment is `gateway`; Claude only is an explicit choice (`--env anthropic-only` or `SUPERCLAUDE_REVIEW_ENV=anthropic-only`). The default reaches reflect's pre-work check and the document review loop, not reflect's post-work check or `superclaude reflect run`. A caller's command names no environment, so `SUPERCLAUDE_REVIEW_ENV` in its shell is the only thing that changes it.

## After updating to the gateway default (issue 1086)

Installed copies do not change by themselves. On each machine:

1. Run `superclaude update`.
2. Stop the running proxy with `pkill -f local-gateway-alias-proxy.py`. This affects every session using it.
3. Start a new session, so the new proxy and the new agent files are loaded.

Then check the install:

- the installed reflect skill (`~/.claude/skills/sc-reflect-protocol/SKILL.md`) has no `--env anthropic-only`;
- the four `reflect-reviewer-*` files exist in `~/.claude/agents/`;
- `superclaude review panel resolve --help` lists `--launch-role`.

What to expect:

- Without the new proxy every served model reads `unknown`.
- More runs now end `partial`, so a tool that expects `success` must allow it.
- An older usage-log loader skips the new rows.
- A new skill with an old command, or with the agent files missing, runs the older reviewer list and opens its report with a banner.
- Rolling back is a revert of the one pull request.

Open limit: an old installed skill with a new command looks like an explicit Claude-only choice, and no code can tell the two apart.

## Cross-caller test

`tests/review/test_review_cross_caller.py` checks that the spec-panel and reflect routes reach the same shared review code. Run it with `uv run pytest tests/review/test_review_cross_caller.py -q -rs`. At the `v6.4.0` tag it gives 13 passed and none skipped (run on 2026-12-15).

| Leg | What it checks | State |
|---|---|---|
| A | spec-panel resolves the `wonsol` panel template (owner decision d5) | executable |
| B | reflect's `panel` engine resolves the same template (`wonsol`), with the same template and tier file hashes as spec-panel | executable: the test reads the resolve command out of the `**Panel-mode steps` block of reflect's skill (line 351) |
| C, spec-panel half | a findings-v1 report goes through `review merge` into a ledger | executable |
| C, reflect half | a findings-v2 report goes through `findings_v2.parse_block` and `review cluster` | executable |
| C-joint | both callers in one `review merge` round: the findings-v1 report becomes a ledger row and the findings-v2 report is refused, as the grading statement's split says (findings-v1 and the ledger are the core, findings-v2 is reflect's extension) | executable |
| D | four grading rules, each checked against `findings.GRADING_STATEMENT` (issue 1002): optional anchor when citations exist, prior lines refused inside findings-v2, empty findings-v2 block needs assigned and observed coverage rows, `reflect_category` makes MAJOR blocking | executable: each case first requires the statement's own sentences for its rule, then runs the parser the statement names |
| E | workflow calls reflect with defaults and no engine flag; reflect's default engine is `panel` | STATIC instruction-text check: it proves what the text says, not what an agent does |

## Rollback

To undo this issue's change, revert the edit to `docs/reference/review-panel-callers.md` and delete `tests/review/test_review_cross_caller.py`. Reverting this issue does not revert RP-5, RP-6 or RP-10 production behavior. Per route, the controls that exist in source:

| Route | Control the source offers |
|---|---|
| spec-panel | When the `superclaude` command is not installed, one reviewer runs and the loop summary says so (fallback described in the caller table, not a switch). |
| reflect | The default engine is `panel`. Pass `--t2-engine legacy` to opt out: the panel code is never called and the Wave 3 rotation runs as before (SKILL.md line 87 and section 4.3a, line 311). `--t2-engine shadow` keeps the legacy rotation authoritative and runs the panel offline. |
| workflow | No control of its own: it passes only defaults to reflect, so it follows reflect's default engine (`panel`) and has no opt-out flag; this page does not change that. |
| cli-eval | No control of its own: it reaches the kernel only through the spec-panel route. |

## Other helper routes (not panel-resolution routes)

The four-row table covers the panel-resolution routes only. Four more files call other review helpers, and none of them resolves a panel (a search of `src/superclaude/**/*.md` for `superclaude review ` finds only these four, the prompt file and the reflect skill above):

| File | Helper it calls | Where |
|---|---|---|
| `src/superclaude/skills/sc-implement-protocol/SKILL.md` | `superclaude review safety-scan <notes file>` | Section "Done", paragraph "Follow-up print (record and print only)", command at line 204. |
| `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md` | `superclaude review safety-scan <notes file>` | Section "Completion: fresh FINAL, then archive", paragraph "Follow-up print (record and print only)", command at line 65. |
| `src/superclaude/agents/rf-qa.md` | `superclaude review fixcheck --file <edited file> ...` | Paragraph "Pre-handback step for the fix agent (L2)", line 400. |
| `src/superclaude/agents/rf-qa-qualitative.md` | `superclaude review fixcheck --file <edited file> ...` | Same paragraph, line 807. |

The execution ledger `progress.md` that `/sc:implement` keeps is a different thing from the review ledger `review-ledger/1`.

## Sibling route: spec-panel-stoprule

`src/superclaude/commands/spec-panel-stoprule.md` and `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md` are tracked in the repository (committed by issue 1035). They keep their own sealed claim ledger, a fenced `stoprule-ledger` block of JSON lines in the report (skill section "The ledger", line 36), and a verdict that `scripts/stoprule.py` computes from it (skill description, line 3). This route is not an adapter to the shared `review-ledger/1` format and does not call `review merge` or `review ledger`.

The review-loop wording of `spec-panel.md` changed in issue 1048 (merged as `f0dc30801`), so read the integration copy, not an older checkout.

## Glossary: what "ledger" means here

Four concrete formats, each checked in its own source. They are not interchangeable, and this page asserts no mapping or migration between them.

| Format | Source | What it holds | Not interchangeable with |
|---|---|---|---|
| Runtime finding ledger, schema `review-ledger/1` | `src/superclaude/cli/review/ledger.py` (`SCHEMA`, line 23; `SCHEMA_FILES`, line 24; `STATUSES`, line 26), `ledger_cmd.py`, `merge_cmd.py` | Review rounds and one row per finding. Row states: `open`, `resolved_check`, `resolved`, `regressed`, `deferred`. Reviser state and the loop decision PASS, REVISE or ESCALATE (`_decision`, lines 124-127). | The experiment answer key below: it holds findings reviewers emitted, not known defects. |
| Experiment ground-truth defect catalogue | `346Claude-ab-experiment-artifacts:.dev/research/346-review-loop-experiments/p17/ledger.json` | A `defects` list of known defects, each with `title`, `severity`, `spec_lines`, `quote`, `what_goes_wrong` and `is_fixed_when` (first entry, lines 4-18). It scores whether final specs fix known defects. | A reviewer's findings or any progress record. |
| Recipe Ledger evidence format, `ledger-v1` (experimental code) | `.dev/eval-workspaces/tasklist-review-panel/20261114-recipe-ledger/scaffold/ledgerv1.py` (module docstring, lines 1-59) | One row per assigned item with a verdict OK, PROBLEM or UNSURE. `read` parses the ledger, `check` checks the quotes, `link_demote` links rows to findings. | The typed status store of `review-ledger/1`; it is experiment scaffolding. |
| Stoprule sealed claim ledger | `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md`, section "The ledger" (lines 36-46) | A fenced `stoprule-ledger` block in the report, one JSON object per line: reviewer `claim`, `prior` and `checked` records, plus script records and seals. `scripts/stoprule.py` computes the verdict from it. | `review-ledger/1`, and any hand-written verdict line. |

Scope of this glossary. These are four verified examples, not the four meanings that the historical issue 487 cross-compare used. That cross-compare is not in the repository, so its exact set is Not known yet. Other ledgers exist, so "four meanings" is not a repository-wide count:

- the managed execution ledger `progress.md` of `/sc:implement` (`src/superclaude/skills/sc-implement-protocol/refs/ledger.md`);
- the reflect reachability ledger (`src/superclaude/skills/sc-reflect-protocol/SKILL.md`, step 5.6 at line 558, contract field `reachability_ledger_path` at line 795);
- the runtime-surface edge ledger rows described in `src/superclaude/skills/sc-reflect-protocol/refs/runtime-surface.md`, lines 106-108, which also names reflect's deviation ledger.

## Retired command surfaces

These command and skill surfaces no longer ship, so do not look for them as review callers:

- cli-portify: the `cli_portify` package, its command, skill and registration were removed by PR 629 (commit `956f49642`).
- The roadmap, tasklist and sprint family was removed by PR 632 (commit `af5fb69eb`).
- PR 633 (commit `ccd724c6b`) added retirement of the installed copies of such files.

The on-disk evidence is `src/superclaude/cli/install_retired_data.py` (generated; its `SOURCE_TAGS` are v5.0.0, v6.0.0 and v6.1.0, and it is regenerated at each release, so its line numbers move). It lists, among others:

- commands: `cli-portify`, `roadmap`, `tasklist` and `validate-roadmap` in `RETIRED_COMMANDS`;
- skills: `sc-cli-portify-protocol`, `sc-roadmap-protocol`, `sc-tasklist-protocol` and `roadmap` in `RETIRED_SKILLS`.

Ordinary tasklist documents that `/sc:workflow` produces are not retired and stay valid; only the old command and skill surfaces are.

## How review commands are loaded

`src/superclaude/cli/review/__init__.py` imports each subcommand module in its module tuple. The loader skips a module that is absent (`ModuleNotFoundError` for that exact module name) and re-raises a missing dependency inside a module that does exist.
