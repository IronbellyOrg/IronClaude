**Priority:** Medium

## In plain words

Background: The Decide module (`src/superclaude/cli/review/decide`, mostly its evaluation harness under `eval/`) has seven medium and 25 low defects: crashes on malformed files, proof read from a file the tested session can write, and cells that are marked complete without having run. Three audits of the code base found this; they changed no source file.

What each answer does:
- `D1-a`: fix only files outside the frozen set now, and list the frozen ones for after the study.
- `D1-b`: fix everything now and start a new freeze.
- `D1-c`: leave it as it is.

Risks: if nothing is done, this stays true: seven medium defects in the Decide evaluation harness can crash a run or let a session under test write its own proof; there are workarounds. If the work is done carelessly, a file that is removed or moved while something still names it breaks tests or an install, so every removal starts with a reference search.

Follow-up of issue 1703 (cleanup audit). It is one of the work areas of the consolidated report of the three audits: [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md).

## [HUMAN]

**TL;DR.** The Decide module (`src/superclaude/cli/review/decide`, mostly its evaluation harness under `eval/`) has seven medium and 25 low defects: crashes on malformed files, proof read from a file the tested session can write, and cells that are marked complete without having run. **The owner is asked to answer the 1 decision in the table below**. Nothing is built or changed yet: the findings come from three audits that changed no source file.

**Priority.** Medium: seven medium defects in the Decide evaluation harness can crash a run or let a session under test write its own proof; there are workarounds.

**Decisions: 1 open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D1 | Some findings are in evaluation files that may be frozen by hash for a running study. Fix them now? | `D1-a`: fix only files outside the frozen set now, and list the frozen ones for after the study. `D1-b`: fix everything now and start a new freeze. `D1-c`: leave it as it is. | `D1-a`, because the owner's rule of 2026-12-12 says a scorer change after the freeze invalidates an evaluation (Agent triage) | OPEN. N/A: no dependency |

*Written 2026-12-25 by an AI agent (Claude Fable 5.2) from the consolidated report of the three audits.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-25, between 02:00 and 05:00 UTC, on a tree whose source files equal `origin/integration` at commit 46dd933c7), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: A malformed file from a session cannot crash a run or block a cell for good.
- G2: The served-model proof is not read from a file the tested session can write.
- N1: Do not change scorer, arm or case files that a running study has frozen, without the owner's word.
- N2: Do not change the review engine outside `decide/`.

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours). The full list of findings is at the end of this issue, under "Findings".

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | `src/superclaude/cli/review/decide/invoke/shadow.py:53` defines its own `_git` runner beside the guarded one. | VERIFIED | `sed -n '50,60p' src/superclaude/cli/review/decide/invoke/shadow.py` |

## What was tried

- **Tried and wrong.** N/A: nothing tried. The three audits only read the code.
- **Rejected.** One issue for all findings of the three audits: rejected, because 1,530 statements do not fit one plan or one pull request (see the consolidated report, section "Work areas").
- **Proposed.** Work through the findings of this one area in one plan and one pull request. Size: medium to large: 32 code review findings (7 medium) and 4 cleanup items; about 2 days. Drawback: most statements below grade high were not re-read for the consolidated report, so each must be read in the real file before it is fixed, and some will turn out not to be defects. Rollback: revert the pull request; nothing is changed yet. Effort: N/A: not known: no estimate was run.
- **Steps (the fix approach; a proposal until the owner answers).**
  - Step 1: Ask which files are frozen (`superclaude` freeze records under the study's folder) and answer D1.
  - Step 2: Fix the seven medium findings in `eval/decide_arm.py`, `eval/cases.py`, `eval/freeze.py`, `eval/harvest.py` and `eval/leak.py`, each with a test.
  - Step 3: Fix the low findings in files that are not frozen.
  - Step 4: Settle the cleanup items: `eval/canary.py`, `pipeline/sensitivity.py`, the test-only panel file in the decide skill, and the `deep-opus` line in `src/superclaude/skills/sc-decide-protocol/SKILL.md:22`.

## Test plan

- Run before and after the change: `uv run pytest tests/review/decide -q`.
- Each fixed finding of grade high or medium gets one test that fails without the fix. Low and nit findings that only change wording need no new test.
- Before a file is removed, moved or merged: run `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, update every hit in the same change, then run the commands above again.
- After edits under `src/superclaude/{skills,agents,commands,hooks,templates}`: `make sync-dev && make verify-sync`.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `src/superclaude/cli/review/decide/**`, `tests/review/decide/**`, `src/superclaude/skills/sc-decide-protocol/**`; keep the diff under 1,500 changed lines (deleted files not counted), or split it and say so in the pull request.
- [areas/08-decide-module.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/08-decide-module.md): every statement of this area in full, with evidence. Read only; do not edit the report.
- [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md): the consolidated report, with what was re-read and where the audits disagree.
- Related issues and pull requests: #1703 (the cleanup audit this follows up). #1720 (deeper runs and the side-by-side trial); #917 open (Decide skill); #1685 open; the owner's freeze rule of 2026-12-12.

## Done when

- [ ] Every statement in the Findings list has one outcome in the pull request description: fixed (with the commit), not a defect (with the line that shows it), or moved to a named follow-up issue. Check: one line per C-number in `gh pr view <number> --repo IronbellyOrg/IronClaude --json body`.
- [ ] Each fixed finding of grade high or medium has a test that fails without the fix and passes with it: `uv run pytest tests/review/decide -q`.
- [ ] For each file that is removed, moved or merged, the pull request shows the reference search made before the change (`git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`), every hit is updated, and the tests pass afterwards. Removing, moving or merging a file is never a result by itself.
- [ ] A test feeds `decide_arm` a malformed session file and asserts the cell is retried, not blocked.
- [ ] Tests, lint and sync pass: `uv run pytest tests/review/decide -q`, `make lint`, `make sync-dev && make verify-sync`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` (the owner's order of 2026-12-25 for these sub-issues was "claiming each of them with full pipeline and the submit flag"), and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built: three audits listed these findings and changed no source file. Your first output is a recommendation to the owner (`ironbelly`) on the open decisions, in plain English, with evidence from the facts and findings here. Change no file until the owner answers in chat. Do not redo the audits; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `git fetch origin integration && git log -1 --format=%h origin/integration`: the audits read commit 46dd933c7. If the branch has moved on, find each line by its text, not its number.
2. `sed -n '50,60p' src/superclaude/cli/review/decide/invoke/shadow.py`: must still show fact F1.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Do not fix findings of another work area, even in a file you already have open: Do not change scorer, arm or case files that a running study has frozen, without the owner's word. Do not change the review engine outside `decide/`.
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** All findings here; which files are under a hash freeze today.

## Findings

41 statements about 24 files or subjects (audit 1, the cleanup audit of 2026-12-23: 0; audit 2, the code review of 2026-12-25: 37; audit 3, the three-pass cleanup audit of 2026-12-25: 4). The lines below are shortened. The full text of each statement, with the quoted evidence, the cause and the proposed fix, is in [areas/08-decide-module.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/08-decide-module.md); find a statement there by its C-number.

Tags: VERIFIED = re-read in the real file for the consolidated report on 2026-12-25. UNVERIFIED = a high finding or a delete, move or merge recommendation that could not be confirmed. NOT RE-READ = taken from the audit as written; read the line before you rely on it.

- `src/superclaude/cli/review/decide/eval/canary.py` (strongest grade: medium; only audit 3 names this file)
  - C-1219 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: reachable only as `python -m superclaude.cli.review.decide.eval.canary`, which no document, skill or command mentions. Action: either add it to the `decide eval` command table and document it, or confirm with the owner of the decide ... [NOT RE-READ]
- `src/superclaude/cli/review/decide/eval/cases.py` (strongest grade: medium; only audit 2 names this file)
  - C-0453 · audit 2 · medium · `src/superclaude/cli/review/decide/eval/cases.py:789` · A standing rule read from outside the repository is taken at its current content, with the date only claimed by the spec Evidence: `text = Path(path).read_text(encoding="utf-8")` [NOT RE-READ]
  - C-0599 · audit 2 · low · `src/superclaude/cli/review/decide/eval/cases.py:99` · The recommendation filter misses 'recommending' and similar forms Evidence: `r"(?i)\b(?:recommend(?:s|ed|ation|ations)?|my (?:pick|choice)"` [NOT RE-READ]
  - C-0600 · audit 2 · low · `src/superclaude/cli/review/decide/eval/cases.py:692` · A spec with a wrongly shaped field ends build-case with a traceback instead of E-SPEC Evidence: `for first, last in ranges:` [NOT RE-READ]
  - C-0601 · audit 2 · low · `src/superclaude/cli/review/decide/eval/cases.py:1032` · build-case can leave a half-built case that it then refuses to rebuild Evidence: `write_json(public_path, public)` [NOT RE-READ]
- `src/superclaude/cli/review/decide/eval/decide_arm.py` (strongest grade: medium; only audit 2 names this file)
  - C-0454 · audit 2 · medium · `src/superclaude/cli/review/decide/eval/decide_arm.py:618` · A malformed file written by the decide session crashes the run and leaves the cell blocked for good Evidence: `return [json.loads(line) for line in lines if line.strip()]` [NOT RE-READ]
  - C-0455 · audit 2 · medium · `src/superclaude/cli/review/decide/eval/decide_arm.py:627` · Decide-arm served-model proof is read from a file the session under test can write Evidence: `checks = [r["call_evidence"] for r in rows]` [NOT RE-READ]
  - C-0456 · audit 2 · medium · `src/superclaude/cli/review/decide/eval/decide_arm.py:797` · A refused preflight marks the cell complete and invalid, so it is never run again Evidence: `valid, reason = [False] * len(keys), "preflight refused"` [NOT RE-READ]
  - C-0602 · audit 2 · low · `src/superclaude/cli/review/decide/eval/decide_arm.py:561` · The env argument of _smoke is never used Evidence: `env: dict[str, str],` [NOT RE-READ]
  - C-0659 · audit 2 · nit · `src/superclaude/cli/review/decide/eval/decide_arm.py:61` · The comment says no study seat uses the orchestrator model, but nothing checks it Evidence: `ORCHESTRATOR = "muse-spark-1.3" # a model no seat of a study uses` [NOT RE-READ]
- `src/superclaude/cli/review/decide/eval/freeze.py` (strongest grade: medium; only audit 2 names this file)
  - C-0457 · audit 2 · medium · `src/superclaude/cli/review/decide/eval/freeze.py:715` · Unhashed files in the frozen folder can replace the frozen scorer without verify noticing Evidence: `if path.suffix in (".py", ".md") and "__pycache__" not in path.parts:` [NOT RE-READ]
  - C-0603 · audit 2 · low · `src/superclaude/cli/review/decide/eval/freeze.py:69` · Two lists of launcher files disagree and neither names the decide-arm launcher Evidence: `LAUNCHERS = (` [NOT RE-READ]
  - C-0604 · audit 2 · low · `src/superclaude/cli/review/decide/eval/freeze.py:1142` · A freeze that fails after the frozen copy is written leaves the study reported as already frozen Evidence: `view = committed_view(manifest)` [NOT RE-READ]
- `src/superclaude/cli/review/decide/eval/harvest.py` (strongest grade: medium; only audit 2 names this file)
  - C-0458 · audit 2 · medium · `src/superclaude/cli/review/decide/eval/harvest.py:342` · Harvest crashes on a question entry that is not an object, while build-case skips it Evidence: `raw = [o for o in q.get("options") or [] if isinstance(o, dict)]` [NOT RE-READ]
- `src/superclaude/cli/review/decide/eval/leak.py` (strongest grade: medium; only audit 2 names this file)
  - C-0459 · audit 2 · medium · `src/superclaude/cli/review/decide/eval/leak.py:113` · Leak checks 1 and 5 silently check nothing when the owner's typed answer is short Evidence: `return any(q[i : i + RUN_LEN] in t for i in range(len(q) - RUN_LEN + 1))` [NOT RE-READ]
  - C-0605 · audit 2 · low · `src/superclaude/cli/review/decide/eval/leak.py:512` · leak-guard does not search the case folder of a study whose case_dir is not dev Evidence: `private = _private_sources(study, "")` [NOT RE-READ]
- `src/superclaude/cli/review/decide/pipeline/sensitivity.py` (strongest grade: medium; only audit 3 names this file)
  - C-1220 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: the module is imported only by its own test and no production path (CLI command, skill script, hook) reaches it. A developer should either add a `superclaude review decide` command that calls `validate_sensitivity`, or record that the ... [NOT RE-READ]
- `src/superclaude/cli/review/decide/contract.py` (strongest grade: low; only audit 2 names this file)
  - C-0678 · audit 2 · low · The same small helpers are written several times with different guarantees [NOT RE-READ]
  - C-0658 · audit 2 · nit · `src/superclaude/cli/review/decide/contract.py:454` · stage_limit accepts a boolean where the sibling number checks refuse one Evidence: `if limit != "none set" and not (isinstance(limit, (int, float)) and limit > 0):` [NOT RE-READ]
- `src/superclaude/cli/review/decide/eval/runner.py` (strongest grade: low; only audit 2 names this file)
  - C-0606 · audit 2 · low · `src/superclaude/cli/review/decide/eval/runner.py:510` · The glm-5.4 ban is checked only at run time, after the study is frozen Evidence: `if any(name in seat for name in OUT_OF_TESTING):` [NOT RE-READ]
  - C-0679 · audit 2 · low · Command entry points catch a fixed list of error classes, so other faults end as tracebacks [NOT RE-READ]
- `src/superclaude/cli/review/decide/eval/runner_supervisor.py` (strongest grade: low; only audit 2 names this file)
  - C-0607 · audit 2 · low · `src/superclaude/cli/review/decide/eval/runner_supervisor.py:254` · A failure while loading the run state leaves the study lock held for the life of the process Evidence: `self._fd = fd` [NOT RE-READ]
  - C-0608 · audit 2 · low · `src/superclaude/cli/review/decide/eval/runner_supervisor.py:770` · Ctrl-C during a parallel run is caught and held until the running calls end Evidence: `except BaseException as exc: # noqa: BLE001 - re-raised below` [NOT RE-READ]
- `src/superclaude/cli/review/decide/eval/score.py` (strongest grade: low; only audit 2 names this file)
  - C-0609 · audit 2 · low · `src/superclaude/cli/review/decide/eval/score.py:1157` · A crash between the two score files leaves a study that can be neither scored nor read Evidence: `_write_json(private_path, private)` [NOT RE-READ]
- `src/superclaude/cli/review/decide/pipeline/cards.py` (strongest grade: low; only audit 2 names this file)
  - C-0610 · audit 2 · low · `src/superclaude/cli/review/decide/pipeline/cards.py:394` · The gate's 'not every claim was checked' test can never fail for a card the claim check wrote Evidence: `if card.get("claims_total") != card.get("claims_checked"):` [NOT RE-READ]
- `src/superclaude/cli/review/decide/pipeline/claims.py` (strongest grade: low; only audit 2 names this file)
  - C-0611 · audit 2 · low · `src/superclaude/cli/review/decide/pipeline/claims.py:450` · The claim check rewrites card files one by one before checks.json, so an error on a later card wastes the verifier's reply Evidence: `_write(path, card)` [NOT RE-READ]
  - C-0681 · audit 2 · low · Modules reach into each other's underscore-private helpers [NOT RE-READ]
- `src/superclaude/cli/review/decide/pipeline/debate.py` (strongest grade: low; only audit 2 names this file)
  - C-0612 · audit 2 · low · `src/superclaude/cli/review/decide/pipeline/debate.py:227` · The debate stage replaces the whole run record file while the stage marker appends to it Evidence: `contract._write_atomic(record, lines + UNSHOWN_LINE + "\n")` [NOT RE-READ]
- `src/superclaude/cli/review/decide/pipeline/evidence.py` (strongest grade: low; only audit 2 names this file)
  - C-0613 · audit 2 · low · `src/superclaude/cli/review/decide/pipeline/evidence.py:326` · The evidence check exits 20 on every later run once any entry was ever dropped Evidence: `sys.exit(1 if uncovered else 20 if data["dropped"] else 0)` [NOT RE-READ]
  - C-0682 · audit 2 · low · Production code depends on the evaluation package [NOT RE-READ]
- `src/superclaude/cli/review/decide/pipeline/models.py` (strongest grade: low; only audit 2 names this file)
  - C-0614 · audit 2 · low · `src/superclaude/cli/review/decide/pipeline/models.py:505` · The cost of a call is priced with the requested model even when another model served it Evidence: `usd, usd_reason = price_usd(prices, record["requested_model"], counters)` [NOT RE-READ]
- `src/superclaude/cli/review/decide/pipeline/preflight.py` (strongest grade: low; only audit 2 names this file)
  - C-0615 · audit 2 · low · `src/superclaude/cli/review/decide/pipeline/preflight.py:180` · The hook scan crashes the preflight on a matcher that is not a valid Python pattern or an entry that is not an object Evidence: `or any(re.search(matcher, tool) for tool in ("Agent", "Task"))` [NOT RE-READ]
- `src/superclaude/cli/review/decide/pipeline/quick.py` (strongest grade: low; only audit 2 names this file)
  - C-0616 · audit 2 · low · `src/superclaude/cli/review/decide/pipeline/quick.py:326` · Every finished quick call rescans all agent transcripts and rereads the whole proxy log Evidence: `for path in _transcripts("agent-*.jsonl"):` [NOT RE-READ]
  - C-0617 · audit 2 · low · `src/superclaude/cli/review/decide/pipeline/quick.py:812` · quick-run turns damaged JSON files and bad timestamps into tracebacks instead of its documented exit codes Evidence: `except (models.LedgerError, OSError) as exc:` [NOT RE-READ]
- `src/superclaude/cli/review/decide/pipeline/record.py` (strongest grade: low; only audit 2 names this file)
  - C-0618 · audit 2 · low · `src/superclaude/cli/review/decide/pipeline/record.py:120` · An owner answer can be recorded without its card going back through the checks if the command dies between two writes Evidence: `claims._write(run_dir / ANSWERS_FILE, {"answers": recorded + new})` [NOT RE-READ]
- `src/superclaude/cli/review/decide/pipeline/resolve.py` (strongest grade: low; only audit 2 names this file)
  - C-0619 · audit 2 · low · `src/superclaude/cli/review/decide/pipeline/resolve.py:58` · Panel files and reference files of the same skill are looked up in opposite orders Evidence: `Path.cwd() / ".claude" / SKILL,` [NOT RE-READ]
- `src/superclaude/skills/sc-decide-protocol/SKILL.md` (strongest grade: low; the code review and the cleanup audit name different faults here; no conflict)
  - C-0994 · audit 2 · low · Installed skills carry values that are only true in the IronClaude checkout or on one machine [NOT RE-READ]
  - C-1353 · audit 3 · note · `src/superclaude/skills/sc-decide-protocol/SKILL.md:22` · FLAG (cross-file, skill side): `src/superclaude/skills/sc-decide-protocol/SKILL.md:22` offers the `deep-opus` configuration, whose judge seat file is deliberately not shipped. Action: say so in the skill, or drop the row. I did not trace what a real ... [NOT RE-READ]
- `tests/review/decide/eval/fixtures/runner_fakes.py` (strongest grade: low; only audit 2 names this file)
  - C-1066 · audit 2 · low · `tests/review/decide/eval/fixtures/runner_fakes.py:148` · Shared fake process records its call index after releasing the lock, so concurrent starts can record the wrong index Evidence: `self.index = len(fakes.calls) - 1` [NOT RE-READ]
- `tests/review/decide/eval/test_runner.py` (strongest grade: low; only audit 2 names this file)
  - C-1067 · audit 2 · low · `tests/review/decide/eval/test_runner.py:1355` · Test named process.py is unchanged only looks at uncommitted edits, so it cannot fail in CI and fails for a developer with work in progress Evidence: `["git", "diff", "--stat", "--", "src/superclaude/cli/pipeline/process.py"],` [NOT RE-READ]
- `src/superclaude/skills/sc-decide-protocol/panels/golden-resolution.json` (strongest grade: note; only audit 3 names this file)
  - C-1340 · audit 3 · note · **FLAG** `src/superclaude/skills/sc-decide-protocol/panels/golden-resolution.json`: named by 3 test files and by no product code or skill text searched. Likely test material in a shipped folder. [NOT RE-READ]

## [/AGENT]

<!-- issue-template: standard -->
