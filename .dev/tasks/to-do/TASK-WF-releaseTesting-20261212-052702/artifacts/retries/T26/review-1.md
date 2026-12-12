# t26 review (reviewer: independent, read-only)

Verdict: PASS (no blocking finding)

Diff: /tmp/rt-diffs/t26.diff, worktree release-testing-skill, branch clayphi/issue-1267-skill.

## Commands run
- `uv run pytest tests/skills/test_worker_contract.py -q`: 1301 passed.
- `uv run ruff check tests/skills/test_worker_contract.py`: all checks passed.
- `uv run ruff format --check tests/skills/test_worker_contract.py`: already formatted.

## Deliverables
- WORKER-CONTRACT.md never-as-worker sentence: `/sc:release-testing` added between `/sc:pm` and `/sc:sweep`. Present.
- `NEVER_AS_WORKER` tuple: entry added. Present.
- `RULE_PHRASES["never-as-worker"]`: the phrase text is identical to the contract text for the new name (same order, same punctuation). Test passes against the contract.
- Three docs: developer guide, user guide (orchestrator-mode.md) and the architecture doc all name the command. Architecture count: agent, closeout, coordinator, git, help, issue, pm, release-testing, sweep, swarm-wizard, worktrees = 11, plus pr-submit = 12. "12 entries" is correct (it was 10 + pr-submit = 11 before).
- Test not weakened: the only removed line in the test file is the old RULE_PHRASES line it replaces. No existing row removed, no assertion, regex or helper touched. No duplicate keys in WRITE_VERB_CLASSIFICATION (245 rows, 56 new, no dups). `test_classification_table_has_no_stale_entries` and `test_every_write_verb_hit_is_classified` both pass, so every new row hits the matcher and every hit in the skill is covered.
- No em or en dash in any added line (checked by script over the diff).

## Classification check (each row against the real source line and its context)
- Never-worker rows (true, each line really runs or describes a write):
  - promote.md:34 `gh pr close`, :35 `git push origin --delete` + `git worktree remove`, :36 `gh issue close` after a `gh api` list.
  - promote.sh:464 `gh pr merge`, :510 `git push origin X:refs/heads/BM`, :537 and :540 `git worktree add`, :572 `git push origin --delete`, :582 `git worktree remove`.
  - promote.sh comment lines 38 and 39 (name `git worktree add -b` and `gh pr merge`): never-worker is conservative and true.
  - Reason `_RT_REASON` (merge, close, branch push and checkout writes) is accurate for these.
- Read-only rows that run a call: file-tests.sh:332, 492, 760, 1073, 1089; promote.sh:263, 330, 346; record.sh:459, 506. I read the lines and their continuations: all are `gh api <path>` with no `-X`, `--method`, `-f`, `-F`, `--input`, or `gh pr list/view`. All are GETs, so `_RT_READ` is true. No write verb (push, merge, close, worktree add or remove, branch delete, issue close or edit, POST, PATCH) is classified read-only.
- Read-only comment rows (file-tests.sh 27/28/72/73/91/106/119/120/329, promote.sh 35/327, record.sh 47/62/63/64/121/122/123): the lines name only reads (`gh api user`, collaborators, issue-types, sub_issues, comments, git/ref, `gh pr list`). Context at file-tests.sh:66-75 confirms the only write of `open` is `gh issue create`, which is not named on a classified line. `_RT_COMMENT` is true.
- Read-only message rows (`refuse ... "gh api ... failed"`, `"gh pr view ... printed no JSON"`, `"gh pr merge $pr failed"`, `"gh pr merge $pr returned, but ..."`): each line is an error string or a jq check on a read result. The real merge is on its own never-worker row (promote.sh:464). True.
- SKILL.md:30 prose row: rule text that restricts `gh api` paths to `user` and `repos/<R>/`; true.
- Comparison with closeout rows: closeout rows classify even plain reads as never-worker. The new rows classify plain reads as read-only, which matches the file's own category definition and the existing rows (gh pr view reads are read-only elsewhere in the table). Not a defect.

## Findings

### Medium 1: two read-only rows hide a real `rmdir` and say "it runs nothing"
promote.sh:538 `{ rmdir "$WT"; refuse gh_failed "git worktree add failed for $BM"; }` and promote.sh:541 `{ rmdir "$WT"; refuse gh_failed "git worktree add -b $BM failed"; }` are classified `read-only` with `_RT_MESSAGE` ("error text ... it runs nothing"). Each line does run `rmdir "$WT"`, which removes the empty temporary folder the script made. It is not a git or gh write, and the matched verb is inside a string, so the category is not unsafe and not blocking. But the stated reason is false for these two lines, and the lines are reachable only in the failure branch of the `git worktree add` write. Suggested fix: classify both `never-worker` with `_RT_REASON`, or give them a reason that says the line removes only the script's own empty temp folder and then refuses.

### Note 1: the matcher does not see other writes of the skill
`gh issue create` (file-tests.sh:796, 1151), `gh issue comment` (record.sh:550), `git branch -D` (promote.sh:587) and `rmdir`/`rm` are outside `WRITE_VERB_RE`, so they have no rows. That is the matcher's design and the task forbids loosening it; no action here. The never-as-worker listing is what covers them.

### Note 2: architecture doc line 740 still has the old 6-name list
It sits in a dated snapshot section ("at :23") and is a historical record, not the current list. Left unchanged, correct.

## What I checked
The full diff; every matcher hit in the five skill files (re-derived with the same regex) against the 56 new rows; the source context around each real call; the matcher, category and POST-detection helpers; the closeout rows for precedent; the test diff for removed lines; duplicate keys; dash characters; the count in the architecture doc; test, ruff check and ruff format results.
