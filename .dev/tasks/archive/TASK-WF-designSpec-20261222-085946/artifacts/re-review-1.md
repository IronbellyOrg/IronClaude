review: 2 of 4

## Step 1: evidence block

BEFORE (baseline), changed lines, copied from /tmp/w13_rr1.diff:
- `< slug: TASK-WF-designSpec-20261222-073653`
- Task 4 body (line 73), the changed part: `...Call \`doc, removed, size = record.trim_store(doc, keep, now)\`, assign \`self.doc = doc\`, call \`self.deps.store.save(self.doc)\`...` Nothing prunes `doc` before the trim call.
- Task 4 bullet (line 79): `- \`_commit_store\` has one caller, \`_commit\` (\`cycle.py:2138\`), and the existing cycle tests still pass: \`uv run pytest tests/issue_watch/test_cycle.py -q\`.`

AFTER (candidate):
- `> slug: TASK-WF-designSpec-20261222-085946`
- Task 4 body (line 73) adds: `First assign \`doc = record.prune_consumed_log(doc, now)\` (B-1: today that result goes straight to \`self.doc\` and the local \`doc\` stays unpruned), then call \`doc, removed, size = record.trim_store(doc, keep, now)\`, assign \`self.doc = doc\`, call \`self.deps.store.save(self.doc)\`...` It ends with: `The order given in this Task 4 text replaces the order in \`./source.md\` section 3.3 step 2 (B-1).`
- Task 4 bullet (line 79): `...\`uv run pytest tests/issue_watch/test_cycle.py -q\`, including \`-k prunes_the_consumed_log\`, which fails if the trim runs on the unpruned \`doc\` (B-1).`

Self-check: Grep with fixed patterns confirmed both AFTER fragments occur in the candidate, at lines 73 and 79. They are "First assign `doc = record.prune_consumed_log(doc, now)`" and "including `-k prunes_the_consumed_log`".

## Prior blocker B-1: resolved

I read the real function. `_commit_store` is at `/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/cycle.py` lines 2150-2166. Inside `if changed:` it runs `self.doc = record.prune_consumed_log(doc, now)`, then `save`, then `self.dirty = False`. The local `doc` stays unpruned there.

`record.prune_consumed_log` (`record.py:899-902`) returns `replace(doc, consumed_log=...)` with entries at or before `now - 24 h` removed.

Following the AFTER text literally gives this sequence:
1. `doc = prune_consumed_log(doc, now)`. The local `doc` is now pruned.
2. `doc, removed, size = trim_store(doc, keep, now)`.
3. `self.doc = doc`.
4. `save(self.doc)`.
5. `self.dirty = False`.
6. The warning, after `save` returns.

Every step uses the pruned doc, so the saved document holds the pruned `consumed_log`.

The existing test is `tests/issue_watch/test_cycle.py` lines 4989-5001, `test_a_saving_cycle_prunes_the_consumed_log__design_7_5`. It seeds `consumed_log=(edge, kept)` and asserts that the stored log equals `(kept,)`. With the candidate's order the saved doc comes from the pruned doc, so the test passes. This assumes `trim_store` leaves `consumed_log` alone, which is a Task 2 matter and out of scope here.

The wrong order is the unpruned local `doc` going into `trim_store`. That would save `edge` and fail the test. The new `-k prunes_the_consumed_log` selector matches this test's name, so the new acceptance bullet would catch that mistake.

The candidate also settles the conflict with `./source.md` section 3.3 step 2. The phrase "The order given in this Task 4 text replaces the order in `./source.md` section 3.3 step 2 (B-1)" removes the contradiction. I did not re-read `source.md` itself.

The line 77 bullet ("after `prune_consumed_log` and before `save`") and the "directly after `record.prune_consumed_log`" wording in line 73 agree with the new order. I found no contradiction among the changed lines.

## New findings in the changed hunks

None. The slug line is a label only. I found no new Medium defect in the changed hunks.

## Follow-up candidates

None added. M-1 to M-6 and the eight notes are known and were not re-reported.

## Coverage

I covered the three changed hunks, the prior blocker B-1, `cycle.py:2138-2189`, `record.py:899-902`, and `test_cycle.py:4975-5014`. I did not review unchanged text beyond what B-1 depends on.

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"prior": "B-1", "status": "resolved"}
```
