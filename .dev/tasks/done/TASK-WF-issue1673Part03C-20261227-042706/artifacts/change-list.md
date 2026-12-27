# Change list: the collector reads the blocking issue from `blocked_by`

## In plain words

Background: round 1 marked 33 of 380 past claims unreadable because the collector looked for the blocking issue under a key GitHub does not send. Two lines of the collector are changed, with tests, and the frozen plan lists the change.
What each answer does: approving lets the worker commit these files on your word and then send you the command that runs round 1 again. Asking for a change keeps everything uncommitted and nothing is collected.
Risks: the rerun reads the blocking issues of the 33 claims for the first time, so a fault there would only show then. Round 1 stops if `integration` moves while it runs.

## Fingerprints (sha256)

Before (the files of the last commit, `git show HEAD:<path> | sha256sum`):

| File | sha256 |
|---|---|
| `plan.md` | `8f28df8c911f39fa7d15f4652b8d4b4ccb7c40393bd23bb83322e64cc92573e1` |
| `collect.py` | `f363a9693dc03870aa3b826a5ab517ac437051b4dd87e012b65d6e234fecedfb` |
| `test_collect.py` | `18cbb269e9ce5ddf97e4d107d49ffa3a2bcc736958d5e0ad9860567cf4e608b7` |

After (the files on disk):

| File | sha256 |
|---|---|
| `plan.md` | `d19121c390a26b3cb2c1f6c9620b6186376542005fa646844f061098b6add18f` |
| `collect.py` | `0d7a6678f86193be2a48e5c05dc1ac7cb2b2bf854a1dbcc1fc16b9dbe2d90e56` |
| `test_collect.py` | `e09314abf96af55203b246361143c63427b2ea2b7bb6d56913666fa88fc2309e` |

## The two changed lines of `collect.py` (in `_event_fields`)

```
-        "blocker": get("blocking_issue", "number"),
-        "blocker_repo": repo_of("blocking_issue"),
+        "blocker": get("blocked_by", "number"),
+        "blocker_repo": repo_of("blocked_by"),
```

## The change of `plan.md`

Old and new wording: `.dev/tasks/to-do/TASK-WF-issue1673Part03C-20261227-042706/artifacts/t2-plan.diff.md`.

## Tests (`test_collect.py`)

- New: `test_t2_blocker_link_event_names_its_issue_under_blocked_by` (the real shape is accepted).
- New: `test_t2_blocker_link_event_of_another_shape_is_a_failed_read`, three cases: old key only, no number, no repository.
- Changed: the helper `link` and the helper inside `test_t2_blocker_named_only_by_its_repository_address_counts` build the event with `blocked_by`.
- On the unchanged collector 9 tests failed and 342 passed; after the change 351 passed.

## Replay of the saved timelines

Before the change: `issue` folders 380, refused 57 (`blocked_by_added` 45, `blocked_by_removed` 12); `blocker` folders 0; `pr` folders 592, refused 0. After the change: refused 0 in all three.

## The other event kinds, checked before the change

380 saved issue timelines: `assigned` 436, `unassigned` 45, `closed` 328, `reopened` 4, `renamed` 16, `cross-referenced` 2689, `commented` 1903, `labeled` 445, `unlabeled` 19 events, each with every key the collector reads for its kind. No `merged` event occurs in the saved issue timelines. The `raw/pr-<N>-timeline` folders: 561 `merged` events checked, no event refused.

## How the coordinator's second condition is read

"An event whose shape is neither form stays flagged unreadable": the blocking issue is taken only from `blocked_by`, and its repository from `repository.full_name`, or else from a `repository_url` of the form the collector already accepts. Every other shape, the old key `blocking_issue` alone included, stays a failed read (`ReplyFieldMissing`). The coordinator accepted this reading with the approval of the plan.
