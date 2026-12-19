# C9 (issue 790) requirements spec, variant 2: refactorer (minimal-risk cut)

Persona: refactorer. Bias: no new machinery, smallest reversible diff, retire debt rather than add a third prompt path.
Paths below are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-790`. "UNVERIFIED" marks anything not read in this session.

## 1. Decisions at a glance

Cited short names: `findings.md` = `.dev/issuecleanup/b/3/790/findings.md`; `seed-brief.md` and `codebase-context.md` = files under `.dev/brainstorms/20261201-c9-handoff-prompt-template/` (the latter in `enrichment/`).

| Open question | Decision | Why (refactorer view) |
|---|---|---|
| Carrier | The `launch-prompt.md` blocks: secrets sentence in `common`, Fixes/Refs sentence in `submit` step 4. No new template, no new builder. | `submit` is the only text that tells an agent to write PR text (`launch-prompt.md:36-42`). `worker-brief.txt` cannot reach a PR (`worker-brief.txt:16`) and is pinned character-for-character (`tests/issue_pipeline/test_brief.py:123-133`). A third template would add a third prompt path. |
| Nine sections or cut | Cut. Do not adopt the 655 nine-section order. Pin the existing block order instead. | Round 2 marks the order IN CONFLICT with the owner-accepted brief layout (`findings.md:10`) and recommends dropping it (`findings.md:56`). Orca task-spec field names are UNVERIFIED (`seed-brief.md:34`). |
| How the coordinator reaches the builder | No new verb. C9 touches only the path that is already reached: `orca_worktree.py prompt` -> `cmd_prompt` -> `render_prompt` (`orca_worktree.py:892-914`, `:853-889`). `brief.build` stays as is; its missing production caller is filed as debt, not fixed here. | `brief.build` has 17 callers, all tests (`codebase-context.md:14`). Wiring it is a design change that belongs to #799 / #733. |
| Where the Fixes audit lives | Nowhere in C9. Deferred with a stated reason (AU1-AU8 unbuilt, `findings.md:16`). C9 only pins what closeout already does. | A post-merge audit is a new reader of PR bodies; closeout today reads `Fixes` as data only (`sc-closeout-protocol/SKILL.md:24`). Building it here widens a "simple, S" item to "complex, L" (`findings.md:58`). |
| Round block (S04-F24) | Defer to #799 and the owner's OD-2 choice. Design recorded in section 6 so #799 does not restart. | `findings.md:13`: the block waits for a person's re-approval; `HANDBACK_MAX` 3 is "not measured". |
| Gate field (S02-F27) | Defer to #792 (field) and #733 (implement worker). No gate sentence ships in C9. | `submit` runs after the work; level-none rows stop before `/sc:implement` (`findings.md:14`). A sentence with no field to report into is a promise nothing checks. |
| Ships in C9 | Fixes/Refs sentence, no-secrets sentence, block-order pin, golden tests, `already_closed` pin. | Matches the round 2 cut (`findings.md:56`). |

## 2. Facts relied on (file:line)

1. `render_prompt` keeps `common`, the level block, `submit` (only when `--submit`), the stage block and `result`, in that order, and replaces only `<N>` and `<R>` (`orca_worktree.py:882-889`). `<R>` is validated as `owner/repo` by the argument parser (`orca_worktree.py:872-873`). So a fixed sentence with `<R>#<N>` adds no free text, which keeps the SEC-16 position.
2. The `submit` block steps 1-4 end at `/sc:pr-submit --monitor 3 --head <branch> --title "..." --body "..."` and say "Never merge" (`launch-prompt.md:36-42`). It has no Fixes, Refs, secrets or gate sentence (`findings.md:11`; I read the block, none present).
3. The `common` block carries "Never merge anything, and never push to `master` or `main`" and the coordinator-only-writes rule (`launch-prompt.md:13-22`). It applies at every level, so it is the right home for a secrets sentence.
4. The template header says code, not the model, assembles the file (`launch-prompt.md:9-10`), so a sentence in a block cannot be paraphrased away.
5. `worker-brief.txt` is built by `brief.build` from closed slots; `brief.py:1-10` states no issue text can reach it. Every row says `Outward actions: none` (`worker-brief.txt:16`). Five head lines are pinned equal to WORKER-CONTRACT section 5 (`test_brief.py:252-276`; contract template at `WORKER-CONTRACT.md:341-350`).
6. Closed `how` tokens for the issue item already include `already_closed` (`sc-closeout-protocol/refs/settle.md:28`); the hand-back sentence exists (`settle.md:62-66`); SKILL says `Fixes`, `Closes`, `Refs` "are read as data and decide nothing" (`SKILL.md:24`, `:112`).
7. Tests that touch `render_prompt` or `block:submit`, by a name search: `tests/skills/test_issue_orca_worktree.py`, `tests/skills/test_issue_protocol.py`, `tests/commands/test_issue_command.py`, `tests/skills/test_worker_contract.py`, `tests/hooks/test_launch_level_observations.py`, `tests/issue_watch/test_crash_injection.py`. UNVERIFIED which of them pins the `submit` text; I did not open them. The correction to `codebase-context.md:10` ("no test found") is: files exist, content unread.
8. SEC-16 and the `verify-sync` rule: edit `src/superclaude/` only, then `make sync-dev` and `make verify-sync` (project CLAUDE.md, "Component Sync").

## 3. Scope table

| Item | Status | Reason |
|---|---|---|
| Fixes/Refs sentence in `submit` step 4 (S04-F28) | IN | The only unprotected path: a `--submit` run can write `Fixes` on a partial PR today (`findings.md:43`). |
| No-secrets sentence in `common` (S04-F26) | IN | Low cost, no dependency (S04-F26 concerns: "none; low cost"). One place only, so C21 (#802) can later own the wording. |
| Pin the rendered block order (replaces the nine-section pin) | IN | Gives the issue's "section order" check without a new layout. |
| Golden tests for Fixes/Refs, secrets, order, no-slot-leak | IN | Issue done-when; C9 keeps its own tests (`findings.md:27`). |
| "No script checks the Fixes/Refs choice" statement | IN | S07-F25 asks for it (`findings.md:56` item 5). Lives in the sentence itself. |
| Closeout `already_closed` | IN, pin only | Already built (`settle.md:28`); add one test so it cannot regress. No code change. |
| Nine-section template and builder module | OUT | Conflicts with R38 layout (`findings.md:10`); needs an owner ruling (section 10). |
| Orca task-spec fields (target, change, constraints, ownership, acceptance) | OUT | Names UNVERIFIED (`seed-brief.md:34`). |
| New `brief.build` verb or production caller | OUT | Debt note only (section 9). |
| Hand-back round block (S04-F24) | DEFERRED to #799 | Waits for OD-2 re-approval and an unmeasured cap (`findings.md:13`). |
| Regression-gate sentence and `worker_done` field (S02-F27) | DEFERRED to #792, #733 | Field is C11; no implement worker yet (`findings.md:14`). |
| Post-merge `Fixes` audit (S10-F53) | DEFERRED, unowned | AU1-AU8 not built (`findings.md:16`). Needs an owner decision on a home (section 7). |
| Handoff-secret scanning | OUT | FR-37 scans only `report-entry` and `escalate`; scanning handoffs is C21's call (`findings.md:15`). |

## 4. Template text (exact sentences)

Two insertions in `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, no other line changes.

**A. `common` block, new paragraph after the line "Never merge anything, and never push to `master` or `main`." (`launch-prompt.md:20`):**

```text
Never print, write into a file, commit, or put in a pull request or comment any secret: a token, password, private key, credential, or the value of an environment variable that holds one. If a command prints one by mistake, do not copy it anywhere.
```

I left out "report it in your result" on purpose: the `result` block fixes the file to exactly three lines and nothing else (`launch-prompt.md:69`), so such a clause would contradict it.

**B. `submit` block, new paragraph after step 4 (`launch-prompt.md:42`):**

```text
In the `--body`, name the issue on one line: `Fixes <R>#<N>` only when this pull request delivers every item of the issue, or `Refs <R>#<N>` when any item is left for a later pull request. When in doubt, write `Refs`. GitHub closes the issue at merge on a `Fixes` line, and no script checks which word you chose; the choice is yours.
```

Rendered, `<R>#<N>` becomes `owner/repo#790` through the existing two replacements (`orca_worktree.py:889`). Only a `--submit` run carries B, because `submit` is dropped otherwise (`orca_worktree.py:883`).

**No regression-gate sentence ships** (deferred, section 3). If the owner rules the gate must ship, the minimal form is a #792-owned line; I do not draft it because its report target (`worker_done` field) does not exist yet (`findings.md:14`).

## 5. Nine-section question

**Decision: do not keep the nine sections in C9.** What is pinned instead is the order the code already produces: `common`, level block (`worktree` or `full`), `submit` (optional), stage block, `result` (`orca_worktree.py:882-884`). That is five fixed slots, not nine, and pinning it costs one test.

Mapping, so the owner can see nothing from 655 is silently lost:

| 655 section | Where it lives today | Gap |
|---|---|---|
| (1) issue link, repo, worktree, base branch | `common` ("Read `.dev/issues/<N>/...`"), `<R>`, `<N>` | base branch not stated (UNVERIFIED need) |
| (2) goal, (3) plan sections | files `issue-summary.md`, `next-steps.md` read by the agent (`launch-prompt.md:14`) | plan text stays in files by SEC-16 (S04-F23 CONFLICT, `section-04.md:222-228`) |
| (4) Orca task-spec fields | none | names UNVERIFIED |
| (5) do-not-touch and safety | `common`, level blocks | secrets line added by C9 |
| (6) command chain | stage blocks | Fixes/Refs line added by C9 |
| (7) never merge, never force-push | `common` and `submit` ("Never merge") | "never force-push" absent from the prompt (UNVERIFIED if a hook covers it); not added, because S04-F30 is COVERED by SEC-22 (`section-04.md:287-293`) |
| (8) reporting duties | `result` block | gate field deferred |
| (9) stop condition | level blocks (`Waiting for approval`) | "reviewers finished" is a coordinator duty (S04-F29 CONFLICT, `section-04.md:279-285`) |

**If the owner overrules** and wants the nine headings, the exact list and order from 655 is: 1 Issue link, repo, worktree, base branch; 2 Goal; 3 Plan sections; 4 Orca task-spec fields; 5 Do-not-touch and safety; 6 Command chain; 7 Never merge, never force-push; 8 Reporting duties; 9 Stop condition (`seed-brief.md:26`). That path is a replacement of the owner-accepted layout plus a new builder, so it must be a separate issue sized L, not folded into C9.

## 6. Round-block design (deferred, specified now)

Not built in C9. Recorded so #799 starts from a safe shape (all of it a proposal, UNVERIFIED against #799's text).

- **Carrier:** a new optional block `round` in `launch-prompt.md`, kept by `render_prompt` only when a round argument is passed, placed after `common` and before the level block. The existing selection list is the one place to extend (`orca_worktree.py:882-884`), so there is no second renderer.
- **Inputs:** `round` (int), `prior_prs` (list of int), `remaining_file` (a path the code builds, never typed text). All three come from the coordinator's own state after closeout's `issue.handback: remaining` (`SKILL.md:67`).
- **Validation (SEC-16):** every PR number passes `valid_issue_number`, the check `brief.py` already uses (`brief.py:17`, `:62`); `round` must be an int in 2..4 (cap UNVERIFIED, "not measured" per `findings.md:13`); `prior_prs` must be non-empty and equal `round - 1` in length. Any failure raises `ValueError`, the same closed-refusal style as `render_prompt` (`orca_worktree.py:875-887`). Round 1 passes no argument and renders no block.
- **Remaining items by file, never quoted:** the block names `remaining_file` and says to read it. The file's text stays data in a file, as S04-F23 requires (`section-04.md:222-228`).
- **Proposed text (draft):** `Round <K> of at most 4. Earlier pull requests: #<A>, #<B>. The items still open are in <remaining_file>; deliver only those items, and use Refs unless this pull request closes the last of them.`
- **Gate on use:** the coordinator never renders it before a person re-approves the second round (`waiting_reapproval`, `section-04.md:239`).
- **Keep out of `worker-brief.txt`:** its characters-only test would break (`test_brief.py:123-133`).

## 7. Closeout and audit changes

**Closeout: no code change.** `already_closed` is a closed `how` token for the issue and the entry (`settle.md:28`); the hand-back sentence exists (`settle.md:64-66`); `SKILL.md` already forbids deciding done from `Fixes`, `Closes`, `Refs` (`SKILL.md:112`). The only C9 work is a pin test (section 8, T9), because the issue's accuracy check wrongly said it was missing (`seed-brief.md:20`).

**Audit: deferred, with an owner-visible reason.** AU1-AU8 are "NOT BUILT" (`findings.md:16`); no open item owns S10-F53 (round 1's pointer to #797 was wrong, `findings.md:56` item 3). C9 must say so in the issue so the line is not dropped silently. Three homes exist; I recommend none now:

| Home | For | Against |
|---|---|---|
| Closeout step | Runs after merge, already reads the PR | Closeout acts after GitHub has closed the issue; it cannot prevent, only flag. Adds a reader of PR bodies to a script that today reads them as data. |
| Sweep | Read-only by design | Not tied to a PR event; UNVERIFIED that it reads PR bodies. |
| New check at `/sc:pr-submit` | Acts before merge, the only point that can stop a wrong close | Different skill, different owner, larger change. |

The prevention that C9 ships (sentence B) is the cheap half; the audit is the detection half. Ship prevention now, decide detection later.

**One wording rule:** no skill or doc may claim a script verifies the Fixes/Refs choice. The sentence itself says none does.

## 8. Golden tests

Home: one new file `tests/skills/test_launch_prompt_c9.py`, so no existing test is edited (I did not read the six files in fact 7). How it imports `render_prompt` from `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` is UNVERIFIED; copy the import style of `tests/skills/test_issue_orca_worktree.py`. Run with `uv run pytest tests/skills/test_launch_prompt_c9.py -v`.

| # | Test name | Asserts |
|---|---|---|
| T1 | `test_submit_block_carries_the_fixes_refs_sentence_word_for_word` | The template's `submit` block contains sentence B exactly as in section 4. |
| T2 | `test_part_done_default_is_refs` | The rendered `--submit` prompt for issue 790 and repo `owner/repo` contains `Refs owner/repo#790` and the words "When in doubt, write `Refs`". |
| T3 | `test_full_scope_names_fixes_with_condition` | The same render contains `Fixes owner/repo#790` immediately followed by the condition "only when this pull request delivers every item of the issue". (A render cannot choose; this pins that Fixes is conditional, and that `Fixes` never appears without the `only when` clause.) |
| T4 | `test_prompt_without_submit_has_no_fixes_line` | `render_prompt(..., submit=False)` has no `Fixes` and no `Refs`. |
| T5 | `test_no_script_checks_statement_present` | The B sentence contains "no script checks which word you chose". |
| T6 | `test_secrets_sentence_in_every_level_and_stage` | For levels `worktree`, `full`, with and without `submit`, and every stage in `STAGES` (`orca_worktree.py:844`), the render contains the A sentence exactly once. |
| T7 | `test_block_order_is_pinned` | Block names in the template, in file order, are `common, worktree, full, submit, research, spec, plan, planfull, implementworktree, implementfull, debugworktree, debugfull, result`; a `--submit --stage plan` render shows `common`, level, `submit`, stage, `result` text in that order (index of first sentence of each block strictly increasing). |
| T8 | `test_only_n_and_r_slots_remain_filled` | After render with `<N>`=790 and `<R>`=`owner/repo`, no `<N>` or `<R>` remains; the template's angle-slot set outside code spans is unchanged (guards SEC-16: no new free-text slot). |
| T9 | `test_closeout_keeps_already_closed_and_fixes_as_data` | `refs/settle.md` closed `how` line lists `already_closed` for issue and entry; `SKILL.md` Will Not Do holds the `Fixes`, `Closes` or `Refs` rule. File-text test, like `test_brief.py:252-276`. |
| T10 | `test_worker_brief_is_unchanged_by_c9` | `brief.build(452, "plan")` contains neither `Fixes` nor `Refs` nor `secret`; existing `test_brief.py` still passes unedited (run, do not rewrite). |
| T11 | `test_result_block_still_three_lines` | The `result` block fence still holds exactly the three lines `outcome`, `artifacts`, `pull_request` (guards the choice in section 4). |

Deferred tests (owned by #799 and #792, not C9): round-2 block carries round number, earlier PR numbers and remaining file; round-1 carries no block; hostile PR numbers (strings, negatives, bools) refused; gate line present.

Sync checks before commit: `make sync-dev`, `make verify-sync`, and `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}` to confirm no new hardcoded path (project CLAUDE.md).

## 9. Risks

| # | Risk | Mitigation |
|---|---|---|
| R1 | A prompt line does not bind a worker; it can still write `Fixes` on a partial PR. Under the plan a person runs `/sc:pr-submit` (S04-F28 concerns, `section-04.md:277`), so sentence B reaches only `--submit` runs. | State this limit in the issue closing note; the audit (deferred) is the second layer. Do not claim the wrong-close risk is closed. |
| R2 | Worker judgement of "delivers every item" is unchecked. Default to `Refs` biases toward an open issue, which costs one closeout, not a wrong close. | Keep the "when in doubt" clause; T2 pins it. |
| R3 | Existing tests may pin exact `submit` or `common` text (fact 7, unread). New paragraphs could break a golden file. | Read the six test files before editing; if one is golden, update it in the same change. Medium until read. |
| R4 | `common` is shared by all levels; a secrets sentence there changes every launched prompt, including ones already running. | Prompts are re-rendered per launch; `cmd_prompt` keeps an existing prompt when the agent has read it (`orca_worktree.py:893-905`), so running agents are unaffected. |
| R5 | The cut leaves the issue's literal done-when only partly met (round block, gate, audit, nine headings). | Section 10 asks the owner to accept the cut and edit the issue's done-when; otherwise C9 is "complex, L" and moves to Phase 2 (`findings.md:45`). |
| R6 | `brief.build` stays a test-only function (debt). | File a separate issue: wire it (with #733) or delete it with its 17 test callers. Not done here to keep the diff reversible. |
| R7 | `Refs` wording drift between this sentence, `/sc:pr-submit` and closeout. | T9 and T1 pin both ends; the audit decision later closes the loop. |

## 10. Owner rulings needed

Answers are given in chat, never by file (owner rule in memory).

1. **Accept the cut?** Fixes/Refs and secrets sentences, order pin and tests only; round block, gate and audit deferred. Yes or no. If no, C9 is re-sized L and the nine-section path in section 5 starts.
2. **Nine-section order:** confirm it is dropped (recommended) or adopted as a separate issue.
3. **Audit home:** choose closeout step, sweep, `/sc:pr-submit` check, or "open a new issue". Recommended: open a new issue, no home chosen yet.
4. **Issue text:** may I edit the done-when of #790 to match the cut, and tell the issue the audit half has no owner? (an issue write; needs your go).
5. **Gate sentence:** accept deferral to #792 and #733, or require a sentence now without a field.
6. **`brief.build` debt:** file a follow-up to wire or delete it? Recommended: file, do not act.
7. **Fixes default:** confirm "When in doubt, write `Refs`" is the owner's intent (it makes `Refs` the default).

Unverified items that could change this spec: the content of the six test files (fact 7); where `sc-issue-protocol/SKILL.md` documents the submit block (not read); the `remaining_file` name; whether `/sc:pr-submit` rewrites the `--body` it is given (would defeat sentence B; `sc-pr-submit-protocol` not read).
