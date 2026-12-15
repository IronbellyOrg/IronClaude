# Skill comparison: sc-post-release-protocol against eight top skills (issue 1386)

Status: complete (11 parts, checklist, gaps found, what I did not check). GAP verdicts: 6 (G1 to G6).

Subject: `src/superclaude/skills/sc-post-release-protocol/` (SKILL.md, refs/, templates/, scripts/resolve.py) and `src/superclaude/commands/post-release.md`.

Compared against: sc-issue-protocol, sc-brainstorm-protocol, sc-workflow-protocol, sc-implement-protocol, sc-pr-submit-protocol, sc-troubleshoot-protocol, sc-reflect-protocol (and itself), plus checklist section 5.10 of `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`.

Line numbers of the subject skill (`src/superclaude/skills/sc-post-release-protocol/SKILL.md`) are as of the moment the comparison was made, before the six gap fixes listed in "Gap status" at the end. Those fixes added three error-table rows, so subject-skill lines after the error table sit three lines lower now; the words cited still find the line. Line numbers of the other skills did not change.

Citation rule: every `path:line` was read in this session. Paths are repo-relative. The subject skill is called "post-release" below; "PR" means pull request only.

Verdict words: MATCHES, DIFFERS ON PURPOSE, DOES NOT APPLY, GAP.

Short names used for the files: "post-release SKILL.md" is `src/superclaude/skills/sc-post-release-protocol/SKILL.md`; "command" is `src/superclaude/commands/post-release.md`; "guide" is `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`. A peer's `SKILL.md:N` always means that peer's own `src/superclaude/skills/sc-<name>-protocol/SKILL.md`, written in full the first time.

## Part 1: Frontmatter

Other skills (frontmatter of the skill, then of the command):

- issue: `src/superclaude/skills/sc-issue-protocol/SKILL.md:2-4` has `name`, `description` and `allowed-tools` only; no `argument-hint` (the flags live in the command).
- brainstorm: `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:2-5` has the same three keys plus an `argument-hint`.
- workflow: `src/superclaude/skills/sc-workflow-protocol/SKILL.md:2-5` has the same shape as brainstorm, with an `argument-hint` at line 5.
- implement: `src/superclaude/skills/sc-implement-protocol/SKILL.md:2-4` has the three keys; `allowed-tools` names each codegraph tool exactly.
- pr-submit: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:4` scopes Bash to named programs (`Bash(gh *)`, `Bash(git *)`, `Bash(uv *)`, `Bash(make *)`, `Bash(jq *)`).
- troubleshoot: `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:2-4` has the three keys.
- reflect: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:2-5` has the three keys and adds `version: 1.0.0` at line 4.
- Command side: none of the seven command files set `allowed-tools` (`src/superclaude/commands/issue.md:2-9`, `brainstorm.md:2-9`, `workflow.md:2-7`, `implement.md:2-7`, `pr-submit.md:2-9`, `troubleshoot.md:2-8`, `reflect.md:2-10`; a grep of `^allowed-tools:` over `src/superclaude/commands` lists only adversarial, cleanup-audit, graph, help, init-lite, post-release, release-split, sweep, task, validate-tests and worktrees).

Post-release now:

- Skill: `src/superclaude/skills/sc-post-release-protocol/SKILL.md:2-5` has `name`, `description`, `allowed-tools` and `argument-hint`. Bash is not scoped, and `SKILL.md:15-24` is a comment that says why (Workstream C must run whatever install path the repo really has).
- `SKILL.md:4` lists `TodoWrite`; no step in the skill or its refs uses it (a grep of `TodoWrite` over the skill folder finds only line 4).
- Command: `src/superclaude/commands/post-release.md:2-8` has `name`, `description`, `category`, `complexity: high` (a value the guide lists, `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:278-279`), `allowed-tools: Read, Glob, Grep, Skill` at line 6, `mcp-servers`, `personas`. The test `tests/commands/test_post_release_command.py:51-54` pins that `allowed-tools` value.

Verdict:

- Required keys and shape: MATCHES (same shape as brainstorm, workflow and reflect).
- Unscoped Bash: DIFFERS ON PURPOSE, because the install path to prove cannot be listed ahead of time (`SKILL.md:15-24`); pr-submit can scope Bash because its commands are fixed.
- Narrow `allowed-tools` on the command: DIFFERS from the seven peers, which set none; it is narrower than the skill and harmless, so no change is asked for.
- `TodoWrite`: GAP (G1). The guide wants `allowed-tools` at the minimum needed (guide line 788). Smallest fix: delete `TodoWrite, ` from line 4 of post-release SKILL.md. Brainstorm lists `TodoWrite` unused too (`src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:4`), so this is a checklist gap, not a deviation from the peers; severity low.

## Part 2: File table (every file of the skill and when it loads)

Other skills:

- issue: `src/superclaude/skills/sc-issue-protocol/SKILL.md:24-63` is a two-column table (`Path (skill-relative)`, `Loaded or used`) with a row for each ref, script and template. It has no row for `data/estimate-table.json`, which is named only in `src/superclaude/skills/sc-issue-protocol/refs/estimate.md:81`.
- brainstorm: none. Looked at all headings of `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md` (lines 21-440) and at the `Refs Loaded` line of each wave (`:119`, `:176`, `:211`, `:265`, `:323`); the refs are named per wave, never in one table.
- workflow: none for the skill. Each wave carries a `**Ref:**` line (`src/superclaude/skills/sc-workflow-protocol/SKILL.md:45`, `:61`, `:83`, `:99`, `:107`). `src/superclaude/skills/sc-workflow-protocol/refs/input-parse.md:41-46` has a table, but it lists the files a run writes, not the files of the skill.
- implement: none. `src/superclaude/skills/sc-implement-protocol/SKILL.md:17-22` names the refs in prose, each with its load condition.
- pr-submit: none as a table. `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:301-320` is a wave map that names the ref each wave loads.
- troubleshoot: `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:688-711` is a `## Refs` table (`File`, `When loaded`) with 18 rows (lines 692-709); it ends with the sentence that each ref loads only in the wave that needs it.
- reflect: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:1823-1839` is a `## 16. Refs` table (`File`, `Wave`, `Purpose`); two rows are marked build-time and eval-time.

Post-release now: `src/superclaude/skills/sc-post-release-protocol/SKILL.md:63-75` has a three-column table (`File`, `What it is`, `Loaded or used when`) with one row for each of the seven non-SKILL files (the script, two templates, four refs). The test `tests/skills/test_post_release_contract.py:260-272` fails when a shipped file has no row. The command has no such table, which is right for a thin command (`src/superclaude/commands/post-release.md:81`).

Verdict: MATCHES. It is the same idea as issue's table and stricter than issue's, because a test keeps the table complete. The two cells that name the wrong waves are counted under Part 5 (G3).

## Part 3: Wave exit criteria (entry and exit per wave)

Other skills:

- issue: none. Looked at the claim steps in `src/superclaude/skills/sc-issue-protocol/SKILL.md:98-111` and the wave headings in `src/superclaude/skills/sc-issue-protocol/refs/claim.md:13-196`; waves say who runs them (orchestrator or worker) but have no entry or exit lines (a grep for `Entry` and `Exit` finds only helper exit codes).
- brainstorm: `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:113` (also `:170`, `:205`, `:259`, `:317`, `:333`) gives an `Exit Criteria` line per wave that ends with the exact chat line to emit; no entry lines (it has a `Purpose` line instead).
- workflow: `src/superclaude/skills/sc-workflow-protocol/SKILL.md:47` and `:63` give a one-line `Entry:` and `Exit:` for Waves 0 and 1; later waves state only what they do.
- implement: none per wave. The only end condition is for the whole run, `src/superclaude/skills/sc-implement-protocol/SKILL.md:200-202` (every task has a `complete` ledger line).
- pr-submit: none in `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:301-343`; the exits are state-machine edges in `refs/state-machine.md`, which I only grepped (it names an entry guard at `:87`), not read in full.
- troubleshoot: `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:147` and `:181` (Wave 0 `Preconditions` and `Exit criteria`), `:191` and `:222`, `:335` and `:346`, `:582` and `:597`; `:141` states that every wave has them. This is the strongest peer.
- reflect: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:183` says each wave has explicit entry and exit, but I found no headed entry or exit lines in the file (the only hit for `Exit` is an unrelated exit-code rule at `:1103`). The claim is not backed by text.

Post-release now: every wave from 0 to 5 has `Entry criteria`, an `Output` line and `Exit criteria` in `src/superclaude/skills/sc-post-release-protocol/SKILL.md`: `:81`, `:109-111`; `:117`, `:138-140`; `:146`, `:175-177`; `:183`, `:208-210`; `:216`, `:232-234`; `:240`, `:254-256`. Each exit names things a reader can check (a stub pair on disk, a coverage matrix, a RESULT header).

Verdict: MATCHES troubleshoot's practice and is more uniform than the other six. One GAP (G2): the Wave 5 exit list (`SKILL.md:256`) never says that `finish` succeeded, although `SKILL.md:252` says `finish` is the last write and the run is `failed` until it succeeds. Smallest fix: add "`finish` printed `DONE`" to the exit list at line 256 (`resolve.py:559` prints that word; `SKILL.md` names only the `REFUSED` words of `finish`).

## Part 4: Helper scripts and the helper rule

Other skills:

- issue: `src/superclaude/skills/sc-issue-protocol/SKILL.md:24-46` lists twelve scripts with the wave that calls each; the run acts on a script's result, for example `ok: false` from the Orca check is a STOP (`:102`) and a judge reply is checked by `validate_related_issues.py` with a second failure a STOP (`:119`). No sentence states the rule in general.
- brainstorm: none. The skill folder has no `scripts/` directory.
- workflow: `src/superclaude/skills/sc-workflow-protocol/SKILL.md:101` has the run read `remediate.py route` and follow the route it prints, and `:103` sends every copy and move through `remediate.py` ("no `mv`, `cp` or `rm` by hand").
- implement: `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:80-82` is a named rule, "Helper, sole movement path": the helper is the only way a package moves. Also `src/superclaude/skills/sc-implement-protocol/SKILL.md:214` (done means the helper reported `archived`) and `src/superclaude/skills/sc-implement-protocol/refs/unattended.md:11` (read the one JSON object the helper prints; exit 2 is a refusal).
- pr-submit: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:36-41` gives the deterministic decisions to the Python core and the `gh` and `git` calls to scripts, `:56-58` says a non-zero poll-script exit is reported and never retried as polling, and `:323` says openly that a prose step is "a convergence point, not a deterministic layer".
- troubleshoot: none. No `scripts/` directory.
- reflect: none. No `scripts/` directory (the folder has refs and an `__init__.py`).

Post-release now: `src/superclaude/skills/sc-post-release-protocol/SKILL.md:85` states the rule outright: every call prints one `RESOLVE <subcommand> <WORD>` line, the word "is authoritative", and the run "never re-derives by hand" what the script decided (no second `git` lookup, no overriding the word). `:100` stops the run when the helper cannot run instead of deciding by hand. `:86-97` is a table of what each tag word causes, `:104` and `:122-125` do the same for the baseline and lineage words, and `:119` says the helper rule is the one in Wave 0. The script's own header says the same (`src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:4-6`). A test pins the sentences (`tests/skills/test_post_release_contract.py:135-139`).

Verdict: MATCHES, and it is the clearest statement of the rule among the eight; the nearest peer text is implement's `refs/managed-workspace.md:80-82`. The only loose end is that the success words `CREATED` (`resolve.py:512`) and `DONE` (`resolve.py:559`) are not named in the skill; that is folded into G2.

## Part 5: Refs loaded per wave (lazy loading)

Other skills:

- issue: `src/superclaude/skills/sc-issue-protocol/SKILL.md:26-34` ties each ref to the wave that loads it (`refs/claim.md` at the start of claim mode, `refs/chains.md` in claim Wave 5, `refs/labels.md` in create Wave 5, `refs/prepare.md` only with `--prepare`).
- brainstorm: `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:176` loads only the enrichment part of `refs/handoff-routing.md` in Wave 2A and says "do NOT load full handoff routing yet"; the full part loads at `:265` and `:323`.
- workflow: `src/superclaude/skills/sc-workflow-protocol/SKILL.md:45`, `:61`, `:83`, `:99`, `:107` give one `**Ref:**` per wave.
- implement: `src/superclaude/skills/sc-implement-protocol/SKILL.md:18` loads `refs/commit-step.md` only when a flag or a `commits.md` is present, "otherwise never", and `:20` says every other run never loads `refs/unattended.md`.
- pr-submit: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:301` says refs are lazy-loaded per wave, never pre-loaded, and `:305-306` loads a ref "ONLY when the probe runs".
- troubleshoot: `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:141` and `:511` ("not before now") plus the table at `:688-711`.
- reflect: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:183` and `:1839` (loaded by the wave that needs it, never pre-loaded).

Post-release now: `src/superclaude/skills/sc-post-release-protocol/SKILL.md:65` says to load a ref only when its row says so and to keep only the ref for the current phase in context. The rows are at `:72-75`: golden-rule in "Wave 0, once, up front"; fan-out "before the first scan" (Wave 3); playbook in "Waves 3 and 4, for each workstream you run"; additive-diff in additive mode only. `:107` (Wave 0) and `:75` agree with the table for the first and last rows.

Where the text and the table disagree (read both):

- Playbook: Wave 2 (`SKILL.md:148`) says "the concrete glob sets and classification rules live in `refs/workstream-playbook.md`", and Wave 2 does the discovery and the install-surface classification (`:160-169`). The playbook has both parts (`refs/workstream-playbook.md:29` "Discovery glob sets", `:76` "Classify the install surface"). The table (`SKILL.md:74`) says Waves 3 and 4, and even points at `#workstream-c` for install classification, which is a Wave 2 job.
- Golden rule: the table (`SKILL.md:72`) says Wave 0 only, but Wave 5 (`SKILL.md:244`) tells the run to do the honesty check "(`refs/golden-rule-evidence.md`)" after `SKILL.md:65` told it to keep only the current phase's ref in context. The ref has a self-check section for that moment (`refs/golden-rule-evidence.md:27`).

Verdict: MATCHES in method, GAP (G3) in two cells. Smallest fix, both edits in the last column of `SKILL.md`: playbook row to "Waves 2, 3 and 4, for each workstream you run"; golden-rule row to "Wave 0, once, up front; read again in Wave 5 for the self-check". The test `tests/skills/test_post_release_contract.py:274-276` only looks for `Wave 0` and `each workstream` in those rows, so it still passes.

## Part 6: Stub files (output file created first, filled in place, marked complete last)

Other skills:

- issue: `src/superclaude/skills/sc-issue-protocol/SKILL.md:65` says every output file "starts as a copy of its template (stub first) and is filled in place".
- brainstorm: none. A partial seed brief is saved only when the person interrupts (`src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:409`, `seed-brief-partial.md`); no output file is created before the work.
- workflow: none for a stub. `src/superclaude/skills/sc-workflow-protocol/SKILL.md:79` requires `source.md` to exist before `<id>.md` is written, which is an ordering rule, not a stub.
- implement: `src/superclaude/skills/sc-implement-protocol/SKILL.md:79` opens the ledger with its header "before any product edit"; the ledger is then appended line by line. No complete mark; completion is a `complete` line per task (`:200-202`).
- pr-submit: none. Durability comes from a write-ahead run log (`src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:44`), which is a log, not a stub.
- troubleshoot: none. `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:181` opens the audit log in Wave 0, but `REPORT.md` is written in Wave 5 (`:511`).
- reflect: none. `src/superclaude/skills/sc-reflect-protocol/SKILL.md:148` opens the audit log and header in Wave 0 (step 0.8); the report comes in Wave 5.

Post-release now: after Wave 2 the `stub` call creates the report and the manifest from the templates with status `incomplete` (`src/superclaude/skills/sc-post-release-protocol/SKILL.md:171-177`; script `scripts/resolve.py:480-518`). The report's first line is `Status: incomplete` (`templates/post-release-report.md:1`) and the manifest says `"status": "incomplete"` (`templates/post-release-manifest.json:3`). Wave 5 fills both in place, then `finish` is "the last write of the run" and flips both to `complete` (`SKILL.md:252`; the report first and the manifest last, `scripts/resolve.py:547-556`). A rerun of a finished version writes a `.new` pair so the finished pair is untouched until `finish` (`SKILL.md:173`). An interrupted run leaves a stub that is never a baseline (`SKILL.md:356`; test `tests/skills/test_post_release_manifest.py:340`). The one write before the consolidated plan is named as an exception in the skill (`SKILL.md:22`, `:173`, `:388`) and in the command (`src/superclaude/commands/post-release.md:83`).

Verdict: MATCHES issue's stub-first rule and goes beyond every peer by adding the `incomplete` to `complete` mark that decides whether a run can be a baseline. The other six having none is not a gap for post-release.

## Part 7: Error table (a row for each failure path, with behavior and fallback)

Other skills:

- issue: `src/superclaude/skills/sc-issue-protocol/SKILL.md:186-220` is a two-column table (`Scenario`, `Behavior`) with named stop codes such as `E-NO-ORIGIN` and `E-WORKER-NO-OUTPUT`; no fallback column.
- brainstorm: `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:396-416` is a three-column table (`Scenario`, `Behavior`, `Fallback`).
- workflow: no table in the skill (`src/superclaude/skills/sc-workflow-protocol/SKILL.md:49` sends the reader to the ref); the stop table is `src/superclaude/skills/sc-workflow-protocol/refs/input-parse.md:48-58` (`Code`, `When`, `Package?`).
- implement: `src/superclaude/skills/sc-implement-protocol/SKILL.md:33-55` is a stop table (`Code`, `Trigger`, `Product writes?`, `Ledger?`), and `:57` says no other `E-*` code exists.
- pr-submit: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:382-404` is a two-column table (`Scenario`, `Behavior`) with the halt reasons.
- troubleshoot: `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:651-674` is a three-column table (`Scenario`, `Behavior`, `Fallback`).
- reflect: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:1451-1475` (the section continues past the lines I read) is a three-column table (`Scenario`, `Behavior`, `Fallback`).

Post-release now: `src/superclaude/skills/sc-post-release-protocol/SKILL.md:340-362` is a three-column table (`Scenario`, `Behavior`, `Fallback`) with 19 rows (`:344-362`); the tag words, the missing helper, the unwritable audit log, an interrupted run, a refused `finish`, a red Workstream C and a leaked secret each have a row. A test checks 13 of the scenarios, that each has a behavior and a fallback, and that every row has three columns (`tests/skills/test_post_release_contract.py:318-346`).

Rows I looked for and did not find, although the skill text names the path:

- `TAG_BAD_NAME`: Wave 0 says STOP (`SKILL.md:98`); no row.
- A `REFUSED` word from `stub` (`template-missing`, `template-invalid`, `existing-manifest-not-replaceable`): Wave 2 says the run stops with its `reason` (`SKILL.md:173`); only the `finish` refusal has a row (`:357`).
- `TAG_LOCAL_UNVERIFIED`: Wave 0 says continue and record the lineage as unverified (`SKILL.md:92`); the nearest row (`:352`) is about a failed fetch, not about this tag word.

Verdict: MATCHES in shape (it has the fallback column that issue, pr-submit and implement lack), and GAP (G4) for the three missing rows. Smallest text, three rows in the same three columns after line 351:

- `| The tag name is not valid (`TAG_BAD_NAME`) | STOP: `<version>` is not a valid tag name | run again with the exact tag |`
- `| `stub` is refused (`template-missing`, `template-invalid` or `existing-manifest-not-replaceable`) | STOP with its `reason`; nothing else is written | reinstall the skill, or move the existing manifest aside, then run again |`
- `| Origin could not be reached but the tag is local (`TAG_LOCAL_UNVERIFIED`) | continue; record the lineage as `unverified` | run again when origin answers |`

(Each new row needs a first-column phrase no other row uses, because the test finds a row by one phrase; add the three phrases to the list at `tests/skills/test_post_release_contract.py:320-333`.)

## Part 8: Result contract (return contract fields or a result ref)

Other skills:

- issue: `src/superclaude/skills/sc-issue-protocol/SKILL.md:126-182` prints a YAML return contract last, also after a stop; fields that do not apply are `null` (`:128`). It prints it in chat and writes no `return-contract.yaml`.
- brainstorm: `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:335-371` writes `<output>/return-contract.yaml` and returns it inline; it is versioned (`contract_version: "1.0"` at `:342`) and worker fields are added only under `--unattended` (`:358`).
- workflow: `src/superclaude/skills/sc-workflow-protocol/SKILL.md:105-109` writes `return-contract.yaml` (contract 1.1) into the final package before any handoff; the fields are in `refs/return-contract.md`, named at `:107`.
- implement: `src/superclaude/skills/sc-implement-protocol/SKILL.md:200-202` ends by printing the ledger path; a `return-contract.yaml` exists only under `--unattended` (`src/superclaude/skills/sc-implement-protocol/refs/unattended.md:5`, written by exactly one `write` call, once and last).
- pr-submit: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:272-299` is an `Output Contract` table of 20 fields with the log path `run_log_path` as the durable result.
- troubleshoot: `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:63-108` is a table with `contract_version` at `:90`; `return-contract.yaml` is written only when the caller is `task-unified` (`:108`).
- reflect: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:719-737` has a stable and a telemetry block written to `return-contract.yaml` and returned inline (`:723`), `contract_version: "1.9.0"` at `:728`.

Post-release now: `src/superclaude/skills/sc-post-release-protocol/SKILL.md:325-338` is a table of 8 fields (`status`, `run_mode`, `install_surface_class`, `report_path`, `manifest_path`, `workstream_results`, `c_e2e_result`, `gap_list`). The RESULT header (`:306-319`) carries the same 8 plus the convention-only `duration_sec`, is the last chat message, the last `audit.log` line and the first block of the report (`:305`). The 8 names in the table equal the 8 in the header (I compared them line by line). No `return-contract.yaml` is written and the contract has no version field; the machine-read record for the next run is the manifest, whose schema is versioned (`templates/post-release-manifest.json:2`, `schema_version: 2`), and the durable log is `audit.log` (`SKILL.md:271`).

Verdict: MATCHES issue, pr-submit and troubleshoot (a field table that is printed, plus a durable file). DIFFERS ON PURPOSE from brainstorm, workflow and reflect (no `return-contract.yaml`, no `contract_version`), because those feed other skills and a coordinator while post-release is a person-run command on the never-as-worker list whose only machine reader is its own next run, through the manifest. Nothing in the text pins that the table and the header carry the same names; see G6.

## Part 9: Worker stance (never-as-worker list, no `--unattended`, or an unattended section)

Other skills:

- issue: none in the skill or the command. Looked at the Will and Will Not lists (`src/superclaude/skills/sc-issue-protocol/SKILL.md:222-242`) and the command's boundaries (`src/superclaude/commands/issue.md:102-120`). The only statement is the shared list, which names `/sc:issue`: `src/superclaude/core/WORKER-CONTRACT.md:24`.
- brainstorm: has an unattended section. `src/superclaude/commands/brainstorm.md:148-160` (`## Unattended mode`, starts by pointing at the worker contract), `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:93` (apply it; refuse `--interactive`) and `:358` (worker fields in the contract).
- workflow: has one. `src/superclaude/commands/workflow.md:85-96`, and `src/superclaude/skills/sc-workflow-protocol/SKILL.md:55` (staging of `.dev/tasks` is deferred to the coordinator) and `:93` (the nested reflect call gets `--unattended`).
- implement: has one. `src/superclaude/skills/sc-implement-protocol/SKILL.md:20` (load `refs/unattended.md` only when `--unattended` is present) and `src/superclaude/commands/implement.md:99-111`.
- pr-submit: no worker or unattended text; the list in `src/superclaude/core/WORKER-CONTRACT.md:24` keeps it off workers except one governed route. Its nearest stance is `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:47-49`: it must run in the main session, never inside an agent subagent.
- troubleshoot: has one. `src/superclaude/commands/troubleshoot.md:168-178`, and `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:61` and `:588` (a question that would wait for a person becomes a `blocked` result with the question as data).
- reflect: has one. `src/superclaude/commands/reflect.md:255-266`, and `src/superclaude/skills/sc-reflect-protocol/SKILL.md:256`, `:387`, `:721`.

Post-release now:

- `src/superclaude/skills/sc-post-release-protocol/SKILL.md:391` says it is person-run, writes docs and may open a pull request, so it is on the never-as-worker list, has no `--unattended` mode, and that the list cannot guard a governed agent's brief or a command another command calls (the supported caller is a person's own session).
- `src/superclaude/commands/post-release.md:86` says the same in one sentence, and the STOP rules (`:46-48`) make `--unattended` an unknown flag that stops with the usage block and no write.
- The list itself names it: `src/superclaude/core/WORKER-CONTRACT.md:24`.
- Tests: `tests/commands/test_post_release_command.py:98-102` (no unattended heading, the words "never a worker", no `--unattended` in the command), `tests/skills/test_post_release_contract.py:369` (the boundary sentence), `tests/skills/test_worker_contract.py:3219-3223` (the reasons its git writes and staging text are allowed).

Verdict: MATCHES the never-as-worker pattern, and says more than issue and pr-submit do, which say nothing in their own files. An unattended section DOES NOT APPLY, because the skill is on the list and the five worker-capable peers have a section only because they are not.

## Part 10: The `DECISION NEEDED:` line

The rule: a message that waits for a person ends with one line that starts exactly `DECISION NEEDED:` followed by the question and, for a choice, the options. Source of the wording: `src/superclaude/core/WORKER-CONTRACT.md:73` (WC-20, which speaks of worker sessions) and the reader of the marker, `src/superclaude/cli/sweep/asks.py:4-6` (which reads the tail of a worker transcript).

Other skills:

- issue: the skill's own single question (`src/superclaude/skills/sc-issue-protocol/SKILL.md:94`, `:122`) has no marker; the marker is in the launch prompt template `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:37` ("approve the plan at <path>?").
- brainstorm: `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:135` ends the interactive batch message with the line.
- workflow: `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:120` has a launched worker with no user end its final message with the line, naming the open blocker ids and the head sha.
- implement: `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:89` ends a waiting stop message with the line, except under `--unattended`.
- pr-submit: none. Looked at the whole skill folder (a grep finds no hit); `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:334` proposes "fix these? y/n" with no marker.
- troubleshoot: `src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md:171` ends the remediation-offer message with the line; the skill's own step (`src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:587`, "Ask one yes/no question. Wait.") leaves the marker to the template.
- reflect: none. A grep of the whole skill folder finds no hit.
- Outside the eight but on the same never-as-worker list: `src/superclaude/skills/sc-release-protocol/SKILL.md:63` ends its go request with the line, and `src/superclaude/commands/release.md:52` says a run that needs the owner ends its message with it.

Post-release now: the skill waits for the person in four places and uses the line in none of them: the output-directory question (`src/superclaude/skills/sc-post-release-protocol/SKILL.md:103`, `:267`, `:355`) and the confirmation of outward-facing or hard-to-reverse actions (`:401`, also `:389`). A grep for `DECISION NEEDED` over the skill folder and the command finds nothing.

Verdict: GAP (G5), low to medium. Peers split (four use it, issue only in a template, two never), so it is not universal; but release, the closest person-run, never-as-worker peer, uses it, and without it a waiting message is plain text that nothing can tell from an ordinary answer. I cannot show that the sweep reads a person's own session, so the benefit rests on consistency with release, not on a rule that names post-release. Smallest text, one sentence added to the Guardrails bullet at `SKILL.md:401`: "A message that waits for the person (the output-directory question and each confirmation above) ends with one line that starts exactly `DECISION NEEDED:` followed by the question and, for a choice, the options." Add one test line beside `tests/skills/test_post_release_contract.py:369`.

## Part 11: Tests that pin the skill

Other skills:

- issue: `tests/skills/test_issue_protocol.py:1-8` (3101 lines) pins the frontmatter, the two-way inventory of refs, templates and scripts, the spawn rule and the template markers; its header also says it pins the file's size, which post-release deliberately does not copy.
- brainstorm: `tests/skills/test_brainstorm_protocol.py:1-4` (104 lines) is a drift guard on one section (Wave 2A must route to the research engine and not copy search parameters); it reads `SKILL.md` at `:11`.
- workflow: `tests/commands/test_workflow_command.py:16`, `:36`, `:58`, `:70` read the skill and command texts, and `tests/skills/test_workflow_remediation.py:13` runs `remediate.py`.
- implement: `tests/skills/test_implement_unattended.py:34-35` reads the skill, and `:193` checks that the unattended section names the installed ref path; ten more `tests/skills/test_implement_*.py` files exist.
- pr-submit: `tests/pr_submit/test_cosmos_protocol.py:26-34` reads `SKILL.md` and runs its code block; `tests/pr_submit/test_merge_guard_protocol.py:21` and `:481` pin the wiring lines of the skill.
- troubleshoot: `tests/troubleshoot/test_diagnostic_worker_contract.py:16` points at the skill folder to check the worker contract, with many other files in `tests/troubleshoot/`.
- reflect: `tests/cli/reflect/test_shadow_skill_contract.py:17-20` reads the skill, and `tests/cli/reflect/test_panel_contract_lint.py:98-105` fails when the field lists in the skill's contract section drift from pinned constants.

Post-release now (all read in this session):

- `tests/commands/test_post_release_command.py` (122 lines): the command's frontmatter, STOP rules before Activation, the Activation handoff, that the command's Will Not agrees with the skill, never-a-worker, related commands, no source-tree path.
- `tests/skills/test_post_release_contract.py` (550 lines): the skill text: the helper subcommands and the wave that calls each (`:96-110`), the helper rule (`:135`), the file table (`:260`), the skill-wide sections after the waves (`:280`), the error table rows (`:318-346`), the never-as-worker sentence (`:369`), the PR-target guardrail, the read-only scanner profile. Its header says it "pins words a reader acts on, never a length" (`:1-5`).
- `tests/skills/test_post_release_resolve.py` (376 lines) and `tests/skills/test_post_release_manifest.py` (503 lines): `scripts/resolve.py` against real git repositories built by `tests/skills/post_release_fixtures.py` (a support file, not tests), covering `tag`, `lineage`, `baseline`, `stub` and `finish`, and the two templates.
- `tests/skills/test_post_release_base_branch.py` (79 lines): the default-branch wording of the skill.
- `tests/docs/test_post_release_docs.py` (70 lines): the changelog entry and the user guide section.
- `tests/unit/test_cli_install.py:729-811` (`TestPostReleaseCommandContract`): the command is discoverable and installs, the skill installs standalone, and its frontmatter has `name`, `allowed-tools` and `argument-hint`.
- `tests/skills/test_worker_contract.py:1045`, `:3219-3223`, `:3758-3766`: the never-as-worker list and the stated reasons for the skill's git writes.
- `src/superclaude/cli/eval/suites/post_release_command_contract.yaml` (140 lines): an eval suite that guards the command-to-skill wiring. A listing of that suite folder shows no matching suite for any of the seven peers.

Verdict: MATCHES, and more than most peers because the helper is tested against real repositories. One GAP (G6): no test pins the per-wave Entry and Exit criteria (a grep of the contract test for `Entry criteria` and `Exit criteria` finds nothing), and none checks that the 8 field names of the RESULT header (`SKILL.md:308-318`) equal those of the return contract table (`:329-338`). Reflect does the second kind of check (`tests/cli/reflect/test_panel_contract_lint.py:98-105`). Smallest fix: two tests in `tests/skills/test_post_release_contract.py`, one that each of the six wave sections holds both phrases, one that the field names of the table are a subset of the lines of the RESULT block.

## Checklist, guide section 5.10 (`docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:781-805`)

One line per item, in the guide's order. "Our file" lines are in post-release SKILL.md unless another file is named.

1. Thin command layer (guide `:785`): met. `src/superclaude/commands/post-release.md:64-70` is the Activation that invokes the skill; the command is 93 lines and says it holds no protocol body (`:81`). Its Behavioral Summary (`:38-44`) is a short description, not steps.
2. Frontmatter has `name`, `description`, `allowed-tools` (`:786`): met. `SKILL.md:2-4`.
3. Behavioral protocol only, under 500 lines (`:787`): met on the guide's own wording; the file is 403 lines and the how-to detail sits in the refs and the script. This comparison adds no size rule of its own.
4. `allowed-tools` at the minimum needed (`:788`): not met in one detail. `TodoWrite` at `SKILL.md:4` is unused (G1). The unscoped Bash is explained at `SKILL.md:15-24`.
5. Purpose says what the skill does and does not do (`:789`): met. `SKILL.md:39-59` and `:385-391`.
6. Will and Will Not boundaries (`:790`): met. `SKILL.md:379-391`; the command repeats them at `post-release.md:74-86`.
7. Refs hold the algorithm and template detail (`:791`): met. Four refs and two templates, `SKILL.md:69-75`.
8. SKILL.md declares when each ref loads (`:792`): met with two wrong cells (G3). `SKILL.md:72-75`.
9. Input contract has STOP and WARN (`:793`): met. `SKILL.md:99-103` and the command's STOP rules, `post-release.md:46-48`.
10. Output contract has return fields (`:794`): met. `SKILL.md:325-338`.
11. Agent delegation is explicit (`:795`): met through the ref. `Task` is in `SKILL.md:4`; the body says to fan out scanners (`:192`, `:204`) and `refs/fan-out-pattern.md:12` binds each scanner by `subagent_type` to a read-only profile; the body itself never says "Task tool".
12. Routing row in the guide (`:796`): met, in another file: `src/superclaude/core/HOW-WE-WORK.md:238` and `:358`.
13. No hardcoded `src/superclaude/...` path (`:797`): met. A grep for `src/superclaude` over the skill folder and the command finds nothing.
14. Worker eligibility decided (`:798`): met. `SKILL.md:391` and `post-release.md:86`: never-as-worker.
15. Every blocking step has an unattended resolution (`:799`): does not apply. No `--unattended` mode; the command is on the never-as-worker list (`SKILL.md:391`).
16. Worker contract on every outcome (`:800`): does not apply, same reason.
17. No Orca dispatch (`:801`): met. A grep for `orca`, `worker-start`, `dispatch` and `task-create` over the skill folder and the command finds nothing.
18. Outward defaults off under `--unattended` (`:802`): does not apply. There is no `--unattended`; outward actions are confirmed by default instead (`SKILL.md:401`).
19. Short blocking waits (`:803`): does not apply. The wait limit exists for worker heartbeats (`src/superclaude/core/WORKER-CONTRACT.md:48`, WC-10) and this is not a worker.
20. Parallel-safe writes (`:804`): does not apply under `--unattended`; the default output folder carries the version (`post-release.md:36`, `docs/testing/<version>/`).
21. Nested invocations propagate (`:805`): does not apply. The optional reuse of a project's task and reflection tools (`SKILL.md:192-198`) runs in a person's own session; there is no `--unattended` to pass on.

## Gaps found

Six GAP verdicts. None changes what the skill does when it runs; G2, G3 and G4 are wrong or missing statements that could mislead a run, G1, G5 and G6 are checklist and consistency gaps.

- G1 (Part 1, low): `TodoWrite` is listed in `allowed-tools` (`src/superclaude/skills/sc-post-release-protocol/SKILL.md:4`) and nothing uses it. Smallest fix: delete `TodoWrite, ` from that line.
- G2 (Part 3, medium): the Wave 5 exit criteria (`SKILL.md:256`) do not require `finish` to succeed, although `SKILL.md:252` makes it the last write and says the run is `failed` until it does. Smallest fix: add "`finish` printed `DONE`" to the exit list; this also names the one success word the skill never mentions (`resolve.py:559`).
- G3 (Part 5, medium): two cells of the file table name the wrong waves. Playbook row (`SKILL.md:74`) must say "Waves 2, 3 and 4, for each workstream you run" because Wave 2 uses its glob sets and install classification (`SKILL.md:148`, `:160-169`); golden-rule row (`SKILL.md:72`) must say "Wave 0, once, up front; read again in Wave 5 for the self-check" because `SKILL.md:244` sends Wave 5 back to it.
- G4 (Part 7, medium): the error table (`SKILL.md:342-362`) has no row for `TAG_BAD_NAME` (STOP at `:98`), for a refused `stub` (STOP at `:173`) or for `TAG_LOCAL_UNVERIFIED` (continue at `:92`). Smallest fix: the three rows written out in Part 7, plus their three phrases in the scenario list of `tests/skills/test_post_release_contract.py:320-333`.
- G5 (Part 10, low to medium): the skill waits for the person (`SKILL.md:103`, `:267`, `:355`, `:401`) without ending the message in a `DECISION NEEDED:` line, which release, the closest person-run peer, does use (`src/superclaude/skills/sc-release-protocol/SKILL.md:63`). Smallest fix: the one sentence given in Part 10, added to the Guardrails bullet at `SKILL.md:401`, and one test line beside `tests/skills/test_post_release_contract.py:369`.
- G6 (Part 11, low): no test pins the per-wave Entry and Exit criteria, or that the 8 field names of the RESULT block (`SKILL.md:308-318`) match the return contract table (`SKILL.md:329-338`). Smallest fix: the two tests described in Part 11, in `tests/skills/test_post_release_contract.py`.

Verdicts that are not gaps, so the list is complete: Part 2 MATCHES; Part 4 MATCHES; Part 6 MATCHES; Part 8 MATCHES (DIFFERS ON PURPOSE from brainstorm, workflow and reflect on a contract file and version); Part 9 MATCHES (an unattended section DOES NOT APPLY); unscoped Bash DIFFERS ON PURPOSE; the command's own `allowed-tools` differs from the peers and needs no change.

## What I did not check

- I did not run any test or any script; all statements about tests are from reading them. In particular I did not run `tests/skills/test_post_release_contract.py` against the proposed edits.
- I did not read the four post-release refs in full (`refs/additive-diff.md`, `refs/fan-out-pattern.md`, `refs/golden-rule-evidence.md`, `refs/workstream-playbook.md`), only their headings and the lines cited; nor the two templates beyond their first lines.
- I read `scripts/resolve.py` only at its header and its `stub` and `finish` parts (`:1-34`, `:474-583`), not the `tag`, `lineage` and `baseline` code. So I did not check that the skill passes every flag the script accepts (for example whether a run ever needs `lineage --refresh`, `resolve.py:11`).
- I did not read `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md` in full, so "none" for pr-submit wave exit criteria means none in `SKILL.md`.
- I read the peers' SKILL.md files in full only for issue, implement and workflow; for pr-submit I read lines 14-103 and 225-408, for brainstorm 86-135 and 319-440, for troubleshoot 48-147 and 575-711, for reflect 100-190, 719-738, 1451-1475 and 1823-1892. A claim of "none" for a peer rests on a grep of its whole folder, named in each place.
- I did not read the peers' refs beyond the lines cited, and I did not open the installer to see whether `scripts/` of a skill is copied on install (implement's script is listed in the install baseline at `tests/unit/test_cli_install.py:215`; post-release's `scripts/resolve.py` is not listed in that baseline table, which is a snapshot of an old wheel and not a current inventory).
- I did not check the user guide or changelog text that `tests/docs/test_post_release_docs.py` pins.
- Em and en dashes in the repo files I quote were not counted; this file uses none.


## Gap status (closed in Task 14, after this comparison)

All six gaps were closed in `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, each with a test in `tests/skills/test_post_release_contract.py` that failed before the edit (7 failed, 77 passed when the tests were added; the six per-wave and header cases were already true and stay as guards):

| Gap | Fix | Test |
|---|---|---|
| G1 | `TodoWrite` removed from `allowed-tools` (line 4) | `test_allowed_tools_lists_only_tools_the_skill_uses` |
| G2 | Wave 5 exit criteria require `finish` printed `DONE` | `test_wave_five_does_not_exit_until_finish_has_printed_done` |
| G3 | File table: playbook row says Waves 2, 3 and 4; golden-rule row says it is read again in Wave 5 | `test_file_table_names_every_wave_that_uses_the_playbook_and_the_golden_rule` |
| G4 | Error table rows for `TAG_BAD_NAME`, `TAG_LOCAL_UNVERIFIED` and a refused `stub` | `test_error_table_has_a_row_for_the_remaining_helper_words` |
| G5 | Guardrails: a message that waits for the person ends with the `DECISION NEEDED:` line | `test_a_message_that_waits_for_the_person_ends_with_the_decision_needed_line` |
| G6 | Per-wave Entry and Exit criteria and the RESULT header against the return contract table are pinned | `test_every_wave_has_entry_and_exit_criteria`, `test_result_header_carries_every_field_of_the_return_contract_table` |

Spot check by the orchestrator: seven peer citations (release `SKILL.md:63`, troubleshoot `report-template.md:171` and `SKILL.md:30`, workflow `refs/remediation.md:120`, `WORKER-CONTRACT.md:73`, issue `templates/launch-prompt.md:37`, reflect `test_panel_contract_lint.py:98-105`) were re-read and match what the comparison says.
