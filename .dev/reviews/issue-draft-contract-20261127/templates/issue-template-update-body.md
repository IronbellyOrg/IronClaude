## [HUMAN]

**TL;DR.** We turned the layout of [issue 918](https://github.com/IronbellyOrg/IronClaude/issues/918) into three reusable issue templates (Full, Standard, Lite), so a person or an agent can file a decision-bearing issue the same way every time. Today the repo has only two four-heading stubs for this (`ISSUE-BACKLOG.md` and `ISSUE-HANDOFF.md`). **The owner answered all 5 decisions on 2026-11-27 (table below); the repo change itself still waits for a typed go.** Nothing is installed, replaced or changed; every template is posted as a comment on this issue. Sub-issue [#923](https://github.com/IronbellyOrg/IronClaude/issues/923) defines the complexity factors that will choose the tier (answer to D2).

**Decisions: 0 open, 5 answered.** Reply codes were answered in chat, one per message. Every pick is the agent's suggestion; only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D1 | Which existing template does the new family replace? | `D1-a`: Lite replaces `ISSUE-BACKLOG.md` in place (the handoff stub gets the same change under its own last heading); Standard and Full are added as new files. `D1-b`: Full replaces `ISSUE-BACKLOG.md` and the pinned test changes. `D1-c`: leave the repo as it is. | `D1-a`, because Lite needs no test change and the two pinned files keep their job (Inference) | ANSWERED 2026-11-27: "D1-a" (Owner answer) |
| D2 | How does an agent pick a tier? | `D2-a`: by the number of decisions: none or one, Lite; two to five, Standard; more, or any decision that needs its own card, Full. `D2-b`: only when the owner names a tier. `D2-c`: leave rule 10 as it is. | `D2-a` (Agent triage: a proposed rule; the numbers have no data behind them) | ANSWERED 2026-11-27 with own wording (Owner direction): tier by complexity as well as scope, not by count; ten ultra simple decisions need no template, one ultra complex decision needs Full; the factors are to be defined, as a reusable evaluator for bugs, features, tasks, decisions and questions, in sub-issue #923. This replaces `D2-a`. Until the factors exist, an agent asks the owner which tier to use |
| D3 | What marker closes Standard and Full? | `D3-a`: keep `<!-- sc:issue:create template=issue-standard -->` (the `/sc:issue` namespace). `D3-b`: a neutral marker such as `<!-- issue-template: standard -->`. `D3-c`: no marker. | `D3-b`, because these files are filed under rule 10, not by `/sc:issue` (Inference) | ANSWERED 2026-11-27: "D3-b" (Owner answer), on condition that it causes no conflict with `/sc:issue`; checked, see fact F8; applied in the v2 templates |
| D4 | Do the templates name the repo? | `D4-a`: the literal fork name `IronbellyOrg/IronClaude`, and never the upstream name. `D4-b`: placeholders for both names, reusable in other repos. `D4-c`: leave the Full skeleton as written (placeholders). | `D4-a`, because the repo rules forbid any use of the upstream repo (Inference) | ANSWERED 2026-11-27 with own wording (Owner answer): the templates will be used in other repos (Coder, IronOrca and others), so the repo name is a placeholder, and the upstream name is never referenced. Applied in the v2 templates |
| D5 | Where do Full's decision cards live? | `D5-a`: in the first comment, as in issue 918. `D5-b`: in the body (limit risk). `D5-c`: no cards; use Standard's rows. | `D5-a`, because 918's body reached 64,938 of 65,536 characters before the cards moved (Inference, from fact F7) | ANSWERED 2026-11-27: "D5-a" (Owner answer) |

*Written 2026-11-27 by the coordinator session (an AI agent) with four drafting agents.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-11-27, UTC), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: Three templates exist and are posted below as comments: Full (body plus cards comment), Standard, Lite.
- G2: Now that D1 to D5 are answered, the repo changes are made once, with every pinned test and doc updated on purpose, after the owner's typed go.
- N1: Do not replace, install or edit any template in the repo before that typed go.
- N2: Do not edit `issue-bug-*` or `issue-feature-*` (the `/sc:issue` templates), `~/.claude/` copies or `.claude/` mirrors.

**Facts** (re-run the command; "volatile" can change within hours).

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | `ISSUE-BACKLOG.md` and `ISSUE-HANDOFF.md` have four `##` headings each; only the last differs ("Pick-up note" against "Who it is for") | VERIFIED | `grep -n '^## ' src/superclaude/core/ISSUE-BACKLOG.md src/superclaude/core/ISSUE-HANDOFF.md` |
| F2 | A test pins exactly those four headings and a non-blank line under each, and pins rule 10's wording | VERIFIED | `sed -n 38,75p tests/cli/test_issue_body_templates.py` |
| F3 | The installer ships both files, and a test pins the shipped set | VERIFIED | `grep -n 'ISSUE-' src/superclaude/cli/install_core.py` and `grep -n KNOWN_CORE_FILES tests/cli/test_how_we_work_install.py` |
| F4 | In `/sc:issue`'s templates the complex version only adds a block of sections (bug: 8, feature: 8); simple is 75% (bug) and 69% (feature) of complex by bytes | VERIFIED | `diff src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md` and `wc -c` on the four files |
| F5 | Sizes after the owner's answers (v2): Full 26,694 characters including a fill guide, Standard 4,687, Lite 1,151 | VERIFIED, volatile | `wc -m` of `T0-skeleton.md`, `T1-standard.md`, `T2-lite.md` in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reviews/issue-draft-contract-20261127/templates/v2/` (local, untracked); the comments below hold the same text |
| F6 | Standard as drafted would fail F2's pin if it replaced a pinned file (it adds `##` tag headings and leaves a blank line under its titles); Lite passes the same check | VERIFIED (F2's heading and blank-line logic re-implemented and run on both files, then on `ISSUE-BACKLOG.md` as a control; not the repo test itself) | `grep -n '^#' T1-standard.md T2-lite.md` in the folder named in F5 |
| F7 | Issue 918's body was 64,938 of 65,536 characters before its cards moved to a comment; it is 49,835 now | VERIFIED, volatile | `gh issue view 918 --repo IronbellyOrg/IronClaude --json body --jq '.body\|length'` |
| F8 | A neutral marker `<!-- issue-template: standard -->` conflicts with nothing in `/sc:issue`: the skill, the watcher and the pipeline match exact marker strings in comments (`sc:issue:claim`, `accuracy-check`, `create-review`, `result`, `sc:stage:plan`), and the `sc:issue:create template=<stem>` marker is read only by tests for the four `/sc:issue` body templates. Hazard to avoid: a comment that contains the literal `<!-- sc:issue:claim -->` would be taken for a finished claim by the watcher and edited by the claim step | VERIFIED (grep of `src/`, `refs/claim.md:30`, `predicates.py:14`; no `/sc:issue` run) | `grep -rhoE '<!-- sc:issue:[a-z-]+' src --include=*.py --include=*.md \| sort \| uniq -c` |

## What was tried

- **Tried and wrong.** The first Standard draft used `##` tag headings and blank lines under titles, which breaks the pinned four-heading test if the file replaces a pinned one (F6). It is kept as written because under `D1-a` Standard is a new, unpinned file.
- **Rejected.** Replacing `issue-bug-complex` or `issue-feature-complex`: they are generated by `/sc:issue --create`, use the fixed phrase "Not known yet" instead of `N/A: reason`, and are pinned by `tests/skills/test_issue_protocol.py` (VERIFIED by reading the tests and templates).
- **Proposed.** `D1-a`: Lite replaces the backlog stub in place; Standard and Full are new core files; rule 10 picks a tier by complexity and scope once #923 defines the factors (D2; until then the agent asks the owner); the markers are neutral (D3-b) and the templates name no upstream repo (D4); about 6 files change plus tests and docs. The proposed updates to the four `/sc:issue` bug and feature templates and the judge review are posted as comments below; they are separate from this change. Drawback: more files for rule 10 to choose among, and rule 10's pinned wording must change on purpose. Rollback: revert the one commit; no state or data is touched.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: `integration` (the repo `CLAUDE.md`; issue 918 card D4 still asks the owner). Allowed files: N/A: set after D1. Likely: `src/superclaude/core/ISSUE-BACKLOG.md`, `src/superclaude/core/ISSUE-HANDOFF.md`, new files beside them, `src/superclaude/cli/install_core.py`, rule 10 in `src/superclaude/core/CLAUDE.md`, `tests/cli/test_issue_body_templates.py`, `tests/cli/test_how_we_work_install.py`, `docs/testing/v5.0.0/user/D05-routing-core-files-issue-templates.md`, `docs/developer-guide/technical-architecture.md`.
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reviews/issue-draft-contract-20261127/template-research.md`: the 14 templates and sources the layout comes from. Local, untracked.
- Related: [#918](https://github.com/IronbellyOrg/IronClaude/issues/918) (the issue the layout was taken from; open; its decisions D1 to D4 are separate from these). [#923](https://github.com/IronbellyOrg/IronClaude/issues/923) (sub-issue; open; defines the complexity factors, the reusable evaluator, and tests the Review Panel and Jev for it). [#721](https://github.com/IronbellyOrg/IronClaude/issues/721) (open; claim complexity estimates; overlaps #923).

## Done when

- [x] The owner has answered D1 to D5 in chat (2026-11-27).
- [ ] Sub-issue #923 has produced the complexity factors, and the tier rule is written in terms of them.
- [ ] Pins changed on purpose and passing: `uv run pytest tests/cli/test_issue_body_templates.py tests/cli/test_how_we_work_install.py tests/commands/test_issue_command.py tests/skills/test_issue_protocol.py -v`.
- [ ] `make sync-dev` then `make verify-sync` are clean, and only the allowed files changed: `git diff --cached --name-only`.
- [ ] A blind agent fills Lite and Standard from a sample case without help, and the result keeps every heading.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Three templates are drafted and posted below; nothing is installed or replaced. D1 to D5 are answered (see the table). Your first output is a short plan for the repo change under `D1-a`, in plain English, with evidence from "What was tried". Change no file until the owner gives a typed go in chat. Do not redo the investigation; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `grep -n '^## ' src/superclaude/core/ISSUE-BACKLOG.md src/superclaude/core/ISSUE-HANDOFF.md`: four headings each, as F1.
2. `uv run pytest tests/cli/test_issue_body_templates.py -q`: expect a pass today; a failure means a template changed.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- You would edit `~/.claude/` files, stage anything under `.claude/`, or touch the `/sc:issue` bug and feature templates.
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** the repo test was not run against a replaced file (F6 re-implements its logic; the four test files pass today, 266 tests); whether `plugins/` mirrors the core files; whether `/sc:issue` should ever consume Standard or Full; any tier rule, until #923 defines the factors.

## [/AGENT]

<!-- issue-template: standard -->
