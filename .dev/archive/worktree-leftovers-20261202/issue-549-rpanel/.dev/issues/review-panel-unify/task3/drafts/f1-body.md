<!-- Standard issue template (a handoff or backlog task with a few decisions). Copy to a temporary file and fill every placeholder in place. Keep every heading, tag, table column and the final marker. Each placeholder says REQUIRED or OPTIONAL. Write "N/A: <reason>" when a part has nothing to say; never guess and never delete a part. Tag every claim VERIFIED, INFERRED or UNVERIFIED. Plain English, no em dashes. Nothing is posted, pushed or merged without the owner's typed go in chat. Choose the tier by complexity and scope, not by the number of decisions (factors: issue #923). Never write the literal claim or accuracy-check markers of the issue command in a comment. -->

## [HUMAN]

**TL;DR.** The review engine (`src/superclaude/cli/review/`) serves document review only: its ledger, the file that remembers findings from one review round to the next, stores a line span with no file path, `review merge` reads one document, and two findings on line 10 of two different files can count as the same defect, because the match never compares the file. **Build a file-aware ledger (`ledger/2`, open item O-5 of the 2026-11-11 design) and move one code-review caller (pr-submit, implement QA or auggie-review, card D1 below) onto the shared finding format the owner kept on 2026-12-01 (card D1 of #992, answer `D1-a`).** Nothing here is built; this is the follow-up the owner asked for when answering D1-a ("D1-a with the caveat that the recommendations and findings are pursued"), and it is not part of #992's close rule.

**Decisions: 1 open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do. The card IDs below belong to this issue, not to #992's cards.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D1 | Which code-review caller moves onto the shared core first? | `D1-a`: auggie-review (`/sc:auggie-review`), whose findings already carry file, line, severity and category. `D1-b`: implement QA (`/sc:implement`), whose acceptance marks already cite `path:line`. `D1-c`: pr-submit (`/sc:pr-submit`), which re-grades outside reviewers' comments. `D1-d`: build `ledger/2` only and port no caller yet. | `D1-a`, because its finding fields map almost one to one onto the core format and it already merges findings by file and line (`sc-auggie-review-protocol/SKILL.md:221`, `:228`), so the first port tests the file-aware ledger with the least translation (Agent triage) | OPEN. Blocks G3. G1 and G2 do not depend on it. |

*Written 2026-12-01 by the Task 3 drafting agent.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it on `origin/integration` at `51fc62701`, 2026-12-01 21:15 UTC), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: A `ledger/2` schema whose rows carry the file path with each span (the 2026-11-11 design's open item O-5); `review merge` accepts more than one reviewed file; `same_defect` compares the path before the line span.
- G2: Ledgers written as `review-ledger/1` still load, read as "path unknown"; no stored ledger is rewritten.
- G3: The caller chosen in card D1 writes its findings in the end-state core finding format that RP-4's plan names (#1001, Convergence section) and runs through `review merge` and the ledger.
- N1: Do not change `src/superclaude/cli/reflect/` or the reflect skill, the 3-review cap, or the core finding fields; RP-4 (#1001) and RP-5 (#1002) own the format.
- N2: One caller per pull request; the other two callers are later issues or later pull requests under this one, each after the owner's go.

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours).

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | A ledger row stores `span` and `span2` with no file path | VERIFIED | `sed -n 196,197p src/superclaude/cli/review/ledger.py` |
| F2 | `review merge` takes one required `--doc` file | VERIFIED | `sed -n 29,35p src/superclaude/cli/review/merge_cmd.py` |
| F3 | `same_defect` compares line spans within 3 lines and never a path | VERIFIED | `sed -n 363,377p src/superclaude/cli/review/findings.py` |
| F4 | The 2026-11-11 design records the path-aware ledger as open item O-5 | VERIFIED | `sed -n '342p;553p' .dev/brainstorms/20261111T182026-reflect-tier2-panel-replacement/merged-requirements.md` |
| F5 | None of the three code-review skills reads findings-v1, findings-v2 or `review-ledger/1` today | VERIFIED | `git grep -l -E 'findings-v1\|findings-v2\|review-ledger/1' -- src/superclaude/skills/sc-pr-submit-protocol src/superclaude/skills/sc-implement-protocol src/superclaude/skills/sc-auggie-review-protocol` prints nothing |
| F6 | auggie-review findings carry `title`, `file`, `line`, `severity`, `category`, `evidence`, `recommendation` | VERIFIED | `sed -n 221p src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` |
| F7 | implement QA cites `path:line` for every acceptance mark | VERIFIED | `sed -n 25,29p src/superclaude/skills/sc-implement-protocol/refs/qa.md` |
| F8 | pr-submit checks each finding's cited file and line with the evidence-validator agent | VERIFIED | `sed -n 304p src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` |
| F9 | findings-v2 already carries path-aware `citations` (path, line_start, line_end) that `review cluster` matches by path and nearby lines | VERIFIED | `grep -n -e _check_citation -e SPAN_TOLERANCE src/superclaude/cli/review/findings_v2.py src/superclaude/cli/review/cluster.py` |
| F10 | `origin/integration` was at `51fc62701` when this draft was written | VERIFIED (volatile) | `git fetch origin && git rev-parse --short origin/integration` |

## What was tried

- **Tried and wrong.** v1's ledger and merge were built for one document per loop (PR #498, 2026-11-11); the 2026-11-11 design found the path gap and parked it as O-5 because reflect did not use a ledger (INFERRED from F1 to F4). Card D1 of #992 kept v1 plus the ledger as the shared core on 2026-12-01, so this gap is now the main debt for any multi-file caller.
- **Rejected.** Making findings-v2 the core instead (card D1-b on #992): the owner chose D1-a. Porting all three callers in one change: too large to review (INFERRED).
- **Proposed.** Part 1: `ledger/2` with path-aware rows, multi-file `review merge` and path-aware `same_defect`, plus tests. Part 2: port the D1 caller. Size L in total (INFERRED); keep each pull request under 600 changed lines. **Drawback:** A second ledger schema must be read beside `review-ledger/1` until every caller moves. **Rollback:** Revert each pull request; `review-ledger/1` files keep working because G2 requires it.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: `integration`. Allowed files: src/superclaude/cli/review/ledger.py; src/superclaude/cli/review/ledger_cmd.py; src/superclaude/cli/review/merge_cmd.py; src/superclaude/cli/review/findings.py (only `same_defect` and its span helper); tests/review/test_review_ledger.py; tests/review/test_review_findings.py; tests/review/fixtures/; for Part 2, the skill folder of the caller chosen in card D1 (`src/superclaude/skills/sc-auggie-review-protocol/`, `sc-implement-protocol/` or `sc-pr-submit-protocol/`); keep each pull request under 600 changed lines (INFERRED estimate).
- `.dev/brainstorms/20261111T182026-reflect-tier2-panel-replacement/merged-requirements.md`: the design that names O-5 (read only).
- Do not edit reflect contract 1.9.0 stable fields, `tests/cli/reflect/test_verdict_mapping.py` expectations, or evidence folders from PRs #873, #886, #940.
- Related issues and pull requests:
  - #992 (open): the Review Panel parent; settled row S9 records card D1 = `D1-a` and the owner's condition. This issue is a follow-up, not a sub-issue, and not part of #992's close rule.
  - #1001 (RP-4, open): its plan names the end-state core finding format and names this issue as the owner of `ledger/2`.
  - #1009 (RP-12, open): blocks this issue (proposed edge, INFERRED: code review should land on the unified core after the cross-caller test).
  - The other three Review Engine follow-ups (Decide's engine edits, adversarial debate as a merge strategy, parser consolidation) are listed in #992's out-of-scope line.

## Done when

- [ ] `ledger/2` rows carry a path per span, and a two-file round merges into one ledger: `uv run pytest tests/review/test_review_ledger.py -q`.
- [ ] Two findings on the same line numbers of two different files are not the same defect, and two on nearby lines of one file still are (new paired tests): `uv run pytest tests/review/test_review_findings.py -q`.
- [ ] A recorded `review-ledger/1` file still loads unchanged (fixture test in the same file).
- [ ] The D1 caller's findings pass the core checker and run through `review merge` and the ledger in one recorded round (test named in the pull request). Under `D1-d` this box is N/A.
- [ ] Each code-review caller not ported here (two under `D1-a` to `D1-c`, all three under `D1-d`) has its own filed issue, linked from the last comment on this issue; each is filed only with the owner's go. This issue does not close while any of the three callers is neither ported nor tracked.
- [ ] Tests, lint and sync pass: `make sync-dev`, `make verify-sync`, `make lint`, `uv run pytest tests/review tests/cli/reflect -q`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing here is built; the v1 ledger and merge exist and are path-blind. Your first output is a recommendation to the owner (ironbelly) on the open decisions, in plain English, with evidence from "What was tried". Change no file until the owner answers in chat. Do not redo the investigation; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `gh issue view 1009 --repo IronbellyOrg/IronClaude --json state`: expect `CLOSED`; if it is open, this issue is still blocked, so stop.
2. `gh issue view 1001 --repo IronbellyOrg/IronClaude --json state,comments`: the merged RP-4 plan names the end-state core finding format and the `ledger/2` owner; if it names a different owner or format, follow the plan and say so.
3. `sed -n 196,197p src/superclaude/cli/review/ledger.py` and `sed -n 29,35p src/superclaude/cli/review/merge_cmd.py`: expect F1 and F2 unchanged; if a path is already stored, part of G1 has landed elsewhere, so stop and report.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Case bans: no change under `src/superclaude/cli/reflect/` or the reflect skill; edit `src/superclaude/`, never `.claude/` (run `make sync-dev`); rebase onto `origin/integration` before pushing; pass `--repo IronbellyOrg/IronClaude` on every `gh` call and no Orca `--issue` or `--pr` flags; no comment or dependency edge on #550, #549, #520, #487, #877, #733, #734 or #890.
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** The size estimates. Whether the stoprule digest field that RP-5 adds needs a path too. How pr-submit stores the outside reviewers' findings between rounds (not read).

## [/AGENT]

<!-- issue-template: standard -->
