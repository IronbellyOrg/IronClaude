## Accuracy check for #1004

**Verdict:** out_of_date

Checked against `origin/integration` at ef96fe409, and the pull requests merged since the issue was opened (4 relevant of 48 returned, list truncated: no).

Most of this issue is already delivered. Merged PR 1035 put the stoprule command, skill, script, refs, finding-grader agent, plugin mirror, fixtures and tests into `src/superclaude/`. What remains is small: a G2 re-run plus a verdict check on the cap, a hit-justification note, the G-A gate run, and the close-out comment. The port list is not a code job for this step. RP-4's plan (PR 1067, open) sorts it into RP-5, RP-6, RP-9 and "stays in stoprule", so RP-7 owes none of those contracts.

Repo state read with `git show` and `git grep` on `origin/integration`. The tests were not run here (read-only job); the numbers below for test runs come from PR 1035's own body and are labelled that way.

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "the stoprule command, skill, script and `finding-grader` agent exist only as installed copies, not in the repo" | gone | PR 1035 (merge 5d5040099). In the repo: `src/superclaude/commands/spec-panel-stoprule.md`, `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md`, `.../refs/canaries.json`, `.../refs/rubric.md`, `.../scripts/stoprule.py`, `src/superclaude/agents/finding-grader.md`. Plugin mirror under `plugins/superclaude/` for all of them. |
| 2 | F2: "The repo has no stoprule files" | gone | Same paths; `git ls-tree` on origin/integration lists them. Also `docs/designs/spec-panel-stoprule.md`. |
| 3 | F3: "`stoprule.py` is about 2,050 lines" | still true | `git show origin/integration:src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py \| wc -l` prints 2050; PR 1035 says it is byte-identical to the archive. |
| 4 | F4: "Stoprule tests exist to be ported" (UNVERIFIED in the body) | changed: confirmed and already ported | `tests/skills/test_stoprule_script.py` (68 test functions) and `tests/skills/test_spec_panel_stoprule.py` (24 per PR 1035), plus fixtures `tests/skills/fixtures/stoprule/` (ctl-r1 and the Arm B base file). |
| 5 | G1: "Port the command, skill, `stoprule.py` and the `finding-grader` agent into `src/superclaude/` through the port list (`findings.md:516-546`)" | changed: the four artifacts are in; the port list itself is a plan matter, not a copy job | Artifacts: PR 1035. Port list is `findings.md` lines 516-548 (list 1 has 11 contracts, list 2 has the excluded fix audit, list 3 is empty). Its own text says "Port" means moving a rule into the shared review stack, never copying a script, and the #549 plan owns it. RP-4's plan section 3 (PR 1067) assigns rows 1 and 2 to RP-5, 3 to RP-9, 4 and 5 to RP-5, 6 to 8 not ported, 9 to 11 to RP-6 (read on `origin/ironbelly/issue-1001`). None is assigned to RP-7. |
| 6 | G2: "Same sealed ledger gives the same computed verdict; review cap 3 equals spec-panel's cap" | mostly delivered, needs a re-run | Test `tests/skills/test_stoprule_script.py:1898-1993` loads fixture `ctl-r1` and compares to `review3-expected.json`. Script default `--cap` is 3 (`stoprule.py:1940`); cap sentence "at most 2 fix cycles (3 reviews)" at `stoprule.py:1153`; `tests/skills/test_spec_panel_stoprule.py:220` asserts the cap text is in the command. Equality with the shared cap (`cap_reviews`, `ledger.py:38`) is RP-5's test per RP-4's row 5, not a stoprule file change. |
| 7 | G3: "Every `src/superclaude` grep hit in installed primitives is justified" | partly delivered; the stoprule part is one hit | `git grep 'src/superclaude'` over commands, skills, agents, core and hooks on origin/integration: 50 files hit. Stoprule-related: one line, `src/superclaude/commands/spec-panel-stoprule.md:228` (reads `src/superclaude/examples/release-spec-template.md`). It is the same inherited line as today's `spec-panel` command; PR 1035 names it as owner choice (a) and a separate follow-up. `tests/skills/test_spec_panel_stoprule.py:319` pins that SKILL.md, rubric and agent contain none and the command has no more than the base. The other 49 files are not stoprule's and are outside the allowed file list. |
| 8 | "Allowed files: ... (new)" for the command, SKILL.md, refs/, stoprule.py, finding-grader.md, test_spec_panel_stoprule.py; "keep the diff under 3000 changed lines" | changed | All six already exist, so "new" is gone. PR 1035 also added the plugin mirror, `docs/designs/spec-panel-stoprule.md`, fixtures, `test_stoprule_script.py` and two edits to existing files (22 manifest paths). The list was written before that and is out of date. Any new RP-7 diff is tiny and falls inside the same files or `.dev/issues/1004/`. |
| 9 | Done when: "G-A baseline gate passes" (`make sync-dev`, `make verify-sync`, `make lint`, the pytest set, `grep -c "def test_"` at least 38) | still to run | `tests/cli/reflect/test_verdict_mapping.py` has 38 `def test_` on origin/integration (meets "at least 38"). RP-1's contract test `tests/cli/reflect/test_panel_contract_lint.py` now exists (PR 1055). PR 1035 reports `make sync-dev`, `make verify-sync`, `make lint` exit 0 at its own base, plus 3 known failing tests on a bare base, none from stoprule; the gate must be re-run on current integration. |
| 10 | Pick-up: "never claim this step while the step before it is open"; re-check 1: #1003 CLOSED | changed | #1003 is OPEN. The owner lifted the rule that a step waits for the one before it to close (note quoted in RP-4's plan, section 1). Not a problem for this claim. |
| 11 | Pick-up re-check 4: PR 953 and PR 951 "OPEN on 2026-12-01" | still true | Both still OPEN today (953 `IB-Lea/e3-313-local`, 951 `IB-Lea/e3-376-local`). If either merges, re-run G-A first. |
| 12 | Pick-up re-check 3: "cards D1 ... answered on #992" | still true | Issue body: D1 answered 2026-12-01 ("D1-a and add a note"). RP-4's plan section 2 repeats it. |
| 13 | "[HUMAN] ... Decisions: 0 open, 1 answered" | still true | Same D1 row. |
| 14 | "Rebase onto `origin/integration` before pushing; ... Never write a `src/superclaude/...` path as an instruction to read another primitive" | still true | Rule in repo `CLAUDE.md`. |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #1035 | Promote the stoprule variant | `src/superclaude/{commands,agents,skills}` stoprule files, `plugins/superclaude/` mirror, `tests/skills/test_spec_panel_stoprule.py`, `tests/skills/test_stoprule_script.py`, `tests/skills/fixtures/stoprule/`, `docs/designs/spec-panel-stoprule.md` | Delivers G1's artifacts, F2, F4 and most of the first Done-when item. Accepts the #520 conflict: stoprule's ledger and report do not map to the shared model. Defers the 14-case test matrix. |
| #1048 | Fold Diffgate contracts into the Review Loop | `src/superclaude/commands/spec-panel.md`, plugin mirror, `tests/skills/test_spec_panel_diffgate_fold.py` | Changes spec-panel's review-loop wording; the spec-panel side of "cap equals spec-panel's cap" must read this copy. Port-list rows 9 to 11 are now partly this work (RP-6 finishes them). |
| #1055 | RP-1 baseline gate and contract-version test | `tests/cli/reflect/test_panel_contract_lint.py`, evidence | The "plus RP-1's contract test once it exists" part of G-A now exists. |
| #1058 | RP-2 caller map and ledger glossary | `docs/reference/review-panel-callers.md` | Records stoprule as a sibling route that keeps its own sealed ledger and is not an adapter to `review-ledger/1`. |

### Open work, stated as facts

- RP-4's plan (PR 1067), RP-5's plan (PR 1068), RP-6's plan (PR 1070) and RP-3's inventory (PR 1064) are open; their files exist only on `origin/ironbelly/issue-1001`, `issue-1002`, `issue-1003` and `issue-1000`. RP-4's plan section 8 itself says RP-7's scope needs a check when claimed and that its gates still make sense as checks.
- The owner lifted the rule that a step waits for the one before it to close.

<!-- sc:issue:accuracy-check -->
