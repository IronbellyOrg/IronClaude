# Lens 04: Implementation QA (issue 1263 process RCA)

Paths are relative to /home/coder/workspaces/worktrees/IronClaude/Coordinator. Tags: V verified, I inferred, U unverified, M missing.

## 1. Stage and scope

`/sc:implement` on managed packages: per-task spec-compliance QA, the one-file ledger, the retry ladder, the Ruling path and the archive-gate FINAL review.
- `src/superclaude/skills/sc-implement-protocol/SKILL.md` (loop Q0-Q8, lines 121-157), `refs/qa.md` (reviewer contract, checklist, FINAL, closed reviewer template, lines 313-352), `refs/managed-workspace.md`, `refs/ledger.md`, `refs/retry.md`.
- Packages: 980 `.dev/tasks/done/TASK-WF-planTheFixForIss-20261202-181322/`, 755 `.dev/tasks/done/TASK-WF-remediationSourc-20261201-052014/`, 1094 `.dev/tasks/done/TASK-WF-planTheFixForIss-20261202-184542/` (each: `progress.md`, `artifacts/retries/T*/`).

## 2. Evidence reviewed

- The three `progress.md` ledgers (980: 37 lines, 755: 12, 1094: 18). V
- 980 `artifacts/retries/T11/prompt-1-1.md` and `notes.md`; `T13/review-1..4.md`, `notes.md`; `T14/notes.md`; `FINAL-prompt-1.md`, `FINAL-prompt-2.md`; `artifacts/brainstorm-decision.md`; `brainstorm/merged-requirements.md:274-289`; `paid-run-1/summary.md`, `attempt-2/pytest.log`. V
- 755 `retries/T2/prompt-1-1.md`, `T4/review-1.md`; 1094 `retries/T7/review-1.md`, `T2/prompt-1-1.md`, `artifacts/live-listing-fields.md`, `coder-launch-prompt-requirements.md`. V
- Code: `src/superclaude/cli/asks/{commands,net}.py`, `tests/paid/harness.py:366-380`, `tests/paid/test_terminal_asks_real.py:281-303`, `WORKER-CONTRACT.md:97-109`. V
- SKILL.md:13 text equals `origin/integration` (checked with `git show`). V. Same text on 2026-12-02: I (not diffed by date).

## 3. What this stage should have caught, and why that is fair

- The protocol promises review of the diff against "that task's AC + parent spec + instructions" (SKILL.md:13, qa.md:13-17), and a FINAL that checks every AC and plan Constraint at the end state (qa.md:311). V
- Its one door to behaviour outside an AC is the `false-claim` question: "a recipe or instruction followed as written does not do what the text says it does" (qa.md:49-50). V
- Task 11 added contract text saying the automation's agent "runs `superclaude asks relay --send`: it relays each ask once to the Run's inbox" (T11 `prompt-1-1.md:257`, diff line). V Followed as written by a fresh, unbound session, that recipe has no Run to name. I
- So the expectation is fair only through that door and for that contract sentence. It is not fair as a duty to exercise the automation: the protocol never asks for that. V

## 4. What it actually checked

980 (ledger rows by line):
- `progress.md:25` T11 `complete ... ac=T11.AC1,T11.AC2,T11.AC3`, yet `files=` lists `src/superclaude/cli/asks/{relay,net,commands,store}.py`. The three ACs are the re-arm rule, the lapse line and a simulated expiry (`prompt-1-1.md:6-8`). V
- The relay and installer ("Part A", "Part B") were added by an owner ruling as "named parts" of T11 because the plan file is hash-pinned; "Done with Task 11, tested in `tests/asks/`" (`brainstorm-decision.md:72-77`). They got no AC ids and never entered the AC list the reviewer marks. V
- The reviewer was told the asks files exist and to read them in full (`prompt-1-1.md:9,420`); its only finding was a minor about the footer time (`T11/notes.md:2`). V Whether it opened `relay.py`: U.
- The Q2b dependents line lists only `ledger.locked`, `SweepContext` and `report.render` (`prompt-1-1.md:421`). New files have no callers, and the automation consumes `relay --send` through a prompt string, not a call edge. V/I
- T13 was reviewed five times (`review-1..4.md`, notes A5) against the case table in `merged-requirements.md` section 5.2. The reviews were strict: C4 join, 94-minute fixture, delivery limit. V
  - The table says "C0, C4 and C5 use the real automation" (line 274) and C0 passes when "the fresh session starts and sends" (line 285). V
  - The shipped C0 types a hand-written prompt with `--run {suite.run_id}` into a fresh worker (`test_terminal_asks_real.py:283-286`), not `net.PROMPT`. V No review finding mentions this. V
  - The only C5 note is `T13/notes.md` F3.3: "C5 skips with OPEN BLOCKER; a skip is not a pass". V
- The unbound case did surface. `attempt-2/pytest.log` fails with "run-use failed in the relay shell"; `harness.py:377-378` then says "The relay shell is not bound to the Run ... `--run <id>` names the Run instead". V The workaround stayed in the harness; `net.PROMPT` (`net.py:21-24`) and `commands.py:42` ("Default: the Run bound to this terminal") stayed as they were. V
- `progress.md:31-33` T14 blocked, Ruling, complete `verdict=missing`; the Ruling's cost-if-wrong names "the reply paths of the ask relay", not the unbound start. V `summary.md:38` records "the send itself worked from a fresh interactive session". V
- FINAL attempt 1 returned `issues` (relay message type `escalation` vs `status`); attempt 2 passed (`progress.md:36`, three evidence pointers). V The FINAL prompt is free text with "Facts you must weigh, not rediscover", including "check [the `--run` option] match their tests" (`FINAL-prompt-1.md:9`). V The FINAL read all delivery files, so it saw `relay.py`, but it graded AC by AC. V/I

755:
- `T2/prompt-1-1.md:4-8`: the brief has clause (c) "After every restart or resume ... rebinds to the project's existing Run"; the three ACs are heading placement, command names and "only added lines". V Clause (c) has no AC. V Ledger `progress.md:6` T2 compliant. V
- The package Constraint "No Orca call is made and no Run is created or switched by this plan" (`prompt-1-1.md:13`) barred any live check. V
- The only blocking QA finding (T4 `review-1.md` F1.1, B4) was about a command name in a notes file. V T1-T3 clean passes left no review output (qa.md:146 writes review files only for failures). V
- No FINAL prompt or output saved for 755 or 1094. M (searched both `retries/` folders).

1094:
- T2 AC allowed "`not run` with the reason"; `progress.md:6` records it compliant while every listing, `run-current` included, was `not run` (`live-listing-fields.md` table). V
- T7 satisfied AC3 by listing "is [the bound Run] guaranteed at launch?" as a question (`coder-launch-prompt-requirements.md:30`). V The one blocking finding concerned a "no file outside the repo" sentence (`T7/review-1.md` F1.1). V

Where each case would have had to appear:
- Unbound / fresh session: an AC or case on T11 or T13 C0/C4/C5. None existed. V
- Restart: 755 T2 clause (c) AC. None. V
- Several Runs: 755 T2 clauses (b) and (c) conflict when `run-list` shows several (b stops; (c) rebinds). No QA row asked. V/I
- Several projects: 1094 T3 AC (inbox filter by `run_id`) covers reading; nothing covers the relay. V

## 5. Why it missed (causal chain)

1. Task briefs and ACs describe artifacts (text, placement, tests), not entry-point behaviour; relay and installer had no ACs at all. V
2. The reviewer compares diff to AC, Constraints and explicit instructions only (qa.md:13-17); tests and extras are never the verdict (SKILL.md:13,187). V
3. Q1a/Q2b look up callers and dependents, which cannot see a job definition that runs a command by string. I
4. The four checklist questions (qa.md:45-52) contain none about inputs that come from the environment (which Run, which session). V
5. T13 QA checked code against the case table; the table was the design stage's output, so an omitted case, and a stand-in that differed from "real automation", passed. V/I
6. The T14 observation was absorbed as a harness workaround; no rule forces a "stand-in differs from production" record. I
7. FINAL repeats the AC check at the end state with implementer-written framing and no entry-point walk. V/I

## 6. Deficient characteristics

Never asked:
- No review question or ledger field for inputs read from the environment, or for scenarios not exercised. V
- No rule that a test stand-in's command line equals the production command line (searched qa.md, SKILL.md, managed-workspace.md: no such text). V
- No AC trace for work a ruling adds after the plan is pinned. V

Asked and got wrong:
- The "named parts" mechanism (`brainstorm-decision.md:72-77`) took relay and installer out of QA. V
- An AC with a `not run` escape (1094 T2) closes as compliant. V
- The Ruling's cost-if-wrong covered what the ruling accepted (missing live evidence), not what the stand-in hid. V/I
- The FINAL prompt carried the implementer's framing. V
- Clean passes leave no reasoning on disk, so a missed case cannot be audited later. V

## 7. Refactor proposals (ranked)

1. **Entry-point trace question.** Add a fifth checklist question to the reviewer template in `src/superclaude/skills/sc-implement-protocol/refs/qa.md` (and the FINAL): when a diff adds or changes a command, job, hook or prompt that another process runs, state the exact argv or prompt the production definition uses and, for each input that resolves from the environment by default, the value it has there, with a `path:line` anchor. Cost: one template slot, one question. Replay: re-run the T11 review (`retries/T11/prompt-1-1.md`) with the new template; it must anchor a finding on `net.py:21-24` (`PROMPT` has no `--run`) and `relay.py:128-132`. A mechanical stand-in check: `--run` appears in `tests/paid/test_terminal_asks_real.py` while `net.PROMPT` has none, so the check fails. Risk: reviewer judgment; wider review cost; the saved-prompt comparison in "FINAL derived test" must change.
2. **ACs for ruling-added parts.** The managed executor writes a decision record's added parts as ledger AC ids (for example `T11.PA.AC1`) and reviews them (`refs/managed-workspace.md`). Replay: parse `brainstorm-decision.md:76-77` for "Part A/Part B" and require matching ids on `progress.md:25`; today `ac=` holds only `T11.AC1-3`, so it fails. Risk: touches the hash-pin rules.
3. **`unexercised=` field and FINAL rule.** The `complete` line (`refs/ledger.md`) lists spec rows run with a stand-in; FINAL returns `issues` when a spec row says "real automation" and the evidence is a stand-in with no Ruling naming the production command. Replay: `merged-requirements.md:274` against `progress.md:29-33` and `test_terminal_asks_real.py:285` fails on 980. Risk: more Rulings.
4. **Neutral FINAL prompt.** Build the FINAL prompt from a closed template with no "facts to weigh" slot, plus the spec rows to walk end to end; save the FINAL output for every package. Replay: diff `FINAL-prompt-1.md` against the template; lines 5-9 fail. Risk: loses useful hints for known gaps.

## 8. Open questions and what I could not verify

- What the T11 and T13 reviewers opened or concluded: only prompts, notes and failing-review files exist. U
- `T13/review-5`, and clean-pass outputs for 755 T1-T3 and 1094 T1-T6: not saved. M
- `C0.json` not opened (a bare-python hook blocked my parse); I used `summary.md:9`. U
- Whether the 2026-12-02 skill text equals integration HEAD at qa.md:45-52. U
- Whether the 755 and 1094 FINAL reviewers had any prompt beyond the `evidence=` list. M
