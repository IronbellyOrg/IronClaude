eabd3bbb9ee60ec42ff73bf7b026cdfa100bd1ac
Review one task for spec compliance.

Task brief: ## Task 1: Create the closed data files

Create these files under `<skill>/data/`, each valid JSON written from design section 9 ("Data files") and the sections it names: `vocabulary.json` (every closed value list: ruling kinds including the four of section 7.1, the two of section 7.2 and `move`; write kinds; card fields; reasons; the four finding categories; theme-to-feature reasons `listed`, `meaning`, `none`, `approver-choice`; and `unbuilt_waves`, the list 8, 11, 12 that `intake` turns into record lines), `thresholds.json` (`quiet_seconds` 90, `worker_deadline_minutes` 20, batch 14, slice 24, `overlap_title_words` 3, the watcher limits 80 warn and 100 stop per login, and for the brief only 1 start per cycle and 50 per 24 hours), `error-codes.json` (all 37 codes of design section 12 with wave, when, effect and exit code; the router and `refs/errors.md` must later equal it both ways), `tsv-schemas.json` (columns and closed values of every run-folder TSV that I-1 writes, including `rulings.tsv`, `approvals.tsv` with its channel and relay columns, `apply-plan.tsv` with the fourteen columns of the `plan-writes` row of design section 8, and `workers.tsv`; the `apply-journal.tsv` schema is not built in I-1), `qa-reads.json` (the live reads and the run files each review target needs, for the `links` and `plan` targets only, from the "Reads per target" table of design section 8), and `release-pieces.json` (Status words, refused Status words, Pipeline levels, launch routes, the watcher's nine skip words plus this skill's own `blocked`, per-story write order, and the closed Pipeline reasons `pipeline-ruling`, `needs-plan-approval`, `bug`, `complex-or-large-feature`, `feature`, `facts-unreadable`; values copied from `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` and `src/superclaude/cli/issue_watch/predicates.py`, read as text, never imported). Do not create `data/witnesses/` (increment I-3).

Acceptance criteria:
- Each of the six files loads with `json.load`; `error-codes.json` has exactly 37 distinct `E-ITER-` codes including `E-ITER-WATCH-NOT-READY` and `E-ITER-NO-REVIEW-ENGINE`; `vocabulary.json` holds `unbuilt_waves` equal to 8, 11, 12.
- `thresholds.json` holds the numbers named above and no capacity, weight or model setting.
- `release-pieces.json` Status, Pipeline and skip-word lists equal the constants of the two repository files named above when compared as text (the comparison test itself is Task 22).

AC ids (source order):
T1.AC1: Each of the six files loads with `json.load`; `error-codes.json` has exactly 37 distinct `E-ITER-` codes including `E-ITER-WATCH-NOT-READY` and `E-ITER-NO-REVIEW-ENGINE`; `vocabulary.json` holds `unbuilt_waves` equal to 8, 11, 12.
T1.AC2: `thresholds.json` holds the numbers named above and no capacity, weight or model setting.
T1.AC3: `release-pieces.json` Status, Pipeline and skip-word lists equal the constants of the two repository files named above when compared as text (the comparison test itself is Task 22).
Global constraints: ## Constraints

- Scope is increment I-1 only: the I-1 row of the table in section 15 of the design, plus "What an unbuilt wave reports" and "Registration in I-1" of that section. Not built here: wave 11 (`apply`, `ready-check`, `set_approved()`, the action journal, `restricted-writes.md`, `test_ready_check.py`, `test_approved_guard.py`, the write cases of `test_never_overwrite.py` and `test_release_order.py`), waves 8, 12 and R, the owner, feature and story generators, handoff templates, `check handoffs`, `publish-prep`, messages, `--refresh`, `prs`, `prepare place`, the blocked-by write kinds, the handoff and refresh review targets and their check lists, the `move` ruling's Iteration row and addendum, and the nested ClickUp skill.
- Shorthand used by every task. Design means `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, the governing file (where REQ and the design disagree, the design wins). REQ means `.dev/brainstorms/20261209-iteration-planning-skill/merged-requirements.md`, which holds the row-by-row detail the design cites as `[REQ n.n]`. The skill folder is `src/superclaude/skills/sc-iteration-plan-protocol/` (written `<skill>/`); its library is `<skill>/scripts/lib/`; its driver is `<skill>/scripts/iterplan.py`; its tests live in `tests/skills/iteration_plan/` unless a task names another path. The design's line numbers for repository files were taken at an earlier commit: re-read the cited range before relying on it.
- Source of truth is `src/superclaude/` and `tests/`. Edit there, then run `make sync-dev`; never edit, stage or commit anything under the project's `.claude/` mirror folders other than its one tracked settings file, and never use `git add -f`.
- The driver and every library module use the Python standard library only and run as `uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> --run <run dir>`; no shell scripts except the one guard hook script. Run tests with `uv run pytest`.
- No literal in skill text, refs, templates, data or scripts: no person, login, organization, repository, Project number, iteration title, branch name or branch-name pattern (the design's `check_no_literals`, section 6). The base branch of the pull request is resolved from configuration at pull-request time and is never typed into any skill, template or test; a test fixture builds any branch string it needs from the fixture config's pattern.
- I-1 writes nothing to GitHub. No code path built here posts, patches, labels, assigns or sets a field; `lib/gh.py` has read calls only and the `Approved` write function does not exist yet. All tests use a fake `gh` transport and recorded, scrubbed fixtures; the live smoke test is opt-in and skipped by default. No test or script calls ClickUp, Orca, or a real board.
- An unbuilt wave reports itself as the design says: `intake` writes the line `wave <n> not built in this version` into `record.md` for waves 8, 11 and 12 (from a data list in `data/vocabulary.json`), so `ends_8()`, `ends_11()` and `ends_12()` hold from the start; wave 13 then reports `outcome: partial` with the escalation `wave <n> is not built` for each. A verb that belongs only to an unbuilt wave is not registered in the driver and exits 2 naming the verb as not built in this version.
- Order of the release read side and the plan review (design sections 5 and 10): `live` and `plan-writes` run before, and again before every round of, the review of the `plan` target, because that review's candidate holds `apply-plan.tsv`; the review tasks therefore come after them in this plan.
- Stays as designed: any already-set Status other than empty, `Backlog` or the planned word gives the story no `approved` row. Decision for the `move` ruling (the request both keeps it and lists it among the I-3 items): the `move` kind stays a valid approver-only ruling that `rulings.tsv` records and the `moved` selection reason stays, but no Iteration row for it and no Iteration write over a set value is planned in I-1 (design section 15, I-3 row); the result file records this reading for the coordinator to confirm.
- All edits are made by the implementing session itself; no general-purpose agent edits files. Plain English in every owner-facing string, no em dashes.
Start sha: eabd3bbb9ee60ec42ff73bf7b026cdfa100bd1ac
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json b/src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json
new file mode 100644
index 000000000..737f69857
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json
@@ -0,0 +1,263 @@
+{
+  "codes": [
+    {
+      "code": "E-ITER-NOT-A-PERSON-SESSION",
+      "wave": "before 0",
+      "when": "the command is started as a worker",
+      "effect": "the command stops; no result block",
+      "exit": null
+    },
+    {
+      "code": "E-ITER-RUN-NOT-FOUND",
+      "wave": "before 0",
+      "when": "a run id names no run folder",
+      "effect": "usage stop",
+      "exit": 2
+    },
+    {
+      "code": "E-ITER-CONFIG-MISSING",
+      "wave": "0",
+      "when": "the team file or a pointer target does not exist",
+      "effect": "stop",
+      "exit": 2
+    },
+    {
+      "code": "E-ITER-CONFIG-INVALID",
+      "wave": "0",
+      "when": "the team file breaks a rule; the key path is named",
+      "effect": "stop",
+      "exit": 2
+    },
+    {
+      "code": "E-ITER-GH-AUTH",
+      "wave": "0",
+      "when": "gh is not signed in or lacks a scope",
+      "effect": "stop",
+      "exit": 4
+    },
+    {
+      "code": "E-ITER-WRITER",
+      "wave": "0",
+      "when": "the gh login is not the configured writer",
+      "effect": "stop",
+      "exit": 4
+    },
+    {
+      "code": "E-ITER-REPO-REFUSED",
+      "wave": "0",
+      "when": "a repository is not one the config names",
+      "effect": "stop",
+      "exit": 4
+    },
+    {
+      "code": "E-ITER-REPO-UNREADABLE",
+      "wave": "0",
+      "when": "a configured repository cannot be read",
+      "effect": "stop",
+      "exit": 3
+    },
+    {
+      "code": "E-ITER-REPO-RENAMED",
+      "wave": "0, 10, 11",
+      "when": "a repository's node id no longer matches its name",
+      "effect": "stop",
+      "exit": 4
+    },
+    {
+      "code": "E-ITER-PROJECT-FIELD",
+      "wave": "0",
+      "when": "a Project field or option the config names is missing",
+      "effect": "stop",
+      "exit": 2
+    },
+    {
+      "code": "E-ITER-NO-ITERATION",
+      "wave": "0",
+      "when": "no Iteration can be picked",
+      "effect": "stop",
+      "exit": 2
+    },
+    {
+      "code": "E-ITER-ROLE-UNRESOLVED",
+      "wave": "0",
+      "when": "a branch role has no identity file entry and no ruling",
+      "effect": "wait for the approver (branch-role ruling)",
+      "exit": 5
+    },
+    {
+      "code": "E-ITER-NO-REVIEW-ENGINE",
+      "wave": "0",
+      "when": "superclaude review merge, ledger or fixcheck is not available",
+      "effect": "stop before any worker starts",
+      "exit": 2
+    },
+    {
+      "code": "E-ITER-RUN-LOCKED",
+      "wave": "any",
+      "when": "another session holds the run lock",
+      "effect": "stop",
+      "exit": 4
+    },
+    {
+      "code": "E-ITER-GH-READ",
+      "wave": "any",
+      "when": "a GitHub read failed three times",
+      "effect": "stop",
+      "exit": 3
+    },
+    {
+      "code": "E-ITER-RULING-INVALID",
+      "wave": "any",
+      "when": "a ruling breaks its rule; 4 when the approver quote is missing",
+      "effect": "stop",
+      "exit": 2
+    },
+    {
+      "code": "E-ITER-SNAPSHOT-COUNT",
+      "wave": "1",
+      "when": "the second live count does not match the snapshot",
+      "effect": "check failed",
+      "exit": 1
+    },
+    {
+      "code": "E-ITER-OVERWRITE-REFUSED",
+      "wave": "1-4, 9, R",
+      "when": "a run file was changed outside its one writer, or an installed file hash changed",
+      "effect": "stop",
+      "exit": 4
+    },
+    {
+      "code": "E-ITER-WORKER-STALLED",
+      "wave": "2-4, 9, R",
+      "when": "a replacement worker also failed, or the guard preflight refused",
+      "effect": "stop",
+      "exit": 4
+    },
+    {
+      "code": "E-ITER-CYCLE",
+      "wave": "3, 7",
+      "when": "the dependency graph has a cycle",
+      "effect": "not a stop; fix the input and rerun",
+      "exit": 1
+    },
+    {
+      "code": "E-ITER-THEME-TOO-LARGE",
+      "wave": "3",
+      "when": "a theme exceeds the size limit",
+      "effect": "not a stop; fix the input and rerun",
+      "exit": 1
+    },
+    {
+      "code": "E-ITER-REVIEW-CAP",
+      "wave": "4, 9, R, 10-12",
+      "when": "the ledger holds 3 rounds with rows still blocking",
+      "effect": "wait for the approver",
+      "exit": 5
+    },
+    {
+      "code": "E-ITER-NO-OWNER",
+      "wave": "6",
+      "when": "a story has no candidate",
+      "effect": "not a stop; fix the input and rerun",
+      "exit": 1
+    },
+    {
+      "code": "E-ITER-ROUTE-MISSING",
+      "wave": "7, 8",
+      "when": "a handoff needs a route and has none",
+      "effect": "not a stop; fix the input and rerun",
+      "exit": 1
+    },
+    {
+      "code": "E-ITER-HAND-EDIT",
+      "wave": "8",
+      "when": "a hand edit inside a fenced body",
+      "effect": "stop",
+      "exit": 4
+    },
+    {
+      "code": "E-ITER-HAND-EDIT-UNVERIFIED",
+      "wave": "8",
+      "when": "a published copy could not be read to verify hand edits",
+      "effect": "stop",
+      "exit": 3
+    },
+    {
+      "code": "E-ITER-LIVE-DRIFT",
+      "wave": "10, 11",
+      "when": "a live value differs from the plan",
+      "effect": "not a stop at 10; a stop inside apply --approved",
+      "exit": 1
+    },
+    {
+      "code": "E-ITER-LIVE-STALE",
+      "wave": "10",
+      "when": "the live read or apply-plan.tsv is older than the last build or ruling",
+      "effect": "stop",
+      "exit": 4
+    },
+    {
+      "code": "E-ITER-REVIEW-STALE",
+      "wave": "10",
+      "when": "the review hashes differ from the current plan hash",
+      "effect": "stop",
+      "exit": 4
+    },
+    {
+      "code": "E-ITER-NOT-APPROVER",
+      "wave": "10",
+      "when": "the person recording the approval is not the approver",
+      "effect": "stop",
+      "exit": 4
+    },
+    {
+      "code": "E-ITER-APPROVAL-REFUSED",
+      "wave": "10",
+      "when": "the approval line is not the exact line",
+      "effect": "stop",
+      "exit": 4
+    },
+    {
+      "code": "E-ITER-APPROVAL-STALE",
+      "wave": "10-12",
+      "when": "the approval no longer matches the plan hash",
+      "effect": "stop",
+      "exit": 4
+    },
+    {
+      "code": "E-ITER-NOT-APPROVED",
+      "wave": "11, 12",
+      "when": "no approval is recorded",
+      "effect": "stop",
+      "exit": 4
+    },
+    {
+      "code": "E-ITER-KIND-NOT-APPROVED",
+      "wave": "11, 12",
+      "when": "a write kind is outside the approval",
+      "effect": "stop",
+      "exit": 4
+    },
+    {
+      "code": "E-ITER-WRITE-FAILED",
+      "wave": "11, 12",
+      "when": "a write failed",
+      "effect": "not a stop; outcome partial",
+      "exit": 1
+    },
+    {
+      "code": "E-ITER-WRITE-DRIFT",
+      "wave": "11, 12",
+      "when": "a value changed between write and read-back",
+      "effect": "not a stop; outcome partial",
+      "exit": 1
+    },
+    {
+      "code": "E-ITER-WATCH-NOT-READY",
+      "wave": "11",
+      "when": "ready-check lists a story the watcher would skip",
+      "effect": "not a stop; outcome partial",
+      "exit": 1
+    }
+  ]
+}
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/data/qa-reads.json b/src/superclaude/skills/sc-iteration-plan-protocol/data/qa-reads.json
new file mode 100644
index 000000000..3d073c503
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/data/qa-reads.json
@@ -0,0 +1,46 @@
+{
+  "targets": {
+    "links": {
+      "live_reads": [
+        "issue-state-of-every-key-a-link-report-names",
+        "issue-assignees-of-every-key-a-link-report-names",
+        "blocked-by-links-of-every-key-a-link-report-names",
+        "parent-links-of-every-key-a-link-report-names",
+        "comments-of-every-issue-whose-link-report-carries-a-recommended-answer"
+      ],
+      "run_files": [
+        "plan/links/links-*.md",
+        "plan/link-dependencies.tsv",
+        "keys.tsv"
+      ],
+      "candidate_parts": [
+        "plan/links/links-*.md",
+        "plan/link-dependencies.tsv"
+      ]
+    },
+    "plan": {
+      "live_reads": [
+        "issue-state-and-assignees-of-every-planned-key",
+        "comments-of-every-card-with-a-recommended-answer",
+        "access-of-each-planned-owner",
+        "every-pull-request-a-card-names"
+      ],
+      "run_files": [
+        "PLAN.md",
+        "apply-plan.tsv",
+        "plan/map.json",
+        "plan/assignment.tsv",
+        "plan/selection.tsv",
+        "cards/batch-*.md"
+      ],
+      "candidate_parts": [
+        "PLAN.md",
+        "apply-plan.tsv"
+      ]
+    }
+  },
+  "not_built_targets": [
+    "handoffs",
+    "refresh"
+  ]
+}
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/data/release-pieces.json b/src/superclaude/skills/sc-iteration-plan-protocol/data/release-pieces.json
new file mode 100644
index 000000000..df5bbda17
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/data/release-pieces.json
@@ -0,0 +1,87 @@
+{
+  "status_words": {
+    "backlog": "Backlog",
+    "research": "Research",
+    "spec": "Spec",
+    "plan": "Plan",
+    "debug": "Debug",
+    "ready": "Ready"
+  },
+  "refused_status_words": [
+    "implement",
+    "in-progress",
+    "in-review",
+    "done"
+  ],
+  "acting_statuses": [
+    "Research",
+    "Spec",
+    "Plan",
+    "Implement",
+    "Debug",
+    "Ready"
+  ],
+  "stage_of_status": {
+    "Research": "research",
+    "Spec": "spec",
+    "Plan": "plan",
+    "Implement": "implement",
+    "Debug": "debug"
+  },
+  "ready_status": "Ready",
+  "level_words": {
+    "none": "None",
+    "worktree": "Worktree",
+    "full": "Full",
+    "full-submit": "Full Submit"
+  },
+  "pipeline_args": {
+    "None": "none",
+    "Worktree": "worktree",
+    "Full": "full",
+    "Full Submit": "full --submit"
+  },
+  "approval_field_name": "Approved",
+  "approval_field_value": "Yes",
+  "builtin_trigger_label": "issue-watch:trigger",
+  "launch_routes": [
+    "watcher",
+    "manual"
+  ],
+  "pipeline_reasons": [
+    "pipeline-ruling",
+    "needs-plan-approval",
+    "bug",
+    "complex-or-large-feature",
+    "feature",
+    "facts-unreadable"
+  ],
+  "watcher_skip_words": [
+    "unassigned",
+    "assigned_other",
+    "approval_before_trigger",
+    "not_approved",
+    "project_mismatch",
+    "ready_level_none",
+    "edited_after_approval",
+    "events_incomplete",
+    "revalidation_failed"
+  ],
+  "own_skip_word": "blocked",
+  "write_order_per_story": [
+    "board-add",
+    "iteration",
+    "assignee-remove",
+    "assignee-add",
+    "trigger-label",
+    "pipeline",
+    "status",
+    "approved"
+  ],
+  "watcher_pieces": [
+    "trigger-label",
+    "pipeline",
+    "status",
+    "approved"
+  ]
+}
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/data/thresholds.json b/src/superclaude/skills/sc-iteration-plan-protocol/data/thresholds.json
new file mode 100644
index 000000000..901d96199
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/data/thresholds.json
@@ -0,0 +1,17 @@
+{
+  "quiet_seconds": 90,
+  "worker_deadline_minutes": 20,
+  "card_batch_size": 14,
+  "link_slice_size": 24,
+  "overlap_title_words": 3,
+  "watcher": {
+    "trigger_label_warn_per_login": 80,
+    "trigger_label_stop_per_login": 100,
+    "starts_per_cycle": 1,
+    "starts_per_24_hours": 50,
+    "brief_only": [
+      "starts_per_cycle",
+      "starts_per_24_hours"
+    ]
+  }
+}
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json b/src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json
new file mode 100644
index 000000000..c61ee988d
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json
@@ -0,0 +1,515 @@
+{
+  "schemas": {
+    "keys.tsv": {
+      "path": "keys.tsv",
+      "columns": [
+        "key",
+        "repo",
+        "repo_node_id",
+        "number",
+        "issue_node_id",
+        "state",
+        "title",
+        "assignees",
+        "board_item_id",
+        "iteration"
+      ],
+      "closed": {
+        "state": [
+          "open",
+          "closed"
+        ]
+      }
+    },
+    "issues.tsv": {
+      "path": "issues.tsv",
+      "columns": [
+        "key",
+        "title",
+        "state",
+        "labels",
+        "assignees",
+        "issue_type",
+        "milestone",
+        "parent",
+        "created_at",
+        "updated_at"
+      ],
+      "closed": {
+        "state": [
+          "open",
+          "closed"
+        ]
+      }
+    },
+    "board.tsv": {
+      "path": "board.tsv",
+      "columns": [
+        "key",
+        "item_id",
+        "iteration",
+        "status",
+        "size"
+      ],
+      "closed": {}
+    },
+    "fields.tsv": {
+      "path": "fields.tsv",
+      "columns": [
+        "key",
+        "field",
+        "value"
+      ],
+      "closed": {}
+    },
+    "parents.tsv": {
+      "path": "parents.tsv",
+      "columns": [
+        "child",
+        "parent"
+      ],
+      "closed": {}
+    },
+    "blocked-by.tsv": {
+      "path": "blocked-by.tsv",
+      "columns": [
+        "key",
+        "blocker",
+        "blocker_state"
+      ],
+      "closed": {
+        "blocker_state": [
+          "open",
+          "closed",
+          "unknown"
+        ]
+      }
+    },
+    "known.tsv": {
+      "path": "known.tsv",
+      "columns": [
+        "key",
+        "kind",
+        "state"
+      ],
+      "closed": {
+        "kind": [
+          "issue",
+          "pull-request"
+        ]
+      }
+    },
+    "manifest.tsv": {
+      "path": "manifest.tsv",
+      "columns": [
+        "key",
+        "input_file",
+        "batch"
+      ],
+      "closed": {}
+    },
+    "carryover.tsv": {
+      "path": "carryover.tsv",
+      "columns": [
+        "key",
+        "iteration",
+        "assignees",
+        "open_pr",
+        "merged_pr",
+        "merged_branch",
+        "needs_status_note",
+        "needs_route",
+        "remaining",
+        "why",
+        "source"
+      ],
+      "closed": {
+        "needs_status_note": [
+          "yes",
+          "no"
+        ],
+        "needs_route": [
+          "yes",
+          "no"
+        ],
+        "source": [
+          "closeout-note",
+          "none"
+        ]
+      }
+    },
+    "ongoing.tsv": {
+      "path": "ongoing.tsv",
+      "columns": [
+        "key",
+        "state",
+        "assignees",
+        "pull_requests",
+        "branches",
+        "picked_up",
+        "evidence"
+      ],
+      "closed": {
+        "state": [
+          "open",
+          "closed"
+        ],
+        "picked_up": [
+          "picked-up",
+          "none"
+        ]
+      }
+    },
+    "rulings.tsv": {
+      "path": "rulings.tsv",
+      "columns": [
+        "id",
+        "time",
+        "kind",
+        "key",
+        "before",
+        "value",
+        "reason",
+        "source",
+        "by",
+        "supersedes"
+      ],
+      "closed": {
+        "kind": [
+          "include",
+          "exclude",
+          "move",
+          "person",
+          "theme-owner",
+          "umbrella-real-work",
+          "dependency",
+          "gate",
+          "route",
+          "scope",
+          "note",
+          "start",
+          "goal",
+          "answer",
+          "card",
+          "branch-role",
+          "config-change",
+          "pipeline",
+          "release-status",
+          "launch",
+          "assignee-remove",
+          "feature",
+          "task-merge"
+        ]
+      }
+    },
+    "approvals.tsv": {
+      "path": "approvals.tsv",
+      "columns": [
+        "id",
+        "time",
+        "approver",
+        "plan_code",
+        "plan_hash",
+        "line",
+        "channel",
+        "relayed_by",
+        "without",
+        "no_publish",
+        "accept_findings"
+      ],
+      "closed": {
+        "channel": [
+          "chat",
+          "relay"
+        ],
+        "no_publish": [
+          "yes",
+          "no"
+        ]
+      }
+    },
+    "workers.tsv": {
+      "path": "workers.tsv",
+      "columns": [
+        "worker_id",
+        "wave",
+        "stub",
+        "session_id",
+        "started_at",
+        "state"
+      ],
+      "closed": {
+        "state": [
+          "started",
+          "filled",
+          "replaced",
+          "abandoned"
+        ]
+      }
+    },
+    "selection.tsv": {
+      "path": "plan/selection.tsv",
+      "columns": [
+        "key",
+        "in_out",
+        "reason",
+        "detail",
+        "fit",
+        "size",
+        "priority",
+        "theme",
+        "title"
+      ],
+      "closed": {
+        "in_out": [
+          "in",
+          "out"
+        ],
+        "reason": [
+          "owner-added",
+          "carried-over",
+          "ready",
+          "after-dependency",
+          "answered-in-work",
+          "closed",
+          "owner-excluded",
+          "moved",
+          "other-iteration",
+          "release-milestone",
+          "held-outside-team",
+          "umbrella",
+          "close-candidate",
+          "stale",
+          "hold",
+          "too-large",
+          "not-now",
+          "question-too-large",
+          "no-writer",
+          "behind-left-out"
+        ]
+      }
+    },
+    "assignment.tsv": {
+      "path": "plan/assignment.tsv",
+      "columns": [
+        "key",
+        "person",
+        "rule",
+        "theme",
+        "split_rule",
+        "start_check",
+        "detail"
+      ],
+      "closed": {
+        "rule": [
+          "person-ruling",
+          "picked-up",
+          "area-owner",
+          "github-assignee",
+          "same-owner",
+          "theme-owner",
+          "light-rule"
+        ],
+        "start_check": [
+          "yes",
+          "no"
+        ]
+      }
+    },
+    "themes.tsv": {
+      "path": "plan/themes.tsv",
+      "columns": [
+        "theme",
+        "feature",
+        "feature_reason",
+        "owner",
+        "basis",
+        "stories"
+      ],
+      "closed": {
+        "feature_reason": [
+          "listed",
+          "meaning",
+          "none",
+          "approver-choice"
+        ]
+      }
+    },
+    "lanes.tsv": {
+      "path": "plan/lanes.tsv",
+      "columns": [
+        "person",
+        "lane",
+        "position",
+        "key"
+      ],
+      "closed": {}
+    },
+    "pairs.tsv": {
+      "path": "plan/pairs.tsv",
+      "columns": [
+        "pair_id",
+        "key_a",
+        "key_b",
+        "why"
+      ],
+      "closed": {}
+    },
+    "link-dependencies.tsv": {
+      "path": "plan/link-dependencies.tsv",
+      "columns": [
+        "from_key",
+        "to_key",
+        "kind",
+        "scope",
+        "condition",
+        "evidence"
+      ],
+      "closed": {
+        "kind": [
+          "hard",
+          "partial",
+          "conditional",
+          "completion",
+          "after-state",
+          "planned-order"
+        ]
+      }
+    },
+    "overlaps.tsv": {
+      "path": "plan/overlaps.tsv",
+      "columns": [
+        "key_a",
+        "key_b",
+        "kind",
+        "evidence"
+      ],
+      "closed": {
+        "kind": [
+          "merge-scope",
+          "link-only"
+        ]
+      }
+    },
+    "same-owner.tsv": {
+      "path": "plan/same-owner.tsv",
+      "columns": [
+        "key_a",
+        "key_b",
+        "evidence"
+      ],
+      "closed": {}
+    },
+    "connected.tsv": {
+      "path": "plan/connected.tsv",
+      "columns": [
+        "key_a",
+        "key_b",
+        "kind",
+        "evidence"
+      ],
+      "closed": {}
+    },
+    "questions.tsv": {
+      "path": "plan/questions.tsv",
+      "columns": [
+        "key",
+        "question",
+        "kind",
+        "answer"
+      ],
+      "closed": {
+        "kind": [
+          "scope",
+          "design",
+          "safety",
+          "gate"
+        ]
+      }
+    },
+    "plan-facts.tsv": {
+      "path": "live/plan-facts.tsv",
+      "columns": [
+        "key",
+        "state",
+        "assignees",
+        "board_value",
+        "milestone",
+        "open_blockers",
+        "blocker_read",
+        "pull_requests",
+        "carry",
+        "picked_up",
+        "evidence"
+      ],
+      "closed": {
+        "state": [
+          "open",
+          "closed"
+        ],
+        "blocker_read": [
+          "ok",
+          "unknown"
+        ],
+        "carry": [
+          "yes",
+          "no"
+        ],
+        "picked_up": [
+          "yes",
+          "no"
+        ]
+      }
+    },
+    "apply-plan.tsv": {
+      "path": "apply-plan.tsv",
+      "columns": [
+        "action id",
+        "story key",
+        "repository",
+        "issue",
+        "kind",
+        "field",
+        "desired",
+        "observed before",
+        "requires",
+        "order",
+        "reason",
+        "launch",
+        "restricted",
+        "blocks approved"
+      ],
+      "closed": {
+        "kind": [
+          "board-add",
+          "iteration",
+          "assignee-add",
+          "assignee-remove",
+          "trigger-label",
+          "pipeline",
+          "status",
+          "approved",
+          "blocked-by",
+          "blocked-by-remove"
+        ],
+        "launch": [
+          "watcher",
+          "manual"
+        ],
+        "restricted": [
+          "yes",
+          "no",
+          ""
+        ],
+        "blocks approved": [
+          "yes",
+          "no",
+          ""
+        ]
+      }
+    }
+  },
+  "not_built": [
+    "apply-journal.tsv"
+  ]
+}
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json b/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json
new file mode 100644
index 000000000..f571ef06f
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json
@@ -0,0 +1,358 @@
+{
+  "ruling_kinds": [
+    "include",
+    "exclude",
+    "move",
+    "person",
+    "theme-owner",
+    "umbrella-real-work",
+    "dependency",
+    "gate",
+    "route",
+    "scope",
+    "note",
+    "start",
+    "goal",
+    "answer",
+    "card",
+    "branch-role",
+    "config-change",
+    "pipeline",
+    "release-status",
+    "launch",
+    "assignee-remove",
+    "feature",
+    "task-merge"
+  ],
+  "ruling_kinds_approver_only": [
+    "include",
+    "move",
+    "theme-owner",
+    "branch-role",
+    "pipeline",
+    "release-status",
+    "launch",
+    "assignee-remove",
+    "feature",
+    "task-merge"
+  ],
+  "ruling_kinds_approver_or_cited": [
+    "exclude",
+    "person",
+    "umbrella-real-work",
+    "gate",
+    "answer",
+    "card"
+  ],
+  "ruling_kinds_session": [
+    "dependency",
+    "route",
+    "scope",
+    "note",
+    "start",
+    "goal",
+    "config-change"
+  ],
+  "retired_ruling_kinds": [
+    "assignee-keep"
+  ],
+  "write_kinds": [
+    "board-add",
+    "iteration",
+    "assignee-add",
+    "assignee-remove",
+    "trigger-label",
+    "pipeline",
+    "status",
+    "approved",
+    "blocked-by",
+    "blocked-by-remove"
+  ],
+  "write_kinds_default_off": [
+    "blocked-by",
+    "blocked-by-remove"
+  ],
+  "card_fields": [
+    "review-check",
+    "theme",
+    "kind",
+    "still-relevant",
+    "size",
+    "architecture-change",
+    "hard-depends-on",
+    "blocks",
+    "soft-related",
+    "overlap-candidates",
+    "gate",
+    "priority-proposal",
+    "priority-change",
+    "priority-evidence",
+    "iteration-fit",
+    "fit-reason",
+    "evidence-read",
+    "unverified",
+    "area",
+    "needs",
+    "open-questions"
+  ],
+  "card_review_check": [
+    "confirmed",
+    "corrected",
+    "no-review",
+    "could-not-check"
+  ],
+  "card_still_relevant": [
+    "yes",
+    "partly",
+    "stale",
+    "already-done"
+  ],
+  "card_priority": [
+    "Urgent",
+    "High",
+    "Medium",
+    "Low"
+  ],
+  "card_priority_change": [
+    "same",
+    "raise",
+    "lower"
+  ],
+  "card_overlap_types": [
+    "duplicate",
+    "overlaps",
+    "supersedes",
+    "superseded-by",
+    "related"
+  ],
+  "card_kinds": [
+    "gap-closer",
+    "enhancement",
+    "bug-fix",
+    "docs",
+    "test",
+    "chore",
+    "decision"
+  ],
+  "card_sizes": [
+    "XS",
+    "S",
+    "M",
+    "L",
+    "XL"
+  ],
+  "card_gate_kinds": [
+    "none",
+    "hold",
+    "permission",
+    "spend",
+    "removal"
+  ],
+  "card_fit": [
+    "ready",
+    "needs-dependency",
+    "needs-decision",
+    "too-large",
+    "hold",
+    "stale",
+    "close-candidate"
+  ],
+  "card_architecture_change": [
+    "none",
+    "moderate",
+    "large"
+  ],
+  "question_kinds": [
+    "scope",
+    "design",
+    "safety",
+    "gate"
+  ],
+  "question_answers": [
+    "not-now",
+    "issue-owner-decides"
+  ],
+  "select_reasons_out": [
+    "closed",
+    "owner-excluded",
+    "moved",
+    "other-iteration",
+    "release-milestone",
+    "held-outside-team",
+    "umbrella",
+    "close-candidate",
+    "stale",
+    "hold",
+    "too-large",
+    "not-now",
+    "question-too-large",
+    "no-writer",
+    "behind-left-out"
+  ],
+  "select_reasons_in": [
+    "owner-added",
+    "carried-over",
+    "ready",
+    "after-dependency",
+    "answered-in-work"
+  ],
+  "finding_categories": [
+    "safety",
+    "data-loss",
+    "missing-requirement",
+    "other"
+  ],
+  "finding_categories_blocking": [
+    "safety",
+    "data-loss",
+    "missing-requirement"
+  ],
+  "finding_categories_by_strictness": [
+    "safety",
+    "data-loss",
+    "missing-requirement",
+    "other"
+  ],
+  "ledger_row_states": [
+    "open",
+    "resolved_check",
+    "resolved",
+    "deferred"
+  ],
+  "prior_statuses": [
+    "open",
+    "resolved",
+    "regressed"
+  ],
+  "theme_feature_reasons": [
+    "listed",
+    "meaning",
+    "none",
+    "approver-choice"
+  ],
+  "feature_other_id": "other",
+  "dependency_kinds": [
+    "hard",
+    "partial",
+    "conditional",
+    "completion",
+    "after-state",
+    "planned-order"
+  ],
+  "link_types": [
+    "duplicate",
+    "merge-scope",
+    "same-owner",
+    "conflicts",
+    "related"
+  ],
+  "launch_routes": [
+    "watcher",
+    "manual"
+  ],
+  "outcomes": [
+    "complete",
+    "partial",
+    "stopped"
+  ],
+  "waves": [
+    0,
+    1,
+    2,
+    3,
+    4,
+    5,
+    6,
+    7,
+    8,
+    9,
+    10,
+    11,
+    12,
+    13
+  ],
+  "unbuilt_waves": [
+    8,
+    11,
+    12
+  ],
+  "unbuilt_wave_line": "wave {n} not built in this version",
+  "unbuilt_wave_escalation": "wave {n} is not built",
+  "approval_channels": [
+    "chat",
+    "relay"
+  ],
+  "approval_drop_kinds": [
+    "board-add",
+    "iteration",
+    "assignee-add",
+    "assignee-remove",
+    "trigger-label",
+    "pipeline",
+    "status",
+    "approved",
+    "blocked-by",
+    "blocked-by-remove"
+  ],
+  "branch_roles": [
+    "daily",
+    "staging",
+    "release"
+  ],
+  "access_levels": [
+    "read",
+    "triage",
+    "write",
+    "maintain",
+    "admin",
+    "unknown"
+  ],
+  "person_status": [
+    "active",
+    "leaving",
+    "left"
+  ],
+  "person_profile": [
+    "standard",
+    "light"
+  ],
+  "assign_rules": [
+    "person-ruling",
+    "picked-up",
+    "area-owner",
+    "github-assignee",
+    "same-owner",
+    "theme-owner",
+    "light-rule"
+  ],
+  "split_rules": [
+    "person-ruling",
+    "picked-up",
+    "area-owner",
+    "github-assignee",
+    "same-owner",
+    "light-rule",
+    "no-access",
+    "no-capability"
+  ],
+  "worker_prompt_kinds": [
+    "card",
+    "merge",
+    "links",
+    "re-check",
+    "qa"
+  ],
+  "review_targets_built": [
+    "links",
+    "plan"
+  ],
+  "review_targets_unbuilt": [
+    "handoffs",
+    "refresh"
+  ],
+  "stub_first_line": "Status: incomplete",
+  "stub_fill_markers": [
+    "{{RF_PLACEHOLDER:name}}",
+    "<!-- fill -->"
+  ]
+}


Codegraph context
index_state: fresh; checked_at: see codegraph.md; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1
Call codegraph only when index_state: fresh, never to widen scope.
Q2b: Grep and Read floor used for dependents; none listed beyond the diff unless named in the task text.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/data/qa-reads.json b/src/superclaude/skills/sc-iteration-plan-protocol/data/qa-reads.json
index 4d6bb64e0..3d073c503 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/data/qa-reads.json
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/data/qa-reads.json
@@ -2,9 +2,11 @@
   "targets": {
     "links": {
       "live_reads": [
-        "issue-state-of-linked-keys",
-        "issue-assignees-of-linked-keys",
-        "blocked-by-links-of-linked-keys"
+        "issue-state-of-every-key-a-link-report-names",
+        "issue-assignees-of-every-key-a-link-report-names",
+        "blocked-by-links-of-every-key-a-link-report-names",
+        "parent-links-of-every-key-a-link-report-names",
+        "comments-of-every-issue-whose-link-report-carries-a-recommended-answer"
       ],
       "run_files": [
         "plan/links/links-*.md",
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/data/thresholds.json b/src/superclaude/skills/sc-iteration-plan-protocol/data/thresholds.json
index f83e1f79a..901d96199 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/data/thresholds.json
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/data/thresholds.json
@@ -4,7 +4,6 @@
   "card_batch_size": 14,
   "link_slice_size": 24,
   "overlap_title_words": 3,
-  "review_round_cap": 3,
   "watcher": {
     "trigger_label_warn_per_login": 80,
     "trigger_label_stop_per_login": 100,
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json b/src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json
index bf101a975..c61ee988d 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json
@@ -21,12 +21,104 @@
         ]
       }
     },
+    "issues.tsv": {
+      "path": "issues.tsv",
+      "columns": [
+        "key",
+        "title",
+        "state",
+        "labels",
+        "assignees",
+        "issue_type",
+        "milestone",
+        "parent",
+        "created_at",
+        "updated_at"
+      ],
+      "closed": {
+        "state": [
+          "open",
+          "closed"
+        ]
+      }
+    },
+    "board.tsv": {
+      "path": "board.tsv",
+      "columns": [
+        "key",
+        "item_id",
+        "iteration",
+        "status",
+        "size"
+      ],
+      "closed": {}
+    },
+    "fields.tsv": {
+      "path": "fields.tsv",
+      "columns": [
+        "key",
+        "field",
+        "value"
+      ],
+      "closed": {}
+    },
+    "parents.tsv": {
+      "path": "parents.tsv",
+      "columns": [
+        "child",
+        "parent"
+      ],
+      "closed": {}
+    },
+    "blocked-by.tsv": {
+      "path": "blocked-by.tsv",
+      "columns": [
+        "key",
+        "blocker",
+        "blocker_state"
+      ],
+      "closed": {
+        "blocker_state": [
+          "open",
+          "closed",
+          "unknown"
+        ]
+      }
+    },
+    "known.tsv": {
+      "path": "known.tsv",
+      "columns": [
+        "key",
+        "kind",
+        "state"
+      ],
+      "closed": {
+        "kind": [
+          "issue",
+          "pull-request"
+        ]
+      }
+    },
+    "manifest.tsv": {
+      "path": "manifest.tsv",
+      "columns": [
+        "key",
+        "input_file",
+        "batch"
+      ],
+      "closed": {}
+    },
     "carryover.tsv": {
       "path": "carryover.tsv",
       "columns": [
         "key",
         "iteration",
+        "assignees",
+        "open_pr",
+        "merged_pr",
+        "merged_branch",
         "needs_status_note",
+        "needs_route",
         "remaining",
         "why",
         "source"
@@ -36,6 +128,10 @@
           "yes",
           "no"
         ],
+        "needs_route": [
+          "yes",
+          "no"
+        ],
         "source": [
           "closeout-note",
           "none"
@@ -46,15 +142,21 @@
       "path": "ongoing.tsv",
       "columns": [
         "key",
-        "kind",
-        "login",
+        "state",
+        "assignees",
+        "pull_requests",
+        "branches",
+        "picked_up",
         "evidence"
       ],
       "closed": {
-        "kind": [
-          "assignee",
-          "pull-request",
-          "branch"
+        "state": [
+          "open",
+          "closed"
+        ],
+        "picked_up": [
+          "picked-up",
+          "none"
         ]
       }
     },
@@ -62,13 +164,15 @@
       "path": "rulings.tsv",
       "columns": [
         "id",
+        "time",
         "kind",
         "key",
+        "before",
         "value",
         "reason",
         "source",
         "by",
-        "at"
+        "supersedes"
       ],
       "closed": {
         "kind": [
@@ -102,11 +206,11 @@
       "path": "approvals.tsv",
       "columns": [
         "id",
+        "time",
+        "approver",
         "plan_code",
         "plan_hash",
         "line",
-        "by",
-        "at",
         "channel",
         "relayed_by",
         "without",
@@ -149,7 +253,12 @@
         "key",
         "in_out",
         "reason",
-        "detail"
+        "detail",
+        "fit",
+        "size",
+        "priority",
+        "theme",
+        "title"
       ],
       "closed": {
         "in_out": [
@@ -214,6 +323,7 @@
         "feature",
         "feature_reason",
         "owner",
+        "basis",
         "stories"
       ],
       "closed": {
@@ -266,6 +376,40 @@
         ]
       }
     },
+    "overlaps.tsv": {
+      "path": "plan/overlaps.tsv",
+      "columns": [
+        "key_a",
+        "key_b",
+        "kind",
+        "evidence"
+      ],
+      "closed": {
+        "kind": [
+          "merge-scope",
+          "link-only"
+        ]
+      }
+    },
+    "same-owner.tsv": {
+      "path": "plan/same-owner.tsv",
+      "columns": [
+        "key_a",
+        "key_b",
+        "evidence"
+      ],
+      "closed": {}
+    },
+    "connected.tsv": {
+      "path": "plan/connected.tsv",
+      "columns": [
+        "key_a",
+        "key_b",
+        "kind",
+        "evidence"
+      ],
+      "closed": {}
+    },
     "questions.tsv": {
       "path": "plan/questions.tsv",
       "columns": [
@@ -363,15 +507,6 @@
           ""
         ]
       }
-    },
-    "qa-counts.tsv": {
-      "path": "qa/counts.tsv",
-      "columns": [
-        "target",
-        "ledger_id",
-        "rounds"
-      ],
-      "closed": {}
     }
   },
   "not_built": [
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json b/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json
index d11ec76a9..f571ef06f 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json
@@ -73,23 +73,57 @@
     "blocked-by-remove"
   ],
   "card_fields": [
-    "key",
-    "title",
+    "review-check",
+    "theme",
     "kind",
+    "still-relevant",
     "size",
+    "architecture-change",
+    "hard-depends-on",
+    "blocks",
+    "soft-related",
+    "overlap-candidates",
+    "gate",
+    "priority-proposal",
+    "priority-change",
+    "priority-evidence",
+    "iteration-fit",
+    "fit-reason",
+    "evidence-read",
+    "unverified",
     "area",
     "needs",
-    "gate",
-    "architecture-change",
-    "fit",
-    "recommendation",
-    "open-questions",
-    "dependencies",
-    "theme-hint",
-    "scope",
-    "evidence",
-    "complexity",
-    "priority"
+    "open-questions"
+  ],
+  "card_review_check": [
+    "confirmed",
+    "corrected",
+    "no-review",
+    "could-not-check"
+  ],
+  "card_still_relevant": [
+    "yes",
+    "partly",
+    "stale",
+    "already-done"
+  ],
+  "card_priority": [
+    "Urgent",
+    "High",
+    "Medium",
+    "Low"
+  ],
+  "card_priority_change": [
+    "same",
+    "raise",
+    "lower"
+  ],
+  "card_overlap_types": [
+    "duplicate",
+    "overlaps",
+    "supersedes",
+    "superseded-by",
+    "related"
   ],
   "card_kinds": [
     "gap-closer",
@@ -118,14 +152,14 @@
     "ready",
     "needs-dependency",
     "needs-decision",
-    "close-candidate",
+    "too-large",
+    "hold",
     "stale",
-    "already-done",
-    "too-large"
+    "close-candidate"
   ],
   "card_architecture_change": [
     "none",
-    "small",
+    "moderate",
     "large"
   ],
   "question_kinds": [
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=data/tsv-schemas.json:1 anchor="columns and closed values of every run-folder TSV that I-1 writes" chk=n,n,n,y family=tsv-schema-coverage first=start origin=new: ten TSVs written by waves 1 to 4 have no schema
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
