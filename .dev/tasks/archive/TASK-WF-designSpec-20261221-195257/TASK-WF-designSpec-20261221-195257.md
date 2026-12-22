---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-designSpec-20261221-195257
version: "1"
priority: Medium
created_date: "2026-12-21"
---

# Roll out the reviewer-first pull request template (issue 1436)

Source: ./source.md
Goal: The repository's pull request template is the reviewer-first layout plus a section for how the change meets the issue's acceptance criteria, one small test pins its headings, the contributing guide shows the new sections, and the open review findings on the research files of pull request 1435 are repaired or answered, with every file and gate named in the design.

## Constraints

- Settled decisions: the owner ruled "4. Recommendations approved" on 2026-12-21, so the saved reviewer-first diff is applied, the "Look at first" field stays, one heading test is added, the guide example is updated, and making `/sc:pr-submit` fill the template is a separate issue the coordinator files and is not part of this plan.
- Verbatim texts (the acceptance-criteria block, the heading test, the guide example and the thread replies) are in `.dev/brainstorms/20261221-191444-pr-template-rollout/merged-requirements.md`; section names are given in each task. Interfaces, edit points and gates are in `./source.md`.
- `RP` means `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts`. Commands below spell the full path out.
- Allowed files: `.github/PULL_REQUEST_TEMPLATE.md`, `tests/core/test_pr_template_headings.py` (new), `docs/developer-guide/contributing-code.md`, and under `RP`: `template-checks-tools/t10facts.sh`, `measurements-tools/count.py`, `renderings/tools/render.py`, `renderings/tools/validate.py`, `renderings/tools/write_readme.py`, `renderings/README.md`, `variants/variant-c-reviewer-first.md`, `renderings/large-variant-c.md`, `renderings/pr951-variant-c.md`, `renderings/small-variant-c.md`, `recommendation-tools/build_recommendation.py`, `recommendation.md`, plus `measurements-tools/counts.json` only when the recount rule below runs. Written but not part of the pull request: `.dev/issues/1436/thread-answers.md` and `.dev/issues/1436/pr-body.md`.
- Forbidden: `/sc:pr-submit` (`src/superclaude/commands/pr-submit.md`), `CLAUDE.md`, anything under `.claude/`, `RP/template-checks-tools/t10check.sh`, `RP/measurements.md`, the two existing template tests, and any post, comment, reply or thread resolution on pull request 1435. This plan makes no commit, push or pull request; those steps follow the launch prompt of this worktree after the plan is done.
- Never run, because each overwrites recorded research output: `RP/template-checks-tools/t10build.sh`, `t10check.sh`, `t10verify.sh`, `RP/recommendation-tools/build_recommendation.py`, bare `RP/measurements-tools/count.py`, bare `RP/renderings/tools/render.py` and `RP/renderings/tools/write_readme.py`. The only exceptions are the named runs in Tasks 6, 7, 8 and the recount rule of Task 7.
- Stop rule for the research chain (Tasks 6 to 9): stop and use the fallback when the trial run changes any file, when the per-file line-count gate of Task 7 or Task 8 shows anything else than its expected numbers, or when a recount moves a number that `RP/measurements.md` or `RP/recommendation.md` cite (that last case ends with a `DECISION NEEDED:` line and no edit of those two files). Fallback: restore every touched research file with `git checkout --` on its path, leave `render.py`, `validate.py`, the variant C file, the three renderings, `build_recommendation.py` and `recommendation.md` unchanged, keep only the `PLAN` path fix in `write_readme.py`, and write the answers for T1, T2 and T7 in `thread-answers.md` from the fallback drafts in the merged requirements section "Stop rule and fallback", each opened with one sentence saying the fix was attempted, what stopped it, and that the issue's strict-check step is therefore open. Never answer silently.
- Commands use literal paths and no shell variables. Python runs use `uv run python`. Temporary files live at literal `/tmp/t1436*` names and are removed afterwards. `gh api` is not used.

## Phase 1: Template, guard test and guide example

## Task 1: Write the heading test and record the red baseline

Create `tests/core/test_pr_template_headings.py` with exactly this content (it is the merged requirements section "Heading test specification"; the iterator idiom checks order, the first assertion keeps the reviewer-first headings on top):

```python
"""The PR template keeps the reviewer-first headings, in this order (issue 1436)."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEMPLATE = (ROOT / ".github" / "PULL_REQUEST_TEMPLATE.md").read_text(encoding="utf-8")
WANTED = [
    "Scope in one line",
    "Look at first",
    "Changed areas",
    "Verification",
    "How this meets the acceptance criteria",
    "Related Issues",
    "Changes",
]


def test_reviewer_first_headings_appear_in_order() -> None:
    headings = [x[3:].strip() for x in TEMPLATE.splitlines() if x.startswith("## ")]
    assert headings[:4] == WANTED[:4], headings
    found = iter(headings)  # `in` on an iterator consumes it, so this checks order
    assert all(heading in found for heading in WANTED), headings
```

Before any template edit, on the untouched tree: run `uv run pytest tests/core/test_default_branch_agreement.py tests/core/test_pr_template_launch_contexts.py -q` and save its output to `./artifacts/t1-baseline.log`; run `uv run pytest tests/core/test_pr_template_headings.py -q` and save its output to `./artifacts/t1-red.log`. Then run `uv run ruff format tests/core/test_pr_template_headings.py`. Source: `./source.md` sections 2.1 and 2.2.

Covers: REQ-1436002

Acceptance criteria:
- `tests/core/test_pr_template_headings.py` exists with exactly one test function and passes `uv run ruff check tests/core/test_pr_template_headings.py` and `uv run ruff format --check tests/core/test_pr_template_headings.py`.
- `./artifacts/t1-red.log` shows the new test failing on the old template at the first assertion, with the old heading list starting at `Summary`: the heading test fails on the old template.
- `./artifacts/t1-baseline.log` records whether the two existing template tests pass on the untouched tree; a failure that already exists is reported there and never fixed by editing those tests.
- `git diff --stat origin/integration -- tests/core/test_default_branch_agreement.py tests/core/test_pr_template_launch_contexts.py` prints nothing.

## Task 2: Apply the saved diff and add the acceptance-criteria section to the template

Depends on: Task 1

Edit `.github/PULL_REQUEST_TEMPLATE.md` in two steps. First apply the saved diff, which touches only this file: `patch -p0 .github/PULL_REQUEST_TEMPLATE.md < .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommended-template.diff` (a dry run with `--dry-run` exits 0 on today's template; if the real run refuses, make the same edits by hand with the Edit tool and rely on the exact diff check below). Second, insert, between the blank line after the Verification table and the line `## Related Issues`, the seven-line block of the merged requirements section "Template specification", Step B, copied character for character from that file (the comment line holds an example id, so copy it, do not retype it). The seven lines are: the heading line `## How this meets the acceptance criteria`; a blank line; one HTML comment line that tells the author to write one row per acceptance criterion quoted as the issue writes it, defines Met as `yes`, `partly` or `no`, says a `partly` or `no` row means the Related Issues section below uses a non-closing reference, gives the one-line not-applicable form, and says to paste no review results or check status; the table header `| Criterion | Met | Where shown, or why not |`; the rule line `|---|---|---|`; the empty row `| | | |`; and a final blank line.

Resulting level-two headings, in order: Scope in one line, Look at first, Changed areas, Verification, How this meets the acceptance criteria, Related Issues, Changes, Skill command or agent changes (not available yet), Checklist, Screenshots (if applicable), Notes. The block holds no checklist line and no `rebased onto` text, so both existing tests keep reading their lines. Source: `./source.md` section 2.1.

Covers: REQ-1436001, REQ-1436002

Acceptance criteria:
- `git diff --numstat origin/integration -- .github/PULL_REQUEST_TEMPLATE.md` prints `32	10`, and the exact check passes: `mkdir -p /tmp/t1436/.github`, then `git show origin/integration:.github/PULL_REQUEST_TEMPLATE.md > /tmp/t1436/.github/PULL_REQUEST_TEMPLATE.md`, then `patch -d /tmp/t1436 -p0 < .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommended-template.diff`, then `diff /tmp/t1436/.github/PULL_REQUEST_TEMPLATE.md .github/PULL_REQUEST_TEMPLATE.md` prints one hunk whose seven added lines are the block, then `rm -r /tmp/t1436`: the template differs from the saved diff only by that block.
- `grep -n '^## ' .github/PULL_REQUEST_TEMPLATE.md` prints the eleven headings above in order, with the new section fifth.
- Each of `grep -c '^- \[ \] Launch contexts:' .github/PULL_REQUEST_TEMPLATE.md`, `grep -c '^- \[ \] Any changed command that reads live Orca or ledger data' .github/PULL_REQUEST_TEMPLATE.md` and ``grep -c 'rebased onto `origin/' .github/PULL_REQUEST_TEMPLATE.md`` prints 1.
- `uv run pytest tests/core/test_default_branch_agreement.py tests/core/test_pr_template_launch_contexts.py tests/core/test_pr_template_headings.py -q` passes in full: the template tests pass and the heading test passes on the new template.
- `make lint`, `make verify-sync` and `uv run pytest tests/core -q` pass.

## Task 3: Replace the example in the contributing guide

Edit `docs/developer-guide/contributing-code.md`, section "Pull Request Template" (heading at line 219; read the lines first). Keep the blockquote sentence at line 221. Replace only the old fenced example block (it starts with `## Description` and holds `Type of Change`; lines 223 to 243) with the block below, then add after its closing fence one line: `The example stops at Changes; the skill, command or agent section, the checklist, Screenshots and Notes follow as in the template.` (merged requirements, section "Contributing guide specification"; use a four-backtick outer fence when editing so the inner fence survives):

````markdown
```markdown
# Pull Request

## Scope in one line

Show the new pull request template sections in the contributing guide example.

## Look at first

docs/developer-guide/contributing-code.md, section Pull Request Template: the example block.

## Changed areas

| Area | Files or directories | What changed |
|---|---|---|
| docs | docs/developer-guide/contributing-code.md | Example block rewritten for the new template |

## Verification

| Check | Result | Label | Evidence or reason |
|---|---|---|---|
| The example's headings equal the template's first seven | ran | VERIFIED | diff of the two heading lists printed nothing |
| uv run pytest tests/core -q | not applicable | VERIFIED | Docs-only change; no test reads this file |

## How this meets the acceptance criteria

| Criterion | Met | Where shown, or why not |
|---|---|---|
| The guide example shows the new sections | yes | contributing-code.md, section Pull Request Template |

## Related Issues

Closes #N

## Changes

- Rewrote the example block to follow the new template.
```
````

Acceptance criteria:
- `grep -n 'Type of Change' docs/developer-guide/contributing-code.md` prints nothing, and `grep -c 'The example stops at Changes' docs/developer-guide/contributing-code.md` prints 1.
- The heading check prints nothing from `diff`: `sed -n '/^### Pull Request Template/,/^### Code Review Process/p' docs/developer-guide/contributing-code.md | grep '^## ' > /tmp/t1436-guide.txt`, then `grep '^## ' .github/PULL_REQUEST_TEMPLATE.md | head -7 > /tmp/t1436-tmpl.txt`, then `diff /tmp/t1436-guide.txt /tmp/t1436-tmpl.txt`, then `rm /tmp/t1436-guide.txt /tmp/t1436-tmpl.txt`: the guide example shows the new sections in template order.
- Line 221 of the guide is unchanged and `git diff --stat -- docs/developer-guide/contributing-code.md` shows that one file only.

## Phase 2: Research helper and count self-test

## Task 4: Remove the copy from /tmp in the t10facts.sh helper

Edit `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/template-checks-tools/t10facts.sh`. Delete line 29, the line that copies `t10build.sh`, `t10check.sh`, `t10verify.sh` and `t10facts.sh` from `/tmp/reflect-961/` into the package (a rerun would overwrite the repaired helpers with stale copies; `/tmp/reflect-961` no longer exists). Drop the words `, and keep the scripts in the package` from the comment on line 2. Keep line 4 (it reads the throwaway build copy that `t10build.sh` makes, which is not a copy of scripts) and keep line 30 (the `ls`). Do not run the script. Source: `./source.md` section 2.8, first bullet.

Covers: REQ-1436003

Acceptance criteria:
- `grep -n 'cp /tmp\|/tmp/reflect-961' .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/template-checks-tools/t10facts.sh` prints nothing: the helper no longer copies from `/tmp`.
- `bash -n .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/template-checks-tools/t10facts.sh` exits 0, and `git diff --numstat -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/template-checks-tools/t10facts.sh` prints `1	2`.

## Task 5: Add a read-only --selftest to count.py

Edit `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/measurements-tools/count.py` (82 lines today). Do not change `lookup()` (line 42), `count()` (line 48) or `main()` (line 72). Add `import sys` at the top. Add `selftest()` returning an integer exit code: assert `lookup(["# a", "x", "## b", "y"], 4) == 2`, `lookup(["x"] * 40, 40) == 0` and `lookup(["x"] * 81, 81) == 2` (derived from `jumps + scrolls` with `SCREEN = 40`; run the function once to confirm each value before asserting it); then load `counts.json` from the folder of the script in read mode, build the same twelve `(sample, variant)` pairs in the same order as `main()` (samples `pr951`, `small`, `large`; variants `incumbent`, `variant-a`, `variant-b`, `variant-c`) and require `count(s, v) == row` for each (dict equality; JSON null equals None); print one line per mismatch; return 1 on any mismatch, else 0. In the `if __name__ == "__main__":` block, when `"--selftest" in sys.argv` print `SELFTEST OK` or `SELFTEST FAILED` and `sys.exit` with the code, otherwise call `main()` as today, so self-test mode never writes `counts.json`. Source: `./source.md` section 2.3.

Covers: REQ-1436003

Acceptance criteria:
- `uv run python .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/measurements-tools/count.py --selftest` prints `SELFTEST OK` and exits 0 on the untouched renderings, and `git status --short -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/measurements-tools/counts.json` prints nothing: the counter has a test of its lookup and count calculations that writes nothing.
- A mismatch found here, before any re-render, is a research finding: stop and report it, never regenerate `counts.json`.
- `git diff -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/measurements-tools/count.py` shows only the added import, the added function and the changed bottom block.
- Start state: none, reads no runtime id at start: .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/measurements-tools/count.py:72

## Phase 3: Strict Verification rule and regeneration

## Task 6: Make the Verification rule strict in the renderer and validator, and fix variant row 4.7

Depends on: Task 5

Work in `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/` (called `RP` here). Step zero, before any edit: run `uv run python .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render.py` once on the untouched tree (the trial run), then `git status --short -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings` must print nothing; save the output to `./artifacts/t6-probe.log`. If it prints anything, restore that folder with `git checkout --` and use the fallback of the Constraints. Also confirm `grep -rn 'reported' .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/samples` prints only `small-facts.md:38`.

Then make these edits, and no others:
- In `RP/renderings/tools/validate.py`: at line 139 change the word `reports` in the done-word list to `report(?:s|ed)`; at line 142 change `want = ("not known", "not known")` to `want = ("not run", "UNVERIFIED")`. Leave `WORDS` (line 27) and the bare `not known` return at lines 99 and 100 alone, because prompt fields such as `Look at first` keep a bare `not known` (decision D3-a). In `selftest()` (starts line 305; the cases list is built at lines 315 to 344 and its loop handles tuple payloads) add one case before the loop: read `large-variant-c.md` from `REND`, replace the first line that contains `| not run | UNVERIFIED |` with that line carrying `| not known | not known |`, and append `("a variant C verification row with a bare not known result", ("large", "variant-c", txt))`; it must be CAUGHT.
- In `RP/renderings/tools/render.py`: at line 177 make the same word-list change; at line 180 the unconditional `result, label = "not known", "not known"` becomes `result, label = ("not run", "UNVERIFIED") if with_label else ("not known", "not known")`. The function `verification_rows(sh, with_label)` (line 169) is called by `render_c` at line 305 with `True` and by `render_b` at line 287 with `False` for the variant B expanded-path matrix, so the condition keeps variant B output unchanged (correction found while grounding this plan; see `./artifacts/codegraph-grounding.md`).
- In `RP/variants/variant-c-reviewer-first.md` replace line 51 (row 4.7; read it first) so its claim reads `Issue 956 is the separate formatter report, and this variant ships no formatter`, keeping the rest of the row (evidence cell `./artifacts/baseline.md:59`). The line sits above the template marker at line 58, so no rendering body or count moves.

Do not run the validator self-test or the renderer again in this task: the new case needs the re-rendered files of Task 7. Source: `./source.md` sections 2.4 and 3.

Covers: REQ-1436003

Acceptance criteria:
- `./artifacts/t6-probe.log` shows an empty `git status` for the renderings folder after the trial run, so the renderer reproduces the committed files.
- `uv run python -c "import ast; ast.parse(open('.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/validate.py').read()); ast.parse(open('.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render.py').read())"` exits 0.
- `grep -n 'report(?:s|ed)' ` over the two scripts prints one hit in each, and `grep -nE '(want = \(|result, label = )"not known"'` over the two scripts prints nothing: the strict check rejects a bare not known in a Verification row of variant C.
- `git diff -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/variants` shows only the lines named above, and `git diff --numstat` for the variant C file prints `1	1`.

## Task 7: Re-render the variant C samples once, validate, and check each file

Depends on: Task 6

Run `uv run python .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render.py` once. Then check the per-file line counts: `git diff --numstat -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings` must print exactly three lines and no other, `7	7` for `large-variant-c.md` (six Verification rows plus the header line, which carries the first twelve characters of the variant file's sha256), `2	2` for `pr951-variant-c.md` (one row plus the header) and `3	3` for `small-variant-c.md` (two rows plus the header; the row whose sheet text says `reported with drift` becomes `ran` and `INFERRED`, the other `not run` and `UNVERIFIED`). Read `git diff` of each of the three files once: only the header hash and the Result and Label cells of Verification rows may differ. No variant B file may change. Then run `uv run python .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/validate.py`, the same with `--selftest`, and `uv run python .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/measurements-tools/count.py --selftest`; save the three outputs to `./artifacts/t7-validate.log`. Recount rule: only if the count self-test prints a difference, run bare `uv run python .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/measurements-tools/count.py` once; if any number that `RP/measurements.md` or `RP/recommendation.md` cite moves, stop with a `DECISION NEEDED:` line and edit neither file. Any other deviation: use the fallback of the Constraints. Source: `./source.md` sections 2.4, 2.5 and 3.

Covers: REQ-1436003

Acceptance criteria:
- The `git diff --numstat` of the renderings folder prints exactly `7	7`, `2	2` and `3	3` for the three variant C files and nothing else; `git status --short` shows no variant A, B or incumbent rendering changed.
- `validate.py` prints `FAILURES: 0`, `validate.py --selftest` prints `SELFTEST OK missed=0` with the new case counted as caught, and `count.py --selftest` prints `SELFTEST OK`, all saved in `./artifacts/t7-validate.log`: no count moved.
- `git status --short -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/measurements-tools/counts.json` prints nothing unless the recount rule ran.

## Task 8: Regenerate the README from its generator and fix its stale paths

Depends on: Task 7

Edit `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/write_readme.py`: change `PLAN` at line 9 so its path points into the `done` folder of `.dev/tasks` instead of the `to-do` folder (the package moved there; the file name and the `:116` suffix stay), and (only when Task 7 did not fall back) replace the claim text of row 2.5 on line 22 with: `In variant C a row of the verification table gets the result not run and the label UNVERIFIED when its sheet row says marked not run or says nothing about a check, and the result ran and the label INFERRED when its sheet row reports a check as done`. Then save the validator and self-test outputs to literal temporary files: `uv run python .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/validate.py > /tmp/t1436-val.txt` and the same with `--selftest > /tmp/t1436-self.txt`, run `uv run python .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/write_readme.py /tmp/t1436-val.txt /tmp/t1436-self.txt` once (the script takes the last line of each file for README rows 3.1 and 3.2, which do not change), remove the two temporary files, and run `validate.py` once more because it checks the README against the plan text. Source: `./source.md` section 2.6.

Covers: REQ-1436003

Acceptance criteria:
- `git diff --numstat -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/README.md` prints at most `5	5` (rows 1.1 to 1.4 and row 2.5; `4	4` when the fallback left row 2.5 alone). If it prints more, restore the README with `git checkout --` and apply the same line edits by hand.
- `grep -n 'tasks/to-do' .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/README.md .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/write_readme.py` prints nothing: the stale path is gone from the README and from its generator.
- The second `validate.py` run prints `FAILURES: 0`.

## Task 9: Change the one sentence about the rule in the recommendation pair

Depends on: Task 8

Edit by hand, never by running the builder. In `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommendation-tools/build_recommendation.py` (row 4.10, line 102) and in the matching row 4.10 of `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommendation.md`, replace the words `INFERRED when the sheet reports a check as done, and not known otherwise` with `and INFERRED when the sheet reports a check as done`, and the words `labelled UNVERIFIED when its sheet row says marked not run,` with `labelled UNVERIFIED when its sheet row says marked not run or says nothing about a check,` (read both lines first; keep the closing reason `because the author of a rendering did not run the checks`). Skip this task entirely when Task 7 fell back. Also run `grep -n 'not known otherwise' ` over `RP/recommendation.md` and `RP/measurements.md` and list any other sentence that still describes the old rule in `./artifacts/t9-leftovers.md`, editing neither `measurements.md` nor any other sentence. Source: `./source.md` section 2.7.

Covers: REQ-1436003

Acceptance criteria:
- `git diff --numstat` prints `1	1` for `build_recommendation.py` and for `recommendation.md`, and the builder was not run (no other line of `recommendation.md` changed).
- `grep -c 'and not known otherwise'` over both files prints 0, and the row now reads the same rule as README row 2.5.
- `./artifacts/t9-leftovers.md` lists every remaining sentence about the old rule that was left for the coordinator, or says none was found.

## Phase 4: Hand-off material

## Task 10: Write the answers for the coordinator and check the final scope

Depends on: Task 9

Create `.dev/issues/1436/thread-answers.md` with exactly seven level-two headings, one per open review thread of pull request 1435, each holding the thread's file and line, its disposition and the reply text; write no other level-two heading. Use the replies of the merged requirements section "Review thread dispositions" (T1 `validate.py:142`, T2 `render.py:177`, T3 `count.py:42`, T4 `t10check.sh:23`, T5 `t10facts.sh:29`, T6 `renderings/README.md:7`, T7 `variants/variant-c-reviewer-first.md:51`). Dispositions after this plan: T1, T2, T3, T5, T6, T7 fixed; T4 answer only, with this reply and the instruction that the coordinator runs `git show --stat a8a873b 71a0ad6` first to confirm which commit holds which fix: `The path at line 15 and exit $RC were fixed in a8a873b and 71a0ad6. No test of the rejected path is added: the script is a one-time research step that reads a /tmp working folder built by t10build.sh and rewrites the saved diff at line 11, so a test would need a throwaway fixture for a script that should not be rerun. The rejected path passes the exit code of the diff check through line 23. Once the pull request for issue 1436 merges, the saved diff no longer applies to the template, so a rerun would take that path.` Fixed entries use one or two sentences starting with `Fixed:` and naming the change made. When Task 7 fell back, the T1, T2 and T7 entries use the fallback drafts and the opening sentence of the Constraints instead. After the seven entries add plain text naming the stale copies no thread named and left unchanged: `RP/retries/T8/artifacts-2/renderings/*-variant-c.md` (old hash), and `RP/baseline.md` line 59 and `RP/measurements-tools/procedure.md` (they cite the old `to-do` path). Do not stage this file and post nothing on pull request 1435. Then run the final gates: `make lint`, `make verify-sync` and `uv run pytest tests/core -q`, and compare `git status --short` with the allowed list of the Constraints. Source: `./source.md` section 2.8.

Covers: REQ-1436003, REQ-1436004

Acceptance criteria:
- `grep -c '^## ' .dev/issues/1436/thread-answers.md` prints 7, six entries start their reply with `Fixed:` (or the fallback entries say a fix was attempted and open), and the T4 entry holds the drafted reply and the `git show --stat` instruction: every review thread is answered or fixed.
- `make lint`, `make verify-sync` and `uv run pytest tests/core -q` each exit 0: tests, lint and sync pass.
- `git status --short` lists only paths of the allowed list in the Constraints (the two files under `.dev/issues/1436/` are the only extra paths and stay unstaged), and `git diff --name-only` for `t10check.sh`, `measurements.md`, `CLAUDE.md` and everything under `.claude/` prints nothing: only the allowed files changed.

## Task 11: Write the pull request body for the submit step

Depends on: Task 10

Create `.dev/issues/1436/pr-body.md`, the body the submit step passes to `/sc:pr-submit --monitor 3 --head <branch> --title "..." --body "..."`, filled in the new template's own sections: `Scope in one line`, `Look at first` (the new acceptance-criteria section of `.github/PULL_REQUEST_TEMPLATE.md`), `Changed areas` (one row per first folder: `.github`, `tests`, `docs`, `.dev`), `Verification` (one row per command actually run in Tasks 1 to 10, with its real result, `ran` or `not run`, and a label), `How this meets the acceptance criteria` (one row per criterion of the issue, quoted as `.dev/issues/1436/criteria.md` writes it with its id, with Met `yes`, `partly` or `no` and where it is shown), `Related Issues`, and `Changes`. Name issue 1436 on exactly one line of the body: `Fixes IronbellyOrg/IronClaude#1436` only when every acceptance criterion is delivered once this pull request merges, otherwise `Refs IronbellyOrg/IronClaude#1436`; the criterion about the submit step itself counts as delivered by this pull request. Use none of the words close, closes, closed, fix, fixes, fixed, resolve, resolves or resolved anywhere else in the body (write settled or repaired instead), and the body states that automated pull requests do not fill the new section until the separate issue for making the submit path read the template ships. End the file with a line starting `After the submit step, the printed URL must start with https://github.com/IronbellyOrg/IronClaude/pull/`. This plan does not commit, push or open the pull request; the launch prompt of this worktree does, through `/sc:pr-submit --monitor 3`. Source: `./source.md` sections 5 and 6.

Covers: REQ-1436005

Acceptance criteria:
- `.dev/issues/1436/pr-body.md` exists, holds the seven sections above, and names issue 1436 on exactly one line, with `Fixes` or `Refs` chosen by the stated rule.
- `grep -n -i -E 'close|fix|resolve' .dev/issues/1436/pr-body.md` prints only that one issue line: the pull request body is ready for the submit step through `/sc:pr-submit --monitor 3`.
- The last line states that the printed pull request URL must start with `https://github.com/IronbellyOrg/IronClaude/pull/`, and the file is not staged.
