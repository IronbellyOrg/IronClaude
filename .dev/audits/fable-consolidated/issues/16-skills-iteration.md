**Priority:** Medium

## In plain words

Background: The scripts of `sc-iteration-plan-protocol` and `sc-iteration-clickup-protocol` have eight medium and 13 low defects: the two skills disagree on the story list format, and several inputs crash a step instead of being refused. Three audits of the code base found this; they changed no source file.

What each answer does: No answer needed. A worker can plan and do this work from the steps below.

Risks: if nothing is done, this stays true: eight medium defects in the iteration planning and ClickUp skills (the ClickUp skill cannot read the list the planning skill writes) with workarounds. If the work is done carelessly, a file that is removed or moved while something still names it breaks tests or an install, so every removal starts with a reference search.

Follow-up of issue 1703 (cleanup audit). It is one of the work areas of the consolidated report of the three audits: [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md).

## [HUMAN]

**TL;DR.** The scripts of `sc-iteration-plan-protocol` and `sc-iteration-clickup-protocol` have eight medium and 13 low defects: the two skills disagree on the story list format, and several inputs crash a step instead of being refused. **Nobody is asked to decide anything: a worker is asked to plan and fix the findings listed at the end**. Nothing is built or changed yet: the findings come from three audits that changed no source file.

**Priority.** Medium: eight medium defects in the iteration planning and ClickUp skills (the ClickUp skill cannot read the list the planning skill writes) with workarounds.

**Decisions: 0 open.** N/A: no open decision

*Written 2026-12-25 by an AI agent (Claude Fable 5.2) from the consolidated report of the three audits.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-25, between 02:00 and 05:00 UTC, on a tree whose source files equal `origin/integration` at commit 46dd933c7), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: The ClickUp skill reads the story list the planning skill writes today.
- G2: Each medium finding is fixed with a test.
- N1: Do not change the size limits of these skills (issue 1383 owns that).

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours). The full list of findings is at the end of this issue, under "Findings".

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | Both skills ship scripts under `src/superclaude/skills/sc-iteration-*-protocol/scripts/`. | VERIFIED | `ls src/superclaude/skills/sc-iteration-plan-protocol/scripts src/superclaude/skills/sc-iteration-clickup-protocol/scripts` |

## What was tried

- **Tried and wrong.** N/A: nothing tried. The three audits only read the code.
- **Rejected.** One issue for all findings of the three audits: rejected, because 1,530 statements do not fit one plan or one pull request (see the consolidated report, section "Work areas").
- **Proposed.** Work through the findings of this one area in one plan and one pull request. Size: medium: 21 code review findings (8 medium) in two skills; about 1 to 2 days. Drawback: most statements below grade high were not re-read for the consolidated report, so each must be read in the real file before it is fixed, and some will turn out not to be defects. Rollback: revert the pull request; nothing is changed yet. Effort: N/A: not known: no estimate was run.
- **Steps (the fix approach; a proposal until the owner answers).**
  - Step 1: Make the reader in `sc-iteration-clickup-protocol/scripts/lib/` accept the planning skill's current story list, with a test that feeds one into the other.
  - Step 2: Fix the seven medium findings in `sc-iteration-plan-protocol/scripts/`.
  - Step 3: Fix the low findings; run `make sync-dev`.

## Test plan

- Run before and after the change: `uv run pytest tests/skills -q -k iteration`.
- Run before and after the change: `make sync-dev && make verify-sync`.
- Each fixed finding of grade high or medium gets one test that fails without the fix. Low and nit findings that only change wording need no new test.
- Before a file is removed, moved or merged: run `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, update every hit in the same change, then run the commands above again.
- After edits under `src/superclaude/{skills,agents,commands,hooks,templates}`: `make sync-dev && make verify-sync`.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `src/superclaude/skills/sc-iteration-plan-protocol/**`, `src/superclaude/skills/sc-iteration-clickup-protocol/**`, `tests/skills/iteration_plan/**`, `tests/skills/**` that load these scripts; keep the diff under 1,500 changed lines (deleted files not counted), or split it and say so in the pull request.
- [areas/16-skills-iteration.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/16-skills-iteration.md): every statement of this area in full, with evidence. Read only; do not edit the report.
- [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md): the consolidated report, with what was re-read and where the audits disagree.
- Related issues and pull requests: #1703 (the cleanup audit this follows up). #1383 open (both skills were built under invented size limits).

## Done when

- [ ] Every statement in the Findings list has one outcome in the pull request description: fixed (with the commit), not a defect (with the line that shows it), or moved to a named follow-up issue. Check: one line per C-number in `gh pr view <number> --repo IronbellyOrg/IronClaude --json body`.
- [ ] Each fixed finding of grade high or medium has a test that fails without the fix and passes with it: `uv run pytest tests/skills -q -k iteration`.
- [ ] For each file that is removed, moved or merged, the pull request shows the reference search made before the change (`git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`), every hit is updated, and the tests pass afterwards. Removing, moving or merging a file is never a result by itself.
- [ ] Tests, lint and sync pass: `uv run pytest tests/skills -q -k iteration`, `make sync-dev && make verify-sync`, `make lint`, `make sync-dev && make verify-sync`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` (the owner's order of 2026-12-25 for these sub-issues was "claiming each of them with full pipeline and the submit flag"), and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built: three audits listed these findings and changed no source file. There is no open decision, so your first output is the plan for the steps above (`/sc:workflow`), then the work itself. Do not redo the audits; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `git fetch origin integration && git log -1 --format=%h origin/integration`: the audits read commit 46dd933c7. If the branch has moved on, find each line by its text, not its number.
2. `ls src/superclaude/skills/sc-iteration-plan-protocol/scripts src/superclaude/skills/sc-iteration-clickup-protocol/scripts`: must still show fact F1.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Do not fix findings of another work area, even in a file you already have open: Do not change the size limits of these skills (issue 1383 owns that).
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** All findings here; the ClickUp service itself.

## Findings

24 statements about 12 files or subjects (audit 1, the cleanup audit of 2026-12-23: 0; audit 2, the code review of 2026-12-25: 24; audit 3, the three-pass cleanup audit of 2026-12-25: 0). The lines below are shortened. The full text of each statement, with the quoted evidence, the cause and the proposed fix, is in [areas/16-skills-iteration.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/16-skills-iteration.md); find a statement there by its C-number.

Tags: VERIFIED = re-read in the real file for the consolidated report on 2026-12-25. UNVERIFIED = a high finding or a delete, move or merge recommendation that could not be confirmed. NOT RE-READ = taken from the audit as written; read the line before you rely on it.

- `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py` (strongest grade: medium; only audit 2 names this file)
  - C-0861 · audit 2 · medium · Both approval gates rest on values the calling agent supplies itself [NOT RE-READ]
  - C-0819 · audit 2 · low · `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:473` · A task with the same name counts as ours at derive but is refused at apply unless the text matches Evidence: `item["live"] = {"id": hits[0]["id"], "url": hits[0]["url"]} if hits else None` [NOT RE-READ]
  - C-0820 · audit 2 · low · `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:786` · One half-written line in the apply record blocks every later apply Evidence: `row = json.loads(raw)` [NOT RE-READ]
  - C-0821 · audit 2 · low · `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:1058` · A create answer without an id is recorded as a created task with the id None Evidence: `made = {"id": str(answer.get("id")), "url": answer.get("url")}` [NOT RE-READ]
  - C-0822 · audit 2 · low · `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:1190` · An apply that left writes undone or failed still reports ok and exits 0 Evidence: `ctx.line("apply", "ok", outcome="partial", counts=counts, findings=len(findings))` [NOT RE-READ]
  - C-0851 · audit 2 · nit · `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:537` · texts --prepare overwrites a text file that was already filled in Evidence: `_put(run / "texts.md", items_lib.make_stub(items))` [NOT RE-READ]
- `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/plan.py` (strongest grade: medium; only audit 2 names this file)
  - C-0724 · audit 2 · medium · `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/plan.py:204` · The ClickUp skill cannot read the story list the planning skill writes today Evidence: `if type(row.get(k)) is int and row[k] >= 0` [NOT RE-READ]
  - C-0852 · audit 2 · nit · `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/plan.py:32` · A cut title can be 111 characters long, one more than the stated limit Evidence: `return (head[:space] if space > 0 else head).rstrip() + "..."` [NOT RE-READ]
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py` (strongest grade: medium; only audit 2 names this file)
  - C-0725 · audit 2 · medium · `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:289` · Any error outside a short list ends a verb in a traceback with the exit code of a failed check Evidence: `except KNOWN_ERRORS as exc:` [NOT RE-READ]
  - C-0726 · audit 2 · medium · `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:524` · A refresh makes the new snapshot current before the later waves are marked unfinished Evidence: `snapshot.write_pull(ctx.run, out)` [NOT RE-READ]
  - C-0823 · audit 2 · low · `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:300` · The status verb is never written to the run's record although the header says every verb is Evidence: `if run is not None and run.p("state.json").exists():` [NOT RE-READ]
  - C-0824 · audit 2 · low · `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:982` · Running pairs twice before check links throws away the judgments that were kept Evidence: `shutil.rmtree(ctx.run.p("plan", "links"), ignore_errors=True)` [NOT RE-READ]
  - C-0862 · audit 2 · low · Most run files of the planning skill are written in place, and the wave state is changed after them [NOT RE-READ]
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py` (strongest grade: medium; only audit 2 names this file)
  - C-0727 · audit 2 · medium · `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py:111` · An approval time without a time zone is accepted and then crashes apply Evidence: `if not _time(newest.get("read_at", "1970-01-01T00:00:00Z")) > _time(row["time"]):` [NOT RE-READ]
  - C-0825 · audit 2 · low · `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py:92` · The heading of apply-notes.md is never written Evidence: `fh.write(("" if p.exists() else "# Apply notes\n") + text.rstrip("\n") + "\n")` [NOT RE-READ]
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/config.py` (strongest grade: medium; only audit 2 names this file)
  - C-0728 · audit 2 · medium · `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/config.py:189` · The team file check accepts values that later waves cannot handle Evidence: `_obj(p["access"], f"people[{i}].access", keys, keys)` [NOT RE-READ]
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/planrecord.py` (strongest grade: medium; only audit 2 names this file)
  - C-0729 · audit 2 · medium · `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/planrecord.py:28` · Templates said to be filled in one pass are filled name by name, so text from issues can break or rewrite the plan Evidence: `out = out.replace("{{" + name + "}}", value)` [NOT RE-READ]
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qareads.py` (strongest grade: medium; only audit 2 names this file)
  - C-0730 · audit 2 · medium · `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qareads.py:85` · One made-up prerequisite number in a card stops the plan review with a GitHub read error Evidence: `issue = g.issue(*keymod.parse_key(d))` [NOT RE-READ]
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/rulings.py` (strongest grade: medium; only audit 2 names this file)
  - C-0731 · audit 2 · medium · `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/rulings.py:187` · A card ruling's value is not checked against the field's word list and can crash select Evidence: `if field not in VOCAB["card_fields"]:` [NOT RE-READ]
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py` (strongest grade: low; only audit 2 names this file)
  - C-0826 · audit 2 · low · `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py:244` · The read-only check for GitHub calls misses the joined short form of the method flag Evidence: `if flag in rest or any(a.startswith(flag + "=") for a in rest):` [NOT RE-READ]
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/links.py` (strongest grade: low; only audit 2 names this file)
  - C-0827 · audit 2 · low · `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/links.py:90` · The search for issues that mention each other does a regular-expression search for every pair of issues Evidence: `if re.search(rf"(?<![\w-]){re.escape(other)}(?!\d)", texts.get(k, "")) or (` [NOT RE-READ]
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py` (strongest grade: low; only audit 2 names this file)
  - C-0863 · audit 2 · low · Whether the write plan is current is decided by comparing file change times [NOT RE-READ]
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/snapshot.py` (strongest grade: low; only audit 2 names this file)
  - C-0828 · audit 2 · low · `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/snapshot.py:80` · Every pull and every live read downloads all pull requests the repository ever had Evidence: `f"repos/{repo}/pulls?state=all&sort=updated&direction=desc&per_page=100",` [NOT RE-READ]
  - C-0829 · audit 2 · low · `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/snapshot.py:377` · An interrupted pull leaves new tables beside the old snapshot, against the module's own promise Evidence: `for name, rows in files.items():` [NOT RE-READ]

## [/AGENT]

<!-- issue-template: standard -->
