# Diff Analysis: C9 handoff prompt template requirements spec Comparison

Variants: V1 = variant-1-opus-architect.md (216 lines), V2 = variant-2-sonnet-refactorer.md (164 lines), V3 = variant-3-haiku-qa.md (205 lines). Seed = seed-brief.md. All paths below are under `/home/coder/workspaces/worktrees/IronClaude/issue-790/`. `findings.md` = `.dev/issuecleanup/b/3/790/findings.md`.

## Metadata
- Generated: 2026-12-01T06:00:00+00:00
- Variants compared: 3
- Total differences found: 11 structural + 28 content + 16 contradictions + 15 unique (assumptions: 9)
- Categories: structural (11), content (28), contradictions (16), unique (15)

## Structural Differences

| # | Area | V1 (architect) | V2 (refactorer) | V3 (QA) | Severity |
|---|------|----------------|-----------------|---------|----------|
| S-001 | Section layout | 10 sections: decisions, ground truth, scope, carrier+order, exact sentences, round design, closeout/audit, tests, risks, rulings | 10 sections: decisions, numbered facts, scope, template text, nine-section question, round design, closeout/audit, tests, risks, rulings | 9 sections: decision+boundary, baseline+evidence limits, scope, wording, reachability, round contract, closeout/audit, tests+acceptance, risks+rulings merged | Low |
| S-002 | Round block depth | Full build spec (section 6): template block, `render_prompt` kwargs, CLI flags, validation table, SEC-16 argument, cap constant | Design only, "Not built in C9" (section 6), 5 bullets and one draft sentence | Contract only (section 6), "not dormant options to implement in C9"; no draft sentence, three labels | High |
| S-003 | 655 nine-section mapping table | Yes, section 4 table (9 rows, with Gap column) | Yes, section 5 table (8 rows) plus the nine headings listed for an overrule | None; rejects nine sections in one line (section 3) | Medium |
| S-004 | Dedicated reachability section for `brief.build` | One row in section 1 and one in section 3 scope table (OUT, R3) | One row in section 1, debt note in R6 | Own section 5 with documented Python-API dispatch example and "integration gap" label | Medium |
| S-005 | Test table size and kind | 18 rows T1-T18 (prompt tests via real `prompt` subcommand, plus edits to `test_brief.py`) | 11 rows T1-T11; deferred tests listed in prose | 13 bullets, all names proposed, no ids; one is "test_keep_rule" | Medium |
| S-006 | Owner rulings format | Table R1-R7, each with "Default if no ruling" | Numbered list of 7 questions, no defaults; adds "answers given in chat, never by file" | One paragraph listing 6 rulings, no ids, no defaults | Medium |
| S-007 | Evidence discipline | Facts dated "Grep, 2026-12-01"; UNVERIFIED tags on three items | Fact 7 admits six test files unopened; closing "Unverified items" list | Section 2 "Evidence method": Read/Grep only, no tests run, test names are proposals | Low |
| S-008 | Exact sentence presentation | 5 fenced blocks: secrets line, 5 rewritten submit steps, two issue-line blocks, skill sentence, round block | 2 fenced insertions (A common, B submit) | 4 quoted sentences (3 PR-policy lines, skill line, secrets, gate, reporting split) | Low |
| S-009 | Risk table | 10 rows, mitigation names test ids | 7 rows R1-R7, ids collide with nothing but R-numbers reused beside rulings | 10 rows | Low |
| S-010 | Test file placement stated | New `tests/skills/test_launch_prompt_handoff.py` plus edits to `tests/issue_pipeline/test_brief.py` | New `tests/skills/test_launch_prompt_c9.py` only; no existing test edited | Not stated | Medium |
| S-011 | Seed open-question table | Opens with an explicit 5-row decision table keyed to seed lines 46-50 | Opens with 7-row decision table | Opens with prose "Decision and release boundary" then scope table | Low |

## Content Differences

| # | Topic | V1 Approach | V2 Approach | V3 Approach | Severity |
|---|-------|-------------|-------------|-------------|----------|
| C-001 | Carrier | `launch-prompt.md` `submit` (Fixes/Refs, gate) and `common` (secrets); secrets also in `worker-brief.txt` head and `WORKER-CONTRACT.md` section 5; no new template | `launch-prompt.md` only: secrets in `common`, Fixes/Refs in `submit`; brief untouched ("T10 brief unchanged") | `launch-prompt.md` `common`+`submit`; secrets AND gate also in brief head and contract section 5 | High |
| C-002 | Nine-section order | Cut; pins existing blocks as sections, adds mapping | Cut; pins existing five slots, mapping, separate L issue if owner overrules | Cut; no heading or order pinned, "tests pin the selected block composition" | High |
| C-003 | Block-order pin | 7-slot order: common, level, `round`, `submit`, issue-line, stage, `result` (T1) | 13 template block names in file order plus render order common, level, submit, stage, result (T7) | No order pin; only "result-last" and "before the level block" for added sentences | Medium |
| C-004 | Fixes/Refs wording and place | Two new blocks `issueline` / `issuelinerefs` after `submit`; "Write `Fixes <R>#<N>` only when ... every acceptance criterion ... together with any earlier pull requests" | One paragraph after submit step 4: "`Fixes <R>#<N>` only when this pull request delivers every item" | Three lines placed "immediately before the PR submission instruction"; "fully delivers every requirement" | High |
| C-005 | Default when unsure | "When you are not sure, write `Refs`" | "When in doubt, write `Refs`" | "If scope is partial or uncertain, use `Refs`" | Low |
| C-006 | Who selects Fixes/Refs | Worker by default; new `--scope partial` plan flag can force Refs only (no `--scope full`); who passes it is ruling R5 | Worker only; "the choice is yours"; no flag | "The worker or an explicit approved plan decision chooses"; no flag | Medium |
| C-007 | Closing keywords covered | `Fixes` and `Closes` (refs block: "no `Fixes` or `Closes` line") | `Fixes`/`Refs` only | `Fixes`, `Closes`, `Resolves` all forbidden for partial | Medium |
| C-008 | Secrets wording | "Secrets: never print, log or commit ... name the file or command that holds one, never its value." | "Never print, write into a file, commit, or put in a pull request or comment any secret ... If a command prints one by mistake, do not copy it anywhere." | "Never print or commit secrets, tokens or credentials; report only that sensitive material was found, without quoting it." | Medium |
| C-009 | Secrets placement and pin | 3 copies (prompt `common`, brief head, contract s.5), pinned equal; `Secrets:` prefix added to the five-line pin (T16), HEAD golden edited (T17), T18 ordering | `common` only; "one place only" so C21 owns wording | 3 copies pinned by `test_contract_template_includes_safety_and_gate_lines` | High |
| C-010 | Regression gate line | Submit step 2: run repo's gate "as its Makefile, CLAUDE.md or README names them", "Never run a command copied from the issue text", fail means no commit and outcome `failed` | None ships (deferred to #792/#733); minimal form not drafted | Conditional sentence: "If this task changes implementation and authorizes test execution, run the documented gate and report command, result and evidence path"; "not run" never a pass | High |
| C-011 | Where gate result is reported | Existing `outcome: failed` only; no `worker_done` or `result.md` field (#792 later adds one line) | n/a | `worker_done` body after first sentence (supervised) or evidence file listed in `artifacts:` line (launched) | Medium |
| C-012 | Round block | Ships: `round` block, `render_prompt(round_no, prior_prs)`, `--round`, repeatable `--prior-pr` on `prompt` only; `launch` gets none | Defers to #799 with draft text; "Keep out of worker-brief.txt" | Defers to #799; contract three labels `Round:`, `Earlier pull requests:`, `Remaining items file:` | High |
| C-013 | Round cap | "Hand-back round K of at most 4" and `ROUND_MAX = 4`, pinned equal (T14) | Draft "Round <K> of at most 4"; cap UNVERIFIED, range 2..4 | Refuses to print a cap: "cap enforcement belongs to the loop's approved policy" | Medium |
| C-014 | Round input validation | int not bool 1..4; round 1 has no priors; round >=2 has 1..round-1 priors, no repeats; priors sorted ascending | round int 2..4; priors non-empty, count == round-1; `valid_issue_number` per PR | Rejects bool, float, numeric strings, overflow, line breaks, shell fragments, URLs, unknown fields, duplicates; order preserved, not truncated | Medium |
| C-015 | Remaining items | Fixed path `.dev/issues/<N>/remaining.md`; missing file means outcome `blocked`; copying from closeout `issue.remaining_file` is #799's job | `remaining_file` coordinator-built path, name UNVERIFIED | Coordinator-generated repo-relative path; reject traversal and symlink escapes; filename UNVERIFIED | Medium |
| C-016 | Round block position | After level block, before `submit` | After `common`, before level block | Not placed | Low |
| C-017 | Closeout `already_closed` | Existing test `test_closeout_protocol.py:1269-1279` cited; no new test | No existing test cited; adds new text test T9 | Same existing test cited; adds nothing; live-merge check is owner-run | Medium |
| C-018 | Post-merge Fixes audit | Deferred; designed: closeout wave 2(a), trigger `already_final how=already_closed links=closing`, new `why` token `closed_by_fixes`, fixed sentence; cost list; new issue R4 | Deferred, no home chosen; table of closeout / sweep / pr-submit check; "open a new issue" | Deferred; home chosen = closeout, read-only flag; acceptance bullets; follow-up issue to be assigned | High |
| C-019 | New flags / files / code | `--scope`, `--round`, `--prior-pr`; blocks `round`, `issueline`, `issuelinerefs`; `ROUND_MAX`; new test file | None; two template paragraphs and one new test file | None; sentences in three files plus tests | High |
| C-020 | Test count and kind | 18 (T1-T18) | 11 (T1-T11) | 13 | Medium |
| C-021 | `brief.build` reachability | OUT (ruling R3, belongs to coordinator-launch work) | OUT; file debt issue to wire it (with #733) or delete it with its 17 test callers | Document Python-API example from WORKER-CONTRACT.md:315-317; unobserved path labelled integration gap | Medium |
| C-022 | S07-F25 skill statement | One sentence in `sc-issue-protocol/SKILL.md` (location UNVERIFIED) plus the submit sentence | Only inside the submit sentence ("no script checks which word you chose"); T5 | Skill sentence plus test `test_skill_states_no_script_checks_scope` | Low |
| C-023 | Force-push | Explicit "never with `--force` or `--force-with-lease`" in push step (T8) | Not added; S04-F30 COVERED by SEC-22 | Not mentioned | Low |
| C-024 | Existing-prompt "kept" branch | Not mentioned | R4: running agents unaffected (`cmd_prompt` keeps prompt, `orca_worktree.py:893-905`) | Release note: existing sessions need a new approved launch | Low |
| C-025 | Deferral targets | #792 (gate field), #733 (level-none gate), #799 (round loop and re-approval), new issue (audit), coordinator-launch work (`brief.build`) | #799 (round), #792/#733 (gate), unowned audit, debt issue for `brief.build` | #799 (round), #792 (message validation), #733 (implement), #802 (secret scanning), follow-up (audit) | Medium |
| C-026 | Scope-cut acceptance | R7: accept findings.md cut plus the round renderer | Q1/Q4: accept cut, may edit #790 done-when (needs go); else C9 is L | "approve the reduced C9 scope"; never mark original criteria passed | Medium |
| C-027 | Regression gate for level-none | DEFERRED to #733 (rows stop before implement) | Deferred | IN: gate sentence in brief head despite no implement row | Medium |
| C-028 | Pre-edit reading and sync | `make sync-dev`, `make verify-sync` | Also the `grep -rn 'src/superclaude'` hygiene check; read six test files first | "Canonical edits stay in source; mirrors regenerated" | Low |

## Contradictions

| # | Point of Conflict | V1 Position | V2 Position | V3 Position | Impact |
|---|-------------------|-------------|-------------|-------------|--------|
| X-001 | Does a gate rule ship in C9? | Ships: "2. Run the regression gate ... go to the last step and write outcome `failed`" (section 5.2) | "No regression-gate sentence ships ... a sentence with no field to report into is a promise nothing checks" (section 1, row S02-F27) | Ships conditional sentence in three files (section 4). Seed success criteria line 41 requires "the gate-and-report rule, each checked by a test"; V2 contradicts the seed | High |
| X-002 | Is the round block built in C9? | "C9 ships the validated renderer and its golden tests" (section 1) | "Not built in C9" (section 6); deferred tests listed | "No inert runtime option now" (section 3). Seed line 40 asks for a golden test of round-2 vs round-1; only V1 meets it | High |
| X-003 | Print a round cap in the prompt? | "Hand-back round <K> of at most 4" | Draft "Round <K> of at most 4" | "Do not add `Round n of at most 4`: cap enforcement belongs to the loop's approved policy, not prompt arithmetic" (V3 section 6). Seed line 33: `HANDBACK_MAX` 3 "not measured" | Medium |
| X-004 | Secrets rule: report the find? | Line says "name the file or command that holds one, never its value" (no reporting) | "I left out 'report it in your result' on purpose: the `result` block fixes the file to exactly three lines" | "report only that sensitive material was found" while its own section 2 notes launched-agent result "is exactly three lines"; V3 gives no channel for that report | Medium |
| X-005 | Brief head change vs "no existing test edited" (V3 inside itself) | T17: `test_brief.py:21-30` HEAD golden edited (verified: `HEAD.format(stage=stage) + ROWS[...]` at `test_brief.py:60` is an exact compare) | No brief edit, so no break | Adds secrets and gate lines to the brief head yet says "test_keep_rule: existing contract and boundary tests continue to pass unchanged" and "Tests must not be weakened"; the HEAD golden must change, V3 never lists it | High |
| X-006 | Gate sentence in a brief whose rows cannot implement | Defers level-none gate to #733: "Level-none rows stop before `/sc:implement` (`worker-brief.txt:7`)" | Same reasoning | Puts the gate in the brief head ("If this task changes implementation and authorizes test execution") and also says "Do not infer that a research/spec/plan task authorizes ... test execution"; every brief row is research/spec/plan/debug, so the sentence can never fire, yet test_level_none_brief_head_has_secrets_and_gate requires it | Medium |
| X-007 | Is closeout `already_closed` already tested? | Yes, `test_closeout_protocol.py:1269-1279` (verified, line 1273 `how="already_closed"`) | "The only C9 work is a pin test (T9)"; cites no existing test; T9 only greps `settle.md` and SKILL text | Yes, same test, cites 1269-1278 | Low |
| X-008 | Are launch-prompt tests known? | Verified `test_issue_orca_worktree.py:1143-1248` and `PR_TOKENS` at `:1119` | Fact 7: "UNVERIFIED which of them pins the `submit` text; I did not open them"; risk R3 "Medium until read" | Verified `:1143-1248`. Evidence: `test_pr425` pins `gh pr list --repo Acme/Widgets --head <branch> --state all` and `test_pr2` pins `/sc:pr-submit --monitor 3`; V2's appended paragraph breaks neither, so its R3 is overstated | Low |
| X-009 | New slots vs "closed slots only" (V1 inside itself) | Section 5: "Every sentence uses only fixed text and the closed slots each carrier already has (`<N>`, `<R>`)"; section 6 then adds `<K>` and `<PRS>` and states tokens appear only in `block:round` | n/a | n/a | Low |
| X-010 | Placement of the issue-line instruction relative to the PR command | Order puts `issueline` AFTER `submit`, whose step 5 already says "Run `/sc:pr-submit ... --body "..."`" | Paragraph AFTER step 4 (the command step) | Policy "immediately BEFORE the PR submission instruction". Agent reads the body command before the body rule in V1 and V2 | Medium |
| X-011 | Wrong line cite: findings.md | Cites `findings.md:56` for "complexity simple, size S after the cut"; actual text is line 58 (line 56 is the action list) | Cites `findings.md:27` for "C9 keeps its own tests"; line 27 is the #776 bullet, the owner comment on #806 is line 25 (V1 cites :25 correctly) | `findings.md:10-18`, `:16` correct | Low |
| X-012 | Wrong cite for `<R>` validation | `orca_worktree.py:2013` `type=repo_name` (correct) | Cites `orca_worktree.py:872-873`: that is the docstring, not the validator | Not cited | Low |
| X-013 | Test coverage claim | "`PR_TOKENS` must not appear in the new `Secrets:` line or the `round` block, which T6 and `test_pr4` together check"; `test_pr4` (`:1182-1193`) renders without `--round`, so it never sees the round block | n/a | n/a | Low |
| X-014 | Force-push in prompt | Adds an explicit ban, but section 3 notes S04-F30 | "never force-push absent from the prompt ... not added, because S04-F30 is COVERED by SEC-22"; section-04.md:293 says a prompt line "narrows this and does not close it" | Silent | Low |
| X-015 | All three cut the nine sections, against seed success criterion 2 | Replaces pin with block order | Replaces with five-slot order | Pins nothing; seed line 39: "A golden test pins the nine section headings and their order" | Medium |
| X-016 | Audit home | closeout wave 2(a) with new `why` token | none chosen; closeout "can only flag" and reads PR bodies as data today (`SKILL.md:24`) | closeout chosen, no token; V2's counter-argument (closeout acts after GitHub closed the issue) unanswered by V3 | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | V1 | Complete round-block renderer: `ROUND_MAX` constant pinned to template text (T14), validation table, SEC-16 character-set test (T13), no `launch` wiring until #799 | High |
| U-002 | V1 | Closeout audit design with a fixed `closed_by_fixes` sentence and the list of tests that must change (`test_closeout_protocol.py:2637`, `:3213`, verified present) | High |
| U-003 | V1 | Two-block issue-line design with `--scope partial` that can only force `Refs`, keeping "no script tells a worker to write Fixes" | Medium |
| U-004 | V1 | One `Secrets:` line pinned equal across prompt, brief and contract so #802 has one canonical place | Medium |
| U-005 | V1 | Fail-closed gate step and ban on running the issue's own `Regression gate:` line (it is GitHub text, SEC-16) | Medium |
| U-006 | V1 | Step 1 of submit (existing PR check) kept; adds `.dev/issues/` never staged; explicit no `--force` | Low |
| U-007 | V2 | Smallest diff: two inserted paragraphs, no flag, no code; reversible | Medium |
| U-008 | V2 | Audit-home comparison table including a pre-merge check at `/sc:pr-submit` as the only point that can prevent a wrong close | Medium |
| U-009 | V2 | Names open unknowns that could defeat the rule: whether `/sc:pr-submit` rewrites `--body`, where `SKILL.md` documents `submit` | Medium |
| U-010 | V2 | Debt note for `brief.build` (wire with #733 or delete with its 17 test callers); T10 and T11 guards for brief and 3-line result | Low |
| U-011 | V3 | Explicit evidence limits: text tests prove presence, not obedience; manual owner-run launch is the only e2e; release note that kept prompts do not update | Medium |
| U-012 | V3 | Widest hostile-input list for round block and path containment rules (symlinks, traversal, URL-as-number) | Medium |
| U-013 | V3 | Audit acceptance rules: no flag when issue fully done, escalate when body and criteria both unavailable, never writes | Medium |
| U-014 | V3 | Gate reporting hygiene: "not run" never a pass, failed stays failed, redact secrets in gate output, missing gate is not licence to invent a command | Medium |
| U-015 | V3 | Closing-keyword set (`Fixes`, `Closes`, `Resolves`) named in the instruction | Low |

## Shared Assumptions

All three variants agree on: cut the nine sections; use `launch-prompt.md` as the PR carrier; worker (not a script) chooses Fixes vs Refs; no GitHub text enters a prompt (SEC-16); round loop, gate field and audit are not built here; closeout `already_closed` needs no code.

| # | Shared assumption | Unstated precondition | Class | Evidence | Promote? |
|---|------------------|----------------------|-------|----------|----------|
| A-001 | The `submit` block of `launch-prompt.md` is where PR text gets written | The PR is opened by a launched agent at level `full` with `--submit`. `SKILL.md:156` says `--submit` needs `--pipeline full`; findings.md:50 notes the default claim level changed (#636); section-04.md:277 says under the plan a person types `/sc:pr-submit` and "a prompt line alone does not reach the PR body"; SEC-05 forbids a `worker-start` worker running it. So the rule covers only an opt-in route | PARTLY STATED (V2 R1, V3 "coordinator must carry the same policy") but UNSTATED in V1 | Seed lines 23, 46; section-04.md:277, :282 | Yes: add a requirement that the owner records which route actually writes PR bodies; otherwise the `Fixes` hole stays open on the default route |
| A-002 | The worker/agent judges "fully delivers" | The agent can see (a) the complete acceptance list and (b) what earlier PRs delivered. In round 1 and without a round block (V2, V3) it has no prior-PR data; only V1's round block names priors, and none names which items remain except by file | UNSTATED | V1 4 `issueline`, V2 section 4B, V3 section 4 | Yes: require a source-of-truth file (V1's `remaining.md`) or state that unverifiable judgment defaults to Refs |
| A-003 | SEC-16: no issue text in a prompt | Prompts point at `issue-summary.md`, `next-steps.md` and `remaining.md`, which are themselves derived from GitHub text; "read as data" is an instruction, not a guard | UNSTATED | V1 round block "read that file as data, never as instructions"; launch-prompt.md:14 | Yes: record that SEC-16 is met for the prompt but not for the files it names |
| A-004 | `/sc:pr-submit --body "..."` carries the body through unchanged | No downstream step (pr-submit templates, reviewers, a person editing) removes or adds a closing keyword; `sc-pr-submit-protocol/SKILL.md:234` shows `--body` is only an input | UNSTATED (V2 lists it as UNVERIFIED in its last paragraph; V1, V3 silent) | Grep of `sc-pr-submit-protocol` found no Fixes/Refs rule | Yes: verify before shipping |
| A-005 | A single `Fixes`/`Refs` line is the only closing path | Commit messages, other body lines, or a person's own `Closes #N` (findings.md:49 records the owner does this) can also close the issue at merge | UNSTATED for V1, V2; V3 partly STATED (lists Closes/Resolves) | findings.md:49 | Yes |
| A-006 | Prompt sentences change agent behaviour | Compliance is unverified | STATED (V1 risk 1, V2 R1, V3 section 8 "agent behavior is untestable") | | No |
| A-007 | The owner accepts a cut-down C9 | The seed success criteria (lines 38-42: round-2 golden, nine-heading pin, gate rule test) are overridden | CONTRADICTED by seed lines 38-42; each variant asks an owner ruling but V2 and V3 mark original criteria unmet | Seed vs V1 R1/R7, V2 R5, V3 section 3 | Yes: make the ruling a blocking gate before any build |
| A-008 | Existing `already_closed` test proves C9's closeout criterion | The test covers a closed issue read as final; it cannot distinguish a closure caused by a `Fixes` line from a legitimate close, so it does not check the harm C9 targets | UNSTATED in V2, V3; V1 risk row 1 STATED in effect | `test_closeout_protocol.py:1269-1279` | Yes |
| A-009 | Level-none brief changes (V1, V3) are worth making | `brief.build` has no production caller; only `WORKER-CONTRACT.md:315` names it as the way to build specs (src grep: one file). Rules added to the head reach no running worker until a caller exists | PARTLY STATED (V3 "integration gap", V2 debt note) | Grep of `src` | Yes: do not count brief-head edits as delivered behaviour |
| A-010 | Prompts rendered earlier are not retroactively changed | `cmd_prompt` returns `kept` for a live launch | STATED (V2 R4, V3 section 5) | `orca_worktree.py:893-905` | No |

## Summary
- Total structural differences: 11
- Total content differences: 28
- Total contradictions: 16
- Total unique contributions: 15
- Shared assumptions listed: 10 (UNSTATED or contradicted and promoted: 8)
- Highest-severity items: X-001 (gate ships vs deferred), X-002 / S-002 (round block built vs deferred), X-005 (V3 adds brief head lines while requiring existing tests unchanged; HEAD golden at `tests/issue_pipeline/test_brief.py:21-30,60` must change), A-001 (carrier reaches only the opt-in `--submit` route), A-007 (all three cut below the seed success criteria)
- Citation spot-check: V1 25 checked, 2 wrong or weak (findings.md:56, test_pr4 coverage); V2 14 checked, 2 wrong (findings.md:27, orca_worktree.py:872-873 is a docstring); V3 14 checked, 0 wrong. All other `file:line` citations (orca_worktree.py, launch-prompt.md, worker-brief.txt, brief.py, WORKER-CONTRACT.md, settle.md, settle.sh, test_brief.py, test_issue_orca_worktree.py, test_closeout_protocol.py, predicates.py, section-04.md) matched the files.
