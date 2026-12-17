# Round 2, Variant 2 (sonnet:analyzer) rebuttal

Files re-read this round (read-only, HEAD 1148b90fa). Every code fact below was read in this round:
`src/superclaude/core/WORKER-CONTRACT.md:324-366`; `src/superclaude/skills/sc-issue-protocol/refs/claim.md:95-189`; `src/superclaude/cli/issue_pipeline/cli.py:40-50,150-163,166-258`; `src/superclaude/cli/issue_pipeline/handoff.py:40-65,97,155-210,392-443`; `src/superclaude/cli/issue_watch/cycle.py:1016-1062,1091-1121`; `src/superclaude/cli/issue_watch/predicates.py:340-355`; `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`; `src/superclaude/cli/issue_pipeline/brief.py:46-49`; `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:24-49`; `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md:6`; `tests/issue_pipeline/test_brief.py:21-30,313-348,476-492`; `tests/skills/test_issue_protocol.py:398-417,1024-1054`; `tests/skills/test_launch_prompt_handoff.py:233-251`; `tests/skills/test_issue_orca_worktree.py:1177-1189`; grep of `SKILL.md:17`, `commands/issue.md:16`, `tests/skills/test_worker_contract.py:3992`.

## 1. Responses to the criticisms of Variant 2

| # | Criticism | Diff | Response |
|---|---|---|---|
| 1 | "Start a new claim by hand" is wrong (V1 W1, V3 W1) | C-005, X-001 | **Conceded again, with one more fact.** `WORKER-CONTRACT.md:364` continues a person's move to Research, Spec, Plan or Debug in the live session. A hand claim also fails at governed levels: the adoption row is keyed by issue and stage and nothing retires it (`:341`). It gets `already-started` and starts nothing. So my sentence was wrong twice. |
| 2 | Level none has no runtime check, "fixtures only" (V1 W2, V3 W2) | C-012, X-002 | **Conceded.** `handoff-create` never runs at none (`claim.md:151`). V1 R2 adds a fact I accept: at none the worker does not run the chain in `next-steps.md`. The brief rows carry fixed `Command:` lines (`worker-brief.txt:35-45`), and the coordinator reads only the `Stage:` and `Level:` lines (`WORKER-CONTRACT.md:330-331`). So at none a check protects the header lines and a person's hand run (`claim.md:187`). Section 2(c) turns that into a scope limit. |
| 3 | Failure code left to the implementer (V1 W2, V3 W5) | C-013, U-004 | **Conceded.** Closed reasons are accepted. The hyphen form is valid: `_CODE = [a-z][a-z0-9-]{0,63}` (`handoff.py:97`) and `reason` is checked against it (`handoff.py:165`). |
| 4 | Plan clash left UNVERIFIED (V1 W3) | C-009 | **Verified now, concession.** `launch-prompt.md:31` says "print its path and the words `Waiting for approval`, then wait". `:33` says the stage `plan` writes `result.md` "before you print any wait line" and also "has no wait for implementation approval beyond that written result". The two sentences conflict. A fix is required. I have not seen R-W1's text (it is in `variant-1-opus-architect.md`, not in the round files), so I take no position on its wording. |
| 5 | Runtime parse of `chains.md` couples code to prose (V1 W4, strength 1) | C-011, U-001 | **Conceded.** Code holds the table as data. A test holds it equal to `chains.md`. My Round 1 text already said "by value in tests"; the data belongs in the package module (`src/superclaude/cli/issue_pipeline/stage_steps.py`). |
| 6 | "A refusal path already exists" is overstated (V1 R2 §2) | C-013 | **Correct, and it matters.** `_run_record` prints `refused:<reason>` and exits (`cli.py:40-50`) before `handoff.create` runs, so a `HandoffError` writes no record. The coordinator sees nothing. See 2(a): this is also an advantage. |
| 7 | V2 lacked a Plan fix and a Full Submit definition | C-004, C-009 | Conceded on the Plan fix. Full Submit is defined in the merged sentence (2(e) amends it). |

Criticisms I keep rejecting: none. What survives from Variant 2 is the package location, binding to the bytes `handoff-create` hashes (`cli.py:225-258`, H2 at `WORKER-CONTRACT.md:337`), U-006, U-007 and the A5 risk note (C-014, `:338`).

## 2. Tests of Variant 1's merged design (round2-variant-1.md section 3)

### (a) Wave 5 `steps-check`, and "a refusal makes Wave 8 write `--outcome blocked`"

What holds:
- A verb call in Wave 5 runs at every level. Only step 5 (prompt render) is gated by level (`claim.md:106`). `claim.md:153` already calls `superclaude issue-pipeline`.
- `blocked` is accepted by `handoff-create`. `OUTCOMES = ("ready","blocked","failed")` (`handoff.py:48`). A non-ready outcome needs only a `reason` (`handoff.py:165`). Path and branch are optional when not ready (`handoff.py:172-176`). Inputs are optional when not ready (`cli.py:150-155`).
- The coordinator treats it as designed. H2: "an `outcome` of `failed` or `blocked` is reported to the person and nothing starts" (`WORKER-CONTRACT.md:337`; again `:347`). `claim.md:159` already says "A failed or blocked handoff never starts an agent".

What fails or is missing:
1. **A blocked record blocks the re-run.** `handoff.create` returns `blocked`/`handoff-open` when any record of the issue is not `settled` (`handoff.py:434-435`). A new claim gets a new `claim_started_at`, so a new `handoff_id` (`handoff.py:113-118`), and hits that rule. Only a person's `handoff-mark --to settled` closes it (`WORKER-CONTRACT.md:337`). So a model typo in `next-steps.md` would need a person's action before any retry. The backstop path (refusal, no record) does not have this cost. The design must say which of the two a Wave 5 refusal takes.
2. **Wave 7 would still run** and make a worktree with no agent, with the bad file copied into it (`claim.md:129-133`). `claim.md:159` is the existing no-worktree failure form (`--worktree-status none`, no `--path`, `--branch`, `--match-key`). Reuse it.
3. **Final output prints the wrong text.** The `written` bullet prints "the coordinator starts the agent" (`claim.md:183`). The only non-ready case with a special rule is `outcome failed` (`claim.md:186`). A `blocked` outcome has status `written` too, so it would print a false line.
4. **`W-NEXT-STEPS-INVALID` is a new warning code at none.** Warnings print with a code, detail and a remedy line (`claim.md:188`). The code needs a remedy row and a test that it is printed for none.

### (b) The hyphen reasons
Accepted. All six (`next-steps-missing`, `next-steps-stage-mismatch`, `next-steps-level-mismatch`, `next-steps-chain-mismatch`, `next-steps-fix-mismatch`, `next-steps-boundary-mismatch`) fit `_CODE` (longest is 28 characters). They are free text in `reason`, not members of `ERROR_CODES` (`handoff.py:51-62`), which is a different field (`error_code`). No enum change is needed.

### (c) What a level-none worker reads
Confirmed with one limit. The coordinator reads `Stage:` and `Level:` from `next-steps.md` (`WORKER-CONTRACT.md:330`). It builds the brief from its own Status table (`:331`) with fixed commands (`worker-brief.txt:35-45`). So chain, `--fix` and `Plan boundary` mistakes at none affect only a person who runs the file by hand. Nothing in the contract compares the `Stage:` line with the live Status at none. That comparison, and the `Level:` read, are the part worth a check.

**New defect in V1's backstop.** `handoff-create` declares `--stage` with `default="plan"` (`cli.py:55`). The backstop cannot tell an omitted `--stage` (manual claim) from an explicit `plan`. Calling `check_next_steps` whenever `--outcome ready` and `--next-steps` are given would reject a manual claim's recommended chain against the plan row. `next-steps.md` carries the `Stage:` line "Only with --stage" (`templates/next-steps.md:6`). The gate must be explicit, not inferred.

### (d) The per-Status relaunch sentence, clause by clause

V1's text, taken in order:
1. "the watcher starts no new run for this claim except on an approver's move to Implement, which re-arms it" is **partly true**. Any live Status except Implement ends `already_dispatched` (`cycle.py:1101-1112`). A re-arm needs two more things the sentence omits: the last seen Status must be an allowed source (`predicates.py:349-355`) and the coordinator's own advance marker must not be the newer move (`cycle.py:1040-1045`).
2. "(at level none it then starts nothing)" is **false as written**. At none `_implement_gate` raises `implement_level_none` (`cycle.py:1020-1021`) at line 1113, before `_rearm` is called at line 1114. At none nothing is re-armed.
3. "A move back to Research, Spec, Plan or Debug starts no new worker: the coordinator sends that stage's command into this session only while this agent is live and its prompt is idle and empty, and a dead agent is not relaunched; a person decides" is **true** (`WORKER-CONTRACT.md:364`: send "only when the idle-prompt probe shows an idle, empty prompt"; `:366`: "relaunch a dead worker by itself" is a Never). It is a fact about the coordinator at every level because `:364` names none.
4. "A move to Ready, Backlog, In progress or Done starts nothing" is **true** for the watcher (same skip) and for the coordinator (`:331`, `:364-365` name only the other Statuses).

Whether a re-armed Implement starts an agent at a governed level with a settled earlier handoff is not verified (`claim.md:172` covers only an open handoff; `WORKER-CONTRACT.md:341`). The sentence must not claim it.

Test fit (`test_brief.py`):
- One line starting `Relaunch:` is required (`:315-316`). The sentence is one line. `brief.py:46-49` skips only `#` lines and bracket headers, so no line shape rule blocks it.
- `In review` must be in the line (`:317`). It must come before the first `Command:` (`:318-320`) and before `Launch marker:` and after `Secrets:` (`:476-492`). The `[head]` placement of `worker-brief.txt:27` keeps all three.
- **Two assertions fail on purpose and must move:** `"move the Status back" in relaunch[0]` (`test_brief.py:317`), the `HEAD` constant (`:30`), and `"needs the owner to move the Status back to an allowed value" in duties` (`tests/skills/test_worker_contract.py:3992`). The Relaunch line is not in the six fixed lines compared with the contract template (`test_brief.py:333-343`), so section 5 of the contract needs no change.

### (e) The single Full sentence against pinned tests
Two conflicts:
1. **`launch-prompt.md:36` cannot carry it.** V1 R-D1 lists `launch-prompt.md:36` among the six places (`variant-1-opus-architect.md:77`). `test_st8_pr_tokens_live_only_in_the_submit_block_and_the_worktree_prohibition` requires `--monitor` only in the `submit` block and `/sc:pr-submit`, `git push`, `git commit` only in `worktree` and `submit` (`test_issue_protocol.py:405-413`). The sentence contains `/sc:pr-submit --monitor 3`. The `full` block (`launch-prompt.md:36`) already states Full for the agent; the existing tests pin it (`test_issue_orca_worktree.py:1177-1189`, `test_launch_prompt_handoff.py:233-251`: "Level: full." must stay first).
2. **`SKILL.md:17` and `commands/issue.md:16` carry a pinned phrase.** `test_issue_protocol.py:1026` requires the literal "`full` also implements without a commit or a push" in `SKILL.md`. Replacing that clause with "Full: the agent runs every step..." breaks it. `test_issue_protocol.py:1034-1039` also pins `claim.md`'s `written` bullet ("waits for a person" only in the worktree part, "stops after implementation" in the full part).

A third issue, not a test: "the coordinator refuses it until the owner approves amendment A5" ties five identical copies to a state (`WORKER-CONTRACT.md:338`) that changes when A5 is approved. The identical-sentence test would then fail in five places or the copies would drift.

## 3. Disposition of the merged design

### Accept
- A1. Pure function and data table in `src/superclaude/cli/issue_pipeline/stage_steps.py`, with the table held equal to `chains.md` by a test.
- A2. The six hyphen reasons, never echoing file text.
- A3. Verb `superclaude issue-pipeline steps-check`, read-only, `ok` or `refused:<reason>` (the `_run_record` form, `cli.py:40-50`).
- A4. Wave 5 call after step 4 (the check needs the `Plan boundary` line), every `--stage` claim, at every level.
- A5. The `handoff-create` backstop at governed levels.
- A6. No separate check at governed adoption (the H2 hash covers it, `WORKER-CONTRACT.md:337`).
- A7. Gaps (i) to (v) stay documented. U-007 `already_dispatched` test at live Plan (`cycle.py:1110-1112`). The A5 risk note. V3's limits as risks only.

### Amend
**M1. Refusal handling at governed levels (replaces "Wave 8 then writes `--outcome blocked`").** In Wave 5 after step 4:

> "Run `superclaude issue-pipeline steps-check --next-steps <D>/next-steps.md --stage <stage> --level <L>`. On `refused:<reason>`, rewrite `<D>/next-steps.md` once from `templates/next-steps.md` and run the check again. A second refusal is a warning, never a STOP: skip Wave 7, write the handoff in Wave 8 with `--outcome blocked --reason <reason> --worktree-status none` and without `--path`, `--branch`, `--match-key` and the three input flags (the form of the failed branch), and print `W-NEXT-STEPS-INVALID <reason>` in the Final output."

Final output gains a bullet: "A handoff written with `outcome` `blocked`: print no `Level:` line and not the `written` text; print the reason and 'a person settles it with `handoff-mark --to settled`'." Add the remedy row for `W-NEXT-STEPS-INVALID`. Reason: a blocked record holds the issue until a person settles it (`handoff.py:434-435`), so a one-off typo gets one repair first.

**M2. Backstop gate.** Wave 8 passes a new flag `--check-steps` only for a claim that has `--stage`. `handoff-create` runs `check_next_steps` only when the flag is given, before `handoff.create`, and raises `HandoffError("<reason>")`. Without the flag it behaves as today. This closes the `--stage default="plan"` defect (`cli.py:55`) and removes V1's open point 4 (no change when `--next-steps` is absent).

**M3. Level none.** The adoption sentence added to `WORKER-CONTRACT.md:330` reads: "Before `adopt-create`, run `steps-check --level none` on the claim's `next-steps.md`. A refusal with `next-steps-missing`, `next-steps-stage-mismatch` or `next-steps-level-mismatch` starts nothing and is reported to the person; any other refusal is reported and does not stop the start, because the level-none brief does not run that file's chain." In Wave 5 at none the same reasons print `W-NEXT-STEPS-INVALID <reason>`.

**M4. The relaunch line (replaces V1's text in `worker-brief.txt:27`, contract `:331` last sentence, design `:66`/`:80`):**

> `Relaunch: In review fails the project check, so after the coordinator's move to In review the watcher starts nothing for this claim, except that an approver's move to Implement from a Status the watcher saw re-arms it (at level none the watcher skips it and nothing is re-armed); a person's move back to Research, Spec, Plan or Debug starts no new worker, and the coordinator sends that stage's command into this session only while this agent is live and its prompt is idle and empty (a dead agent is not relaunched; a person decides); a move to Ready, Backlog, In progress or Done starts nothing.`

It is one line, begins `Relaunch:`, contains `In review`, and sits before the first `Command:`. Tests to move: `test_brief.py:30` (the `HEAD` copy) and `:317`, with a replacement assertion for "dead agent is not relaunched" and absence of "move the Status back"; `test_worker_contract.py:3992`.

**M5. The Full sentence, lower-case level words, in the form the pinned files already use.** For `SKILL.md:17`, `commands/issue.md:16`, `chains.md` "Stage chains by level", `claim.md` Wave 5 step 3 and design `:19`/`:170`:

> "`full` also implements without a commit or a push: it runs every step of `next-steps.md` through the last one, including `/sc:implement` when the chain reaches it, ignores the `Plan boundary` line and leaves every change unstaged; `full` with `--submit` also commits, pushes a feature branch and opens a PR through `/sc:pr-submit --monitor 3`."

It contains the pinned clause (`test_issue_protocol.py:1026`). The A5 refusal stays only where it is stated now (`claim.md:183`, `WORKER-CONTRACT.md:338`). `launch-prompt.md:36` is left unchanged and out of the identical-sentence test (R-D5 shrinks to five files, plus "one local commit" absent from design `:19`).

### Reject
- **J1.** The Full sentence added to `launch-prompt.md:36`. It fails `test_issue_protocol.py:405-413` (evidence 2(e)).
- **J2.** The A5 clause inside the identical sentence. It would age and break five copies together (2(e)).
- **J3.** "Wave 8 writes blocked" as stated, without the repair, the Wave 7 skip and the Final-output change (2(a)).
- **J4.** "which re-arms it (at level none it then starts nothing)" (`cycle.py:1020-1021` runs before `:1114`).
- **J5.** V1's claim that a backstop runs "when `--outcome ready` and `--next-steps` are given" (`cli.py:55`).

## 4. Points still unresolved
1. **A-001 / C-001.** Owner decision on (a). The `test_cycle.py` six-destination expansion is optional because no watcher code changes (agreed by V1 R2).
2. **C-002.** Owner decision on (b); only the zero/one/many tasklist tests (U-010) are open.
3. **A-003.** Whether a level-none agent is still alive after `worker_done` is unverified. M4 states the condition and no more.
4. **C-005-adjacent.** What a re-armed Implement starts at a governed level when the earlier handoff is `settled`. `claim.md:172` and `WORKER-CONTRACT.md:341` do not settle it. M4 makes no claim.
5. **X-002.** Whether M1's one repair is acceptable or the owner prefers a blocked record at once. This costs a person's `handoff-mark --to settled` on every claim typo (`handoff.py:434-435`).
6. **X-002 / C-012.** M3's split of refusing reasons at none is a judgment for the owner: it lets a start go on when the chain is wrong but the header is right.
7. **C-009.** The conflict is real (`launch-prompt.md:31` against `:33`). V1's R-W1 text has not been tested against `test_issue_orca_worktree.py:1177-1189`, `test_launch_prompt_handoff.py:233-251` or `test_issue_protocol.py:405-417`. No variant has shown it passes.
8. **C-010.** Whether the identical-sentence test (five files, M5) is worth its brittleness; V3 preferred matrix pins.
9. **C-014.** Whether V3's operational limits go into the risk section; I support yes, with no requirement.
10. **Stated assumption.** No real `--stage` claim's `next-steps.md` was read. Passing fixtures must come from one real claim per stage before merge, or the check may refuse real files.
11. **New.** A `blocked` handoff that nobody settles is reported again at each wake (`WORKER-CONTRACT.md:335-337`, H1 discovers every unsettled handoff). Whether the report repeats is not stated; it is the same behavior as for `failed`.
