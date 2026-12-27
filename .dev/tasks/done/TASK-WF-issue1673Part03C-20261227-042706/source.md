Issue 1673 part 03, collector repair (a plan change ordered by the coordinator in message msg_bbd2d36dafdc on 2026-12-27; quoted word for word in .dev/tasks/to-do/TASK-WF-part3Of8OfIssue-20261227-011934/artifacts/t9-counts.md, section 'The coordinator's decision').

WHY: round 1 of the experiment in .dev/eval-workspaces/exp-claim-preflight/ marked 33 of 380 first claims unreadable although every saved read is complete. Cause: collect.py lines 388-389 (_event_fields) read the blocking issue of a blocked_by_added / blocked_by_removed timeline event from the key blocking_issue; the 57 saved events of these kinds (45 added, 12 removed, on exactly these 33 issues) carry it under the key blocked_by, an object with an integer number and a repository object with full_name (no repository_url). The made-up replies in test_collect.py lines 703 and 1220 use blocking_issue. A local check of all 380 saved timelines (/tmp/ic1673/p6/r1-keys.py) found every other key the collector reads present on every event of its kind (assigned 436, unassigned 45, closed 328, reopened 4, renamed 16, cross-referenced 2689, commented 1903, labeled 445, unlabeled 19); no merged event occurs in the saved issue timelines, so that kind is unchecked.

WHAT (narrow, nothing else changes):

(1) plan.md gets its own dated entry for this change, made before round 1 is run again, and its status paragraph names the new package;

(2) collect.py reads the blocking issue from blocked_by (number and its repository object) on blocked_by_added and blocked_by_removed events; an event whose shape is not that form stays flagged unreadable (ReplyFieldMissing), a value is never guessed;

(3) the made-up replies in test_collect.py take the real shape, and a test with the real shape fails before the change and passes after it, plus a test that an event with neither form is refused;

(4) a replay of the fixed collector on the saved timelines under raw/ (local only, no GitHub read) shows 0 refused events;

(5) new sha256 fingerprints of plan.md, collect.py and test_collect.py are recorded, a change list with a section '## In plain words' is written for the coordinator, and the worker waits for the coordinator's approval and freeze;

(6) after approval: one local commit on branch ironbelly/issue-1673-p03 only on the coordinator's word, then the exact round 1 command line (uv run python .dev/eval-workspaces/exp-claim-preflight/collect.py round1 --collection-date 2026-12-25) is sent to the coordinator, who runs it; the worker makes no GitHub read, no model call and no push;

(7) after the new round 1 the counts, the failed reads and the check sample of 30 are taken again (check-counts, check-sample) and recorded.

CONSTRAINTS: the old round 1 files were copied by the coordinator to /home/coder/.local/state/exp-backups/1673-round1/ and nothing is written there; raw/, cases.jsonl, prs.jsonl, raw.sha256 and reader-cases.sha256 are never staged; no text of an issue, pull request or comment is copied into .dev/tasks (numbers, dates, states, counts and key names only); no installed command, skill, agent or hook changes; reviewers use the sonnet alias; Python through uv only.

FILES: .dev/eval-workspaces/exp-claim-preflight/plan.md, collect.py, test_collect.py; records under the new package's artifacts/.

The coordinator's conditions, word for word (message msg_bbd2d36dafdc):

1. New plan change: its own entry in plan.md, its own task package, new fingerprint and freeze. Narrow: collect.py reads the blocking issue from `blocked_by` (number and its repository object) on blocked_by_added and blocked_by_removed events, and the made-up replies in test_collect.py take the real shape. A test fails before the change and passes after it. Nothing else changes.
2. An event whose shape is neither form stays flagged unreadable; never guess a value.
3. Before writing the change, check the same key assumption for the other event types the collector reads, against the saved replies (local only), and say what you checked.
4. I am copying raw/, cases.jsonl, prs.jsonl, raw.sha256 and reader-cases.sha256 to /home/coder/.local/state/exp-backups/1673-round1/ now. Do not write under that folder.
5. Send me the reviewed plan change for approval. After it is applied and frozen, send me the exact round 1 command line (collection date 2026-12-25); I run it. No GitHub read by you.
6. The check sample of 30 is picked again after the new round 1.

## Regeneration 1: what the first plan review found (report of run pre-issue1673Part03C-20261227040500)

Blocking findings the new plan must fix:

- M1: Task 1 required the tests for "no number" and "no repository" to fail on the unchanged collector, where they already pass, because it refuses every event without blocking_issue (collect.py lines 388-389). Only the real-shape test, the old-key test and the two changed test helpers can be seen failing.
- M2: plan.md line 15 says the amend package of 2026-12-26 "keeps the fingerprint before this change"; after this change that is false, and the first plan gave the same words to a second package.
- M3: no `git fetch origin` before round 1. Round 1 never fetches and stops after its live reads when the local tip of integration differs from GitHub's (collect.py lines 1814-1824).
- M4: the change list holds hashes before and after, and the check required each to equal the file on disk, which the earlier hashes cannot.
- M5: no blocking issue of the 33 claims has been read yet (raw.sha256 holds no raw/blocker- line), so the rerun reads them for the first time; the replay covered only raw/issue-<N>-timeline and the check only the timeline flag.

Also to be handled, without repeating the first plan's text: the reader-file lines the rerun removes from reader-cases.sha256 are stated in the counts record; the reading of "neither form" is put to the coordinator before any file changes; the replay script lives in the package; the change list names the diff of plan.md; plan.md is checked against its fingerprint after the rerun; a change of integration during the run is named with its way on.

## Revision 1

- Replaces package: TASK-WF-issue1673Part03C-20261227-041929 (archived under .dev/tasks/archive/TASK-WF-issue1673Part03C-20261227-041929/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/reflect/pre-issue1673Part03C-20261227042300/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
