# Round 2, Variant 1 (opus:architect) rebuttal

Files re-read for this round (HEAD 1148b90fa, read-only): `src/superclaude/core/WORKER-CONTRACT.md:326-366`, `src/superclaude/skills/sc-issue-protocol/refs/claim.md:98-127` and `:149-172` (plus a grep of the whole file), `src/superclaude/cli/issue_pipeline/cli.py:166-244` and its verb list, `src/superclaude/cli/issue_pipeline/handoff.py:48,97,162-165`, `src/superclaude/cli/issue_watch/cycle.py:1005-1034,1091-1122`, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:928-960`, `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:26-49`, `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:27`, repo `CLAUDE.md:95`.

## 0. The two facts I was asked to verify

1. **Can `claim.md` call a `superclaude issue-pipeline` verb, including at level none?** Yes. The claim already calls one: Wave 8 runs `superclaude issue-pipeline handoff-create` (`claim.md:153`) and the Final output reads `superclaude issue-pipeline handoff-show` (`claim.md:184`). Nothing restricts Wave 5 by level: only step 5 (prompt rendering) is gated "for `--pipeline` `worktree` or `full` (not `none`)" (`claim.md:106`). Wave 6 ends a level-none claim after the comments (`claim.md:121`), and Wave 8 "Runs only when `--pipeline` is not `none`" (`claim.md:151`). So a new verb call placed in Wave 5, before step 5, runs at every level, none included. Waves 6 and 8 are the wrong places for a level-none check: Wave 6 posts comments, and Wave 8 never runs at none.
2. **May installed primitives call package CLI verbs?** Yes, and that is the required route. Repo `CLAUDE.md:95`: "Package code (`src/superclaude/cli/`, ...) [is] NOT installed to `~/.claude/`. Do not add new references to them from a primitive; reach package behavior through the `superclaude` CLI." The coordinator contract already does this ("The CLI verbs named here are the `superclaude issue-pipeline` group", `WORKER-CONTRACT.md:328`). A new verb is allowed. Importing the package module from `orca_worktree.py`, or naming `src/superclaude/cli/...` inside `claim.md`, is not.

A third fact changes the level-none part of the debate. **At level none the worker does not run the chain in `next-steps.md`.** The coordinator builds the level-none brief from its own Status table (`WORKER-CONTRACT.md:331`) and reads only the `Stage:` and `Level:` lines of `next-steps.md` (`:330`). The chain in that file is run only by a governed agent (`launch-prompt.md:29,36` both say "steps of `next-steps.md`"), or by a person after a manual none claim ("Open .dev/issues/<N>/next-steps.md ... and run its commands in your own session", `claim.md:187`). So the level-none check matters mostly for the `Stage:` and `Level:` lines, which pick what the coordinator starts.

## 1. Responses to the criticisms of Variant 1

| # | Criticism (by) | Diff | Response |
|---|---|---|---|
| 1 | Check in `cmd_prompt` is skipped on a kept prompt (V2 W1, V3 W3) | X-002, C-003, C-012, U-011 | **Conceded.** `cmd_prompt` returns `kept` before it renders anything (`orca_worktree.py:937-944`). R-C5 and the R-C7 test of "a kept prompt is not re-checked" are withdrawn. |
| 2 | `cmd_prompt` has no `next-steps` input and runs before the hash, so the file can change between the check and `handoff-create` (V2 strength 3, W1) | X-002, C-003 | **Conceded.** `cmd_prompt` takes `--source` and `--out` only (`orca_worktree.py:931-960`). `handoff-create` takes `--next-steps` and records its path and hash (`cli.py:189,225-229`). H2 compares that stored hash with the file on disk (`WORKER-CONTRACT.md:337`). A check inside `handoff-create` therefore covers the exact bytes the coordinator later accepts. |
| 3 | `STAGE_CHAINS` duplicates `chains.md` (V2 W1) | C-011, U-001 | **Countered.** Code needs data and the model needs prose, so two forms exist whichever spec wins. V2's own module must hold the allowed sequences somewhere. Its Round 1 statement now says the table is read "by value in tests" (round1-variant-2.md:30), which is the R-A3 coupling test under another name. The difference is placement only, and I move the table to V2's package module (§3). The duplication is harmless while a test holds the two equal. |
| 4 | R-C6 leaves the failure handling open (V2 W2) | C-013 | **Conceded, and now closed by an existing precedent.** When Wave 7 fails, the claim already writes the handoff with `--outcome failed --reason <code>`, and "a failed or blocked handoff never starts an agent; a person settles it" (`claim.md:159`). H2 reports such a record and starts nothing (`WORKER-CONTRACT.md:337,347`). `reason` accepts any code matching `[a-z][a-z0-9-]{0,63}` (`handoff.py:97,165`). **Second concession:** V1's underscore reasons (`chain_mismatch`) do not match that pattern, so they become `next-steps-chain-mismatch` and so on. |
| 5 | R-T1 sounds unconditional (V3 W4) | C-005, X-001, A-003 | **Conceded.** The continuation runs "only when the idle-prompt probe shows an idle, empty prompt" (`WORKER-CONTRACT.md:364`), and "Never: ... relaunch a dead worker by itself" (`:366`). The corrected sentence is in §3. |
| 6 | V1 limits continuation by level when the real condition is something else (V2 W6, partly) | A-003 | **Partly conceded.** `:364` names no level. V1 limited the continuation to worktree and full only because none was UNVERIFIED. The honest condition is liveness plus an idle, empty prompt, which applies at every level. The merged sentence states that condition and makes no level claim. |
| 7 | Self-found: R-C3 accepts `Level:` values `worktree`, `full`, `full --submit` only | C-012 | **Conceded.** A level-none claim writes `Level: none`, and the coordinator reads that line (`WORKER-CONTRACT.md:330`). The check must accept `none`. |
| 8 | Self-found: V1 §6 says that after a re-arm "at full the agent runs" Implement | C-005 | **Withdrawn as unsupported.** A re-armed claim with an open handoff writes `continue.md` at any governed level (`claim.md:172`). The coordinator sends `/sc:implement` only through that file (`WORKER-CONTRACT.md:365`). What happens at full when the earlier handoff is already settled is not verified (see U-list, item 6). |

Criticisms V1 does not accept:

- **V3's ruling that V3 wins C-003 and X-002.** V3 names three call sites ("Wave 5", "governed rendering", "adoption") but no mechanism. Its "governed rendering" call is `cmd_prompt`, which has the same kept-prompt skip (`orca_worktree.py:937-944`). V3 does not say how a skill script run with `uv run --no-project` (`claim.md:106`) and the package coordinator share one function. Under `CLAUDE.md:95` they can share it only through a `superclaude` verb, which V3 never names. Its coverage list is right. Its mechanism is missing.
- **That a check is needed at governed adoption in addition to `handoff-create`.** Not needed. `handoff-create` checks the bytes it hashes, and H2 refuses any file whose hash changed (`WORKER-CONTRACT.md:337`). Adoption therefore accepts only a file that passed the check. A third call would repeat that check. Adoption needs its own call only at level none, where there is no handoff and no hash (`:330`).

## 2. Updated assessment of the other variants

**Variant 2.** After its concession on X-001 it is the strongest base for C-003 and the weakest on C-005. What survives: the package module location, the `handoff-create` binding (verified, `cli.py:189,225-229`), the root-cause section (U-006), the `already_dispatched` test for a claimed entry at live Status Plan (U-007, pins `cycle.py:1110-1112`), and the A5 risk note (C-014, `WORKER-CONTRACT.md:338`). What does not survive: "covered by fixtures only" for none (V2 itself withdrew this, round1-variant-2.md:42), "start a new claim by hand" (withdrawn, :39), the failure code left to the implementer (C-013), and the Plan clash left UNVERIFIED (C-009). V2's Round 1 claim that "a refusal path already exists" holds only in part. `handoff-create` raises `HandoffError` and prints `refused:<reason>`, but that refusal writes no record (`claim.md:161`), so the coordinator discovers nothing. The visible refusal is a record with `--outcome blocked` (`claim.md:159`), so the claim must decide the outcome before it calls `handoff-create`. That is why the merged design adds a claim-side call.

**Variant 3.** Its coverage view is correct, and its continuation wording is the most accurate (C-005, A-003). Its store and adoption-key facts (U-009, `WORKER-CONTRACT.md:341`) belong in the risk section. It still lacks the mechanism (above), a Full Submit definition (C-004), the stale `commands/issue.md:49` (C-008, V3 conceded) and exact Plan-clash text (C-009, V3 conceded). Its `test_cycle.py` expansion over all six destinations (C-001) is a valid regression pin, but no code changes there, so it is optional scope, not a requirement. V3's best new point in Round 1 is that the Full sentence must not read as waiving command-owned safety stops. That point is satisfied by "runs every step" plus the existing "if a step would do any of these, skip that part and say so" (`launch-prompt.md:36`), and it needs no extra clause.

## 3. One merged design

### X-002 / C-003: the stage-claim check

- **Function.** `check_next_steps(text: str, stage: str, level: str) -> str | None` returns `None` or one closed reason. It is a pure function in a new package module, `src/superclaude/cli/issue_pipeline/stage_steps.py`, beside a data table `STAGE_CHAINS` (moved from V1's R-A2 location to V2's module). `level` is one of `none`, `worktree`, `full`, `full-submit`. `none` and `worktree` share the single-command rows (`claim.md:103`), and `full` and `full-submit` share the chain rows. It checks:
  - the `Stage:` line equals `stage`;
  - the `Level:` line equals the level (`full --submit` maps to `full-submit`, as at H3, `WORKER-CONTRACT.md:338`);
  - the first slash command of each numbered step follows V1's R-C2 sequences, with both spec routes allowed and the closed-form criteria append skipped;
  - `--fix` on `/sc:troubleshoot` exactly at `full` and `full-submit`;
  - the `Plan boundary:` line follows `claim.md:105`.
- **Closed reasons** (hyphen form, valid under `handoff.py:97`): `next-steps-missing`, `next-steps-stage-mismatch`, `next-steps-level-mismatch`, `next-steps-chain-mismatch`, `next-steps-fix-mismatch`, `next-steps-boundary-mismatch`. No reason or output echoes file text.
- **Verb.** `superclaude issue-pipeline steps-check --next-steps <path> --stage <stage> --level <level>` is read-only. It prints `ok`, or `refused:<reason>` with exit 1, following the one-closed-word convention of `complete` (`WORKER-CONTRACT.md:354`).
- **Callers:**
  1. **Claim, Wave 5, new step after step 4, every `--stage` claim at every level, none included.** It runs `steps-check` on `<D>/next-steps.md`. A refusal is a warning, never a STOP, matching `claim.md:161`. At worktree and full, Wave 8 then writes the handoff with `--outcome blocked --reason <the reason>` instead of `ready`. At none it prints `W-NEXT-STEPS-INVALID <reason>` in the Final output. Wave 6 still posts the comments, because the assignment cannot be undone (`claim.md:161`).
  2. **`handoff-create` (backstop, worktree, full and full-submit).** When `--outcome ready` and `--next-steps` are given, `action()` calls `check_next_steps` before `handoff.create` (`cli.py:215-230`) and raises `HandoffError(<reason>)` on failure, so no ready record is ever written over a bad file. Through H2's hash comparison (`WORKER-CONTRACT.md:337`) this also covers governed adoption, and no extra coordinator call is needed.
  3. **Coordinator adoption at level none.** The adopt-from-sources bullet (`WORKER-CONTRACT.md:330`) gains one sentence: before `adopt-create`, run `steps-check` on the claim's `next-steps.md` with the stage and level of its `Stage:` and `Level:` lines. A refusal is reported to the person and starts nothing.
  4. **Manual claim without `--stage`: not checked.** Its chain comes from `/sc:recommend` (`claim.md:102`), so there is no fixed row to compare against.
- **Accepted, documented gaps:**
  - (i) a manual claim without `--stage`;
  - (ii) a re-armed Implement claim with an open handoff, which writes `continue.md` and no handoff (`claim.md:172`) and is guarded instead by the tasklist locator and the closed path pattern (`WORKER-CONTRACT.md:365`);
  - (iii) at level none, a `next-steps.md` edited between the adoption check and `worker-start` (no hash exists at none);
  - (iv) flags other than `--fix` (stated as a shortcut in code);
  - (v) a real file worded differently from the template fails closed (UNVERIFIED sample).
- **Tests.**
  - One passing fixture per stage and level (5 stages x 4 levels, both spec routes).
  - One failing fixture per reason.
  - `handoff-create --outcome ready` refused on a bad file.
  - The claim-side `--outcome blocked` path.
  - The `STAGE_CHAINS` = `chains.md` coupling test (R-A3).
  - V2's `already_dispatched` test at live Status Plan (U-007).
  - `orca_worktree.py` is not changed for this.

### X-001 / C-005: the relaunch sentence for the worker brief

It replaces `worker-brief.txt:27`, and the same meaning goes into `WORKER-CONTRACT.md:331` (last sentence) and design `:66`/`:80`:

> "Relaunch: after the coordinator's move to In review, the watcher starts no new run for this claim except on an approver's move to Implement, which re-arms it (at level none it then starts nothing). A move back to Research, Spec, Plan or Debug starts no new worker: the coordinator sends that stage's command into this session only while this agent is live and its prompt is idle and empty, and a dead agent is not relaunched; a person decides. A move to Ready, Backlog, In progress or Done starts nothing."

Each clause and its source:
- Watcher skips every claimed Status except Implement: `cycle.py:1101-1112`.
- None at Implement ends `implement_level_none`: `cycle.py:1020-1021`.
- Continuation only to an idle, empty prompt: `WORKER-CONTRACT.md:364`.
- No relaunch of a dead worker: `:366`.
- Other Statuses start nothing: `:331`.

It makes no level claim for the continuation and none for what Implement starts at governed levels. The tests `test_brief.py:313-320` and `test_worker_contract.py:3992` move with it (R-T3), plus V2's absence test for the old phrase (U-008).

### C-004: the single Full sentence

> "Full: the agent runs every step of `next-steps.md` through the last one, including `/sc:implement` when the chain reaches it, ignores the `Plan boundary` line, and leaves every change unstaged in the worktree, with no commit, push or pull request; Full Submit adds the regression gate, one commit, a push of the feature branch and `/sc:pr-submit --monitor 3`, and the coordinator refuses it until the owner approves amendment A5."

It matches the code-assembled block (`launch-prompt.md:36`) and the submit block (`:41-49`), and it carries V2's A5 limit (`WORKER-CONTRACT.md:338`). It goes, word for word, into the six places of R-D1, with R-D3 (design `:19` loses "one local commit") and R-D4 (`commands/issue.md:49`).

## 4. Points still unresolved after this rebuttal

1. **A-001 / C-001.** Whether the owner keeps the issue 891 behavior (chains at full, Implement-only re-arm) is the owner's answer to (a), not the debate's. Also open: whether V3's six-destination `test_cycle.py` expansion is required or optional, since no watcher code changes.
2. **C-002.** The owner's answer to (b). All three variants agree on B1. Only the zero, one and many tasklist tests (U-010) are in question.
3. **A-003.** Whether a level-none worker is still live after `worker_done` remains UNVERIFIED. The merged sentence avoids the claim, but the coordinator's run note for none issues (`WORKER-CONTRACT.md:361`) was not checked.
4. **X-002 residual.** Should `handoff-create --outcome ready` also refuse when `--next-steps` is absent? This is safer, but the effect on existing handoff tests was not checked. Until it is, the backstop runs only when the flag is given.
5. **X-002 residual.** V3 may still argue for a check at governed adoption. My position is that the H2 hash makes it redundant (§1), and V3 should answer that point directly.
6. **C-005-adjacent (new).** What a re-armed Implement claim starts at full when the earlier handoff is already `settled`. `claim.md:172` covers only an open handoff, and the adoption key is issue plus stage (`WORKER-CONTRACT.md:341`), so a new `implement` handoff may adopt where a `plan` one did not. This is not verified, and it is why the brief sentence makes no claim about it.
7. **C-009.** Is V1's exact R-W1 text for the Worktree-with-Plan clash accepted? `launch-prompt.md:31` (generic wait) and `:33` (plan "no wait") still conflict. V3 proposed removing the wait without text, and V2 left it UNVERIFIED. Neither has rejected R-W1.
8. **C-010.** Is the six-file identical-sentence test (R-D5 / V2 D3) accepted despite its brittleness? V3 preferred matrix pins.
9. **C-014.** Should V3's operational limits (10 candidates, 50 launches a day, non-atomic completion) go into the spec's risk section? I support including them as risks with no requirement attached.
10. **Stated assumption (not promoted).** No real `--stage` claim's `next-steps.md` was read. The passing fixtures must be built from one real claim per stage before merge, or the check may refuse real files.
