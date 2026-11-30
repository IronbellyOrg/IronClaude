23aec1b800872d8e7b0e29e56575fd5a5c1786bf
Review one task for spec compliance.

Task brief: (Task 13 of the plan; AC ids T13.AC1, T13.AC2, ... in order of the Acceptance criteria list)
## Task 13: Name the advance verb in the launch guard's text layer

Depends on: Task 11

Edit `src/superclaude/hooks/scripts/launch-level-guard.sh` and `plugins/superclaude/hooks/scripts/launch-level-guard.sh`: the TAMPER `case` pattern (line 455 in the source copy; found with a search for `issue-pipeline[[:space:]]complete`) lists the `complete` forms and the adopt, record and release forms; add the `advance` forms beside the `complete` ones (`*issue-pipeline[[:space:]]advance[[:space:]]*`, `*issue-pipeline[[:space:]]advance` and `*issue_pipeline*advance*`) and extend the comment above it that names the accepted over-match. Add cases to `tests/hooks/test_launch_level_guard.py` next to the existing TAMPER rows: a governed `superclaude issue-pipeline advance ...` command is refused, an ungoverned session is not, and `claim-status` (read-only) is not refused. Run `make sync-dev` so `.claude/` follows.

Acceptance criteria:
- A governed session running `superclaude issue-pipeline advance --repo IronbellyOrg/IronClaude --issue 9 --project-id PVT_x --from Plan --to Implement` is refused with the TAMPER class; `claim-status` and `stage-status` still run.
- The two guard script copies hold the same pattern (the existing registration and parity tests `tests/hooks/test_launch_level_guard_registration.py` and `test_launch_level_guard.py` pass).

Global constraints:
## Constraints

- Every Project write stays with the coordinator under the issue's grant row. The launched agent only writes closed files under `.dev/issues/<N>/`; it never posts, labels or edits a Project field.
- Approval, assignment, trigger-label, approval-label and edit checks (`predicates.approval_of`, `predicates.is_intended_owner`, `predicates.unchanged_since`, `cycle._revalidate`) are not weakened. A person's comment or edit after the first approval still voids it (`edited_after_approval`); a re-run then needs a new approval and the design note says so.
- The ship gate `GOVERNED_LEVELS_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` is not changed. The file holds `True` (opened 2026-11-25); the summary's `False` is out of date. Implement obeys the same gate as the other Statuses.
- A missing or ambiguous tasklist stops the run with outcome `blocked`; no task selects a tasklist by name pattern, date or guess.
- Edit only under `src/superclaude/`, `plugins/superclaude/hooks/`, `tests/` and `docs/`. The `.claude/` copies are produced by `make sync-dev`.
- Automated checks use fake `gh` and Orca runners (the `World` helper of `tests/issue_pipeline/test_complete.py`, the `gh_world` fixture of `tests/issue_watch/test_cycle.py`, the harness of `tests/hooks/test_launch_level_guard.py`); no live issue or Project is touched.
- Coverage of the issue's acceptance criteria: Implement trigger and source Statuses (Tasks 2 to 6, 8), Full from Research, Spec, Plan and Implement (Tasks 8, 9, 11, 14), Full + Submit (Tasks 8, 9), Worktree to In review (Tasks 8, 10, 14), move out of In review (Tasks 6, 12, 14), in-session go-ahead (Tasks 9, 11, 12, 14). Findings: B1 to B3 in Tasks 3 and 6; B4 in Tasks 5, 6, 11; B5 and B6 in Tasks 8, 9, 14; B7 in Task 9; B8 and B9 in Task 8; B10 in Task 12; F-01 in Tasks 9 and 14; F-02 in Tasks 8, 9 and 14; F-03 in Task 12; F-04 in Task 6; F-05 in Tasks 9 and 14; F-06 in Task 13.
Start sha: 23aec1b800872d8e7b0e29e56575fd5a5c1786bf
Diff against the start snapshot:
diff --git a/plugins/superclaude/hooks/scripts/launch-level-guard.sh b/plugins/superclaude/hooks/scripts/launch-level-guard.sh
index bd19ead8e..7a1a4e2dd 100755
--- a/plugins/superclaude/hooks/scripts/launch-level-guard.sh
+++ b/plugins/superclaude/hooks/scripts/launch-level-guard.sh
@@ -451,8 +451,12 @@ if [ "$LL_BRANCH" = tool ]; then
             # tests/issue_pipeline/test_complete.py` stay allowed. Best effort, not a control: the
             # grant-row rule of WORKER-CONTRACT.md is the control. Accepted over-match: a governed
             # command that names issue_pipeline/complete.py (sed, git diff, ruff) is refused.
+            # `issue-pipeline advance` moves the Project Status step by step; it is the
+            # coordinator's alone too and is matched like `complete` (the read-only `claim-status`
+            # and `stage-status` are not). Accepted over-match: any governed command with
+            # "issue_pipeline" before the word "advance" (a path, a grep) is refused.
             # Not matched: names built from strings (getattr, importlib with a split name).
-            case $T in *release-worker* | *release_worker* | *issue-pipeline*adopt-* | *issue-pipeline*record-* | *issue_pipeline*release* | *issue_pipeline*approval_record* | *issue-pipeline[[:space:]]complete[[:space:]]* | *issue-pipeline[[:space:]]complete | *issue_pipeline.complete* | *issue_pipeline/complete.py* | *issue_pipeline*import*complete* | *issue_pipeline*complete.run*) LL_CLASSES+='TAMPER ' ;; esac
+            case $T in *release-worker* | *release_worker* | *issue-pipeline*adopt-* | *issue-pipeline*record-* | *issue_pipeline*release* | *issue_pipeline*approval_record* | *issue-pipeline[[:space:]]complete[[:space:]]* | *issue-pipeline[[:space:]]complete | *issue-pipeline[[:space:]]advance[[:space:]]* | *issue-pipeline[[:space:]]advance | *issue_pipeline*advance* | *issue_pipeline.complete* | *issue_pipeline/complete.py* | *issue_pipeline*import*complete* | *issue_pipeline*complete.run*) LL_CLASSES+='TAMPER ' ;; esac
             LL_CL=0 LL_CF=0 LL_SA=0 # a claude word; a claude launch flag word (whole command); an orca send or ask word
             LL_GLOB=0 # once per command: a glob character in the text
             case $T in *[\*\?\[\{]*) LL_GLOB=1 ;; esac
diff --git a/src/superclaude/cli/issue_pipeline/claim_status.py b/src/superclaude/cli/issue_pipeline/claim_status.py
deleted file mode 100644
index e49dd304c..000000000
--- a/src/superclaude/cli/issue_pipeline/claim_status.py
+++ /dev/null
@@ -1,161 +0,0 @@
-"""The read-only claim-time status of one issue (plan Task 12, design 14.8).
-
-``stage-status`` answers ``no-plan-reply`` when no coordinator plan reply exists, so it
-cannot confirm the claim-time approval at a level without a plan boundary or after an
-in-session go-ahead. This module composes the watcher's own reads and predicates the way
-``cycle._revalidate`` and the approval merge of ``cycle._events`` and ``cycle._approve``
-do, and reports five closed values: approval, assignee, labels, edits since the approval
-and the live Project Status. The first four gate; the Status is data and is never refused.
-
-It issues only read calls (``gh api`` GET and fixed read-only GraphQL queries) and writes
-nothing. Every printed word comes from a closed set; no GitHub text is echoed.
-"""
-
-from __future__ import annotations
-
-import re
-from collections.abc import Callable
-from dataclasses import dataclass
-from datetime import datetime
-
-from superclaude.cli.issue_watch import github as gh
-from superclaude.cli.issue_watch import predicates
-from superclaude.cli.issue_watch.runner import Runner
-
-ACCEPTED = "accepted"
-OTHER_STATUS = "other"
-NO_ITEM = "none"
-STATUS_WORDS = frozenset(
-    {
-        *predicates.ALLOWED_STATUSES,
-        *predicates.IMPLEMENT_SOURCE_STATUSES,
-        "Done",
-    }
-)
-"""The Status names printed as they are; any other live Status prints ``other``."""
-
-_REASON = re.compile(r"[a-z][a-z_]{0,39}")
-
-
-class ClaimRefused(Exception):
-    """A read or an input failed; ``reason`` is a closed word."""
-
-    def __init__(self, reason: str | None) -> None:
-        text = reason if reason and _REASON.fullmatch(reason) else "unreadable"
-        super().__init__(text)
-        self.reason = text
-
-
-@dataclass(frozen=True)
-class ClaimInputs:
-    """What the watcher cycle has and the verb needs: config keys and the store time."""
-
-    trigger_label: str
-    approval_label: str
-    approvers: frozenset[int]
-    excluded_ids: frozenset[int]
-    project_id: str
-    store_created_at: datetime
-
-
-@dataclass(frozen=True)
-class ClaimStatus:
-    issue: int
-    approval: str
-    assignee: str
-    labels: str
-    edited_since_approval: str
-    status: str
-
-    @property
-    def ok(self) -> bool:
-        """True when the four gates hold; the Status never decides."""
-        return (
-            self.approval == ACCEPTED
-            and self.assignee == "own"
-            and self.labels == "ok"
-            and self.edited_since_approval == "no"
-        )
-
-    def lines(self) -> list[str]:
-        return [
-            f"issue: {self.issue}",
-            f"approval: {self.approval}",
-            f"assignee: {self.assignee}",
-            f"labels: {self.labels}",
-            f"edited_since_approval: {self.edited_since_approval}",
-            f"status: {self.status}",
-        ]
-
-
-def _value(read: gh.Read) -> object:
-    if read.value is None:
-        raise ClaimRefused(read.reason)
-    return read.value
-
-
-def _labels_word(trigger_present: bool, approval_present: bool) -> str:
-    if trigger_present and approval_present:
-        return "ok"
-    if approval_present:
-        return "missing_trigger"
-    return "missing_approval" if trigger_present else "missing_both"
-
-
-def claim_status(
-    issue: int,
-    runner: Runner,
-    inputs: ClaimInputs,
-    repo: str,
-    timeout_for: Callable[[], float | None],
-) -> ClaimStatus:
-    """Read the issue and return its closed claim-time status; raises ``ClaimRefused``."""
-    budget = gh.CallBudget()
-    login = _value(gh.user(runner, timeout_for)).login  # type: ignore[attr-defined]
-    snap: predicates.IssueSnapshot = _value(  # type: ignore[assignment]
-        gh.reread(runner, budget, issue, timeout_for, repo=repo)
-    )
-    label_events = _value(gh.events(runner, budget, issue, timeout_for, repo=repo))
-    field_events = _value(
-        gh.approval_events(runner, budget, issue, timeout_for, repo=repo)
-    )
-    events = predicates.merge_approval_events(label_events, field_events)  # type: ignore[arg-type]
-    labels_now = predicates.with_approval_field(snap.labels, events)
-    approval = predicates.approval_of(
-        events,
-        labels_now=labels_now,
-        trigger_label=inputs.trigger_label,
-        approval_label=inputs.approval_label,
-        approvers=inputs.approvers,
-        store_created_at=inputs.store_created_at,
-        excluded_ids=inputs.excluded_ids,
-    )
-    owned, _ = predicates.is_intended_owner(snap.assignees, login)
-    edited = "n/a"
-    if approval.approved:
-        edits = _value(gh.edits(runner, budget, issue, timeout_for, repo=repo))
-        assert approval.approved_at is not None
-        changed = predicates.unchanged_since(
-            approval.approved_at,
-            edits,  # type: ignore[arg-type]
-            events,
-            own_login=login,
-        )
-        edited = "no" if changed is None else "yes"
-    items = _value(gh.project_items(runner, budget, issue, timeout_for, repo=repo))
-    item = predicates.live_item(items, inputs.project_id)  # type: ignore[arg-type]
-    if item is None or item.status_name is None:
-        status = NO_ITEM
-    else:
-        status = item.status_name if item.status_name in STATUS_WORDS else OTHER_STATUS
-    return ClaimStatus(
-        issue=issue,
-        approval=ACCEPTED if approval.approved else (approval.reason or "not_approved"),
-        assignee="own" if owned else "other",
-        labels=_labels_word(
-            inputs.trigger_label in snap.labels,
-            inputs.approval_label in labels_now,
-        ),
-        edited_since_approval=edited,
-        status=status,
-    )
diff --git a/src/superclaude/hooks/scripts/launch-level-guard.sh b/src/superclaude/hooks/scripts/launch-level-guard.sh
index bd19ead8e..7a1a4e2dd 100755
--- a/src/superclaude/hooks/scripts/launch-level-guard.sh
+++ b/src/superclaude/hooks/scripts/launch-level-guard.sh
@@ -451,8 +451,12 @@ if [ "$LL_BRANCH" = tool ]; then
             # tests/issue_pipeline/test_complete.py` stay allowed. Best effort, not a control: the
             # grant-row rule of WORKER-CONTRACT.md is the control. Accepted over-match: a governed
             # command that names issue_pipeline/complete.py (sed, git diff, ruff) is refused.
+            # `issue-pipeline advance` moves the Project Status step by step; it is the
+            # coordinator's alone too and is matched like `complete` (the read-only `claim-status`
+            # and `stage-status` are not). Accepted over-match: any governed command with
+            # "issue_pipeline" before the word "advance" (a path, a grep) is refused.
             # Not matched: names built from strings (getattr, importlib with a split name).
-            case $T in *release-worker* | *release_worker* | *issue-pipeline*adopt-* | *issue-pipeline*record-* | *issue_pipeline*release* | *issue_pipeline*approval_record* | *issue-pipeline[[:space:]]complete[[:space:]]* | *issue-pipeline[[:space:]]complete | *issue_pipeline.complete* | *issue_pipeline/complete.py* | *issue_pipeline*import*complete* | *issue_pipeline*complete.run*) LL_CLASSES+='TAMPER ' ;; esac
+            case $T in *release-worker* | *release_worker* | *issue-pipeline*adopt-* | *issue-pipeline*record-* | *issue_pipeline*release* | *issue_pipeline*approval_record* | *issue-pipeline[[:space:]]complete[[:space:]]* | *issue-pipeline[[:space:]]complete | *issue-pipeline[[:space:]]advance[[:space:]]* | *issue-pipeline[[:space:]]advance | *issue_pipeline*advance* | *issue_pipeline.complete* | *issue_pipeline/complete.py* | *issue_pipeline*import*complete* | *issue_pipeline*complete.run*) LL_CLASSES+='TAMPER ' ;; esac
             LL_CL=0 LL_CF=0 LL_SA=0 # a claude word; a claude launch flag word (whole command); an orca send or ask word
             LL_GLOB=0 # once per command: a glob character in the text
             case $T in *[\*\?\[\{]*) LL_GLOB=1 ;; esac
diff --git a/tests/hooks/test_launch_level_guard_worker.py b/tests/hooks/test_launch_level_guard_worker.py
index 6946a4c82..12198e4de 100644
--- a/tests/hooks/test_launch_level_guard_worker.py
+++ b/tests/hooks/test_launch_level_guard_worker.py
@@ -394,6 +394,37 @@ def test_a_commit_message_with_the_word_complete_is_not_a_tamper(tmp_path):
     _assert_decision(result, tmp_path, "LL-COMMIT", "W", text=True)
 
 
+ADVANCE = (
+    "superclaude issue-pipeline advance --repo IronbellyOrg/IronClaude --issue 9 "
+    "--project-id PVT_x --from Plan --to Implement"
+)
+
+
+@pytest.mark.parametrize(
+    "command",
+    [ADVANCE, "uv run " + ADVANCE, "cd /tmp && superclaude issue-pipeline advance"],
+)
+def test_a_governed_session_cannot_run_the_advance_verb(tmp_path, command):
+    _bind_worker(tmp_path)
+    _assert_decision(
+        _run(_bash(command), tmp_path), tmp_path, "LL-TAMPER", "W", text=True
+    )
+
+
+def test_an_ungoverned_session_may_run_the_advance_verb(tmp_path):
+    assert _allowed(_run(_bash(ADVANCE), tmp_path))
+
+
+def test_claim_status_stays_unclassified_for_a_bound_worker(tmp_path):
+    _bind_worker(tmp_path)
+    assert _allowed(
+        _run(
+            _bash("superclaude issue-pipeline claim-status 12 --repo o/r --json"),
+            tmp_path,
+        )
+    )
+
+
 def test_stage_status_stays_unclassified_for_a_bound_worker(tmp_path):
     """`stage-status` is a read; the guard does not classify it (plan Task 13)."""
     _bind_worker(tmp_path)
diff --git a/tests/issue_pipeline/test_claim_status.py b/tests/issue_pipeline/test_claim_status.py
deleted file mode 100644
index 8790c6c7e..000000000
--- a/tests/issue_pipeline/test_claim_status.py
+++ /dev/null
@@ -1,334 +0,0 @@
-"""Plan Task 12: the read-only ``claim-status`` verb (design 14.8)."""
-
-from __future__ import annotations
-
-import json
-import re
-from datetime import timedelta
-from pathlib import Path
-
-import pytest
-from click.testing import CliRunner
-
-from superclaude.cli.issue_pipeline import claim_status
-from superclaude.cli.issue_pipeline import cli as cli_mod
-from superclaude.cli.issue_pipeline.cli import issue_pipeline_group
-from superclaude.cli.issue_watch import record
-from superclaude.cli.issue_watch.predicates import APPROVAL_FIELD_LABEL
-from tests.issue_watch.conftest import (
-    APPROVER_ID,
-    CYCLE_NOW,
-    FIXED_NOW,
-    OWN_LOGIN,
-    PROJECT_ID,
-    T_APPROVED,
-    FakeClock,
-    GhWorld,
-    default_events,
-    label_event,
-    make_config,
-)
-
-N = 9
-CANARY = "CANARY-claim-status-NO-LEAK"
-LATER = T_APPROVED + timedelta(minutes=1)
-CLOSED_APPROVAL = {
-    "accepted",
-    "not_approved",
-    "events_incomplete",
-    "approval_before_trigger",
-    "approval_before_init",
-}
-
-
-@pytest.fixture
-def home(tmp_path, monkeypatch) -> Path:
-    monkeypatch.setenv("HOME", str(tmp_path / "home"))
-    monkeypatch.setenv("XDG_STATE_HOME", str(tmp_path / "xdg"))
-    record.init_state(tmp_path / "state", FIXED_NOW)
-    return tmp_path
-
-
-def make_world(tmp_path: Path, **config_over: object) -> GhWorld:
-    return GhWorld(FakeClock(CYCLE_NOW), make_config(tmp_path, **config_over))
-
-
-def run_verb(world: GhWorld, monkeypatch, tmp_path: Path, *args: str):
-    """Run ``claim-status`` over the world's runner with the cycle's own config values."""
-    cfg = world.config
-    inputs = claim_status.ClaimInputs(
-        trigger_label=cfg.trigger_label,
-        approval_label=cfg.approval_label,
-        approvers=frozenset({APPROVER_ID}),
-        excluded_ids=cfg.approval_excluded_ids,
-        project_id=cfg.project_id,
-        store_created_at=record.FileStore(cfg.state_dir).load().created_at,
-    )
-    monkeypatch.setattr(cli_mod, "_make_runner", lambda: world.runner)
-    monkeypatch.setattr(cli_mod, "_load_claim_inputs", lambda path: (inputs, cfg.repo))
-    result = CliRunner().invoke(
-        issue_pipeline_group,
-        ["claim-status", str(N), "--repo", cfg.repo, "--config", "unused.json", *args],
-    )
-    assert not world.runner.unexpected, world.runner.unexpected
-    for seconds in world.runner.timeouts:
-        assert 5.0 <= seconds <= 20.0
-    return result
-
-
-def fields(output: str) -> dict[str, str]:
-    return dict(line.split(": ", 1) for line in output.splitlines())
-
-
-def check(world, monkeypatch, tmp_path, *, code: int) -> dict[str, str]:
-    result = run_verb(world, monkeypatch, tmp_path)
-    assert result.exit_code == code, result.output
-    return fields(result.output)
-
-
-# --- accepted ---------------------------------------------------------------------
-
-
-def test_approved_without_a_plan_reply_is_accepted(home, monkeypatch) -> None:
-    world = make_world(home).issue(N)
-    out = check(world, monkeypatch, home, code=0)
-    assert out == {
-        "issue": str(N),
-        "approval": "accepted",
-        "assignee": "own",
-        "labels": "ok",
-        "edited_since_approval": "no",
-        "status": "Research",
-    }
-
-
-def test_approved_through_the_project_field_is_accepted(home, monkeypatch) -> None:
-    world = make_world(home, approval_label=APPROVAL_FIELD_LABEL)
-    world.issue(N, labels=[world.config.trigger_label])  # the field is no REST label
-    out = check(world, monkeypatch, home, code=0)
-    assert out["approval"] == "accepted" and out["labels"] == "ok"
-
-
-def test_an_approved_issue_at_in_review_is_accepted_with_its_status(
-    home, monkeypatch
-) -> None:
-    world = make_world(home).issue(N, items=[{"status": "In review"}])
-    out = check(world, monkeypatch, home, code=0)
-    assert out["approval"] == "accepted" and out["status"] == "In review"
-
-
-@pytest.mark.parametrize(
-    ("items", "word"),
-    [
-        ([{"status": CANARY}], "other"),
-        ([{"status": None}], "none"),
-        ([], "none"),
-        ([{"archived": True}], "none"),
-        ([{"project_id": "PVT_elsewhere"}], "none"),
-        ([{"status": "Implement"}], "Implement"),
-    ],
-)
-def test_no_status_is_refused_and_unknown_text_is_not_echoed(
-    home, monkeypatch, items, word
-) -> None:
-    world = make_world(home).issue(N, items=items)
-    result = run_verb(world, monkeypatch, home)
-    assert result.exit_code == 0, result.output
-    assert fields(result.output)["status"] == word
-    assert CANARY not in result.output
-
-
-# --- refusals: each prints its closed word and exits non-zero ------------------------
-
-
-def test_a_revoked_approval(home, monkeypatch) -> None:
-    world = make_world(home)
-    off = label_event(
-        3, "unlabeled", world.config.approval_label, LATER, actor_id=APPROVER_ID
-    )
-    world.issue(N, events=[*default_events(world.config), off])
-    out = check(world, monkeypatch, home, code=1)
-    assert out["approval"] == "not_approved"
-    assert out["edited_since_approval"] == "n/a"
-
-
-def test_a_reassigned_issue(home, monkeypatch) -> None:
-    world = make_world(home).issue(N, assignees=["someone-else"])
-    out = check(world, monkeypatch, home, code=1)
-    assert out["assignee"] == "other" and out["approval"] == "accepted"
-
-
-def test_a_removed_trigger_label(home, monkeypatch) -> None:
-    world = make_world(home)
-    world.issue(N, labels=[world.config.approval_label])
-    out = check(world, monkeypatch, home, code=1)
-    assert out["labels"] == "missing_trigger" and out["approval"] == "accepted"
-
-
-def test_a_removed_approval_label(home, monkeypatch) -> None:
-    world = make_world(home, approval_label="plan-approved")
-    world.issue(N, labels=[world.config.trigger_label])
-    out = check(world, monkeypatch, home, code=1)
-    assert out["labels"] == "missing_approval" and out["approval"] == "not_approved"
-
-
-def test_an_edit_after_the_approval(home, monkeypatch) -> None:
-    world = make_world(home).issue(
-        N,
-        edits={
-            "comments": [
-                {"id": 77, "author": "a-person", "created_at": LATER, "edited_at": None}
-            ]
-        },
-    )
-    out = check(world, monkeypatch, home, code=1)
-    assert out["edited_since_approval"] == "yes" and out["approval"] == "accepted"
-
-
-def test_an_own_login_comment_after_the_approval_is_no_edit(home, monkeypatch) -> None:
-    world = make_world(home).issue(
-        N,
-        edits={
-            "comments": [
-                {"id": 77, "author": OWN_LOGIN, "created_at": LATER, "edited_at": None}
-            ]
-        },
-    )
-    out = check(world, monkeypatch, home, code=0)
-    assert out["edited_since_approval"] == "no"
-
-
-def test_an_unapproved_issue_prints_the_reason(home, monkeypatch) -> None:
-    world = make_world(home).issue(N, events=default_events(make_config(home))[:1])
-    out = check(world, monkeypatch, home, code=1)
-    assert out["approval"] in CLOSED_APPROVAL - {"accepted"}
-
-
-def test_a_failed_read_prints_a_closed_refusal_and_nothing_else(
-    home, monkeypatch
-) -> None:
-    world = make_world(home).issue(N)
-    world.fail("events", "failed", n=N)
-    result = run_verb(world, monkeypatch, home)
-    assert result.exit_code == 1
-    assert re.fullmatch(r"refused:[a-z_]+\n", result.output), result.output
-
-
-# --- the real loader --------------------------------------------------------------------
-
-
-def test_the_loader_reads_the_store_and_the_config_and_writes_nothing(
-    home, monkeypatch
-) -> None:
-    cfg = make_config(home)
-    path = home / "issue-watch.json"
-    path.write_text(
-        json.dumps(
-            {
-                "schema_version": 1,
-                "project_id": PROJECT_ID,
-                "worktree": str(cfg.worktree),
-                "approvers_file": str(cfg.approvers_file),
-                "state_dir": str(cfg.state_dir),
-                "approval_excluded_ids": [5],
-            }
-        )
-    )
-    before = sorted(p.name for p in home.rglob("*"))
-    inputs, repo = cli_mod._load_claim_inputs(path)
-    assert sorted(p.name for p in home.rglob("*")) == before
-    assert inputs.approvers == frozenset({APPROVER_ID})
-    assert inputs.excluded_ids == frozenset({5})
-    assert inputs.store_created_at == FIXED_NOW and inputs.project_id == PROJECT_ID
-    assert repo == cfg.repo
-
-
-def test_a_missing_store_is_a_closed_refusal_before_any_call(
-    tmp_path, monkeypatch
-) -> None:
-    cfg = make_config(tmp_path)  # no store was initialised
-    path = tmp_path / "issue-watch.json"
-    path.write_text(
-        json.dumps(
-            {
-                "schema_version": 1,
-                "project_id": PROJECT_ID,
-                "worktree": str(cfg.worktree),
-                "approvers_file": str(cfg.approvers_file),
-                "state_dir": str(cfg.state_dir),
-            }
-        )
-    )
-    world = GhWorld(FakeClock(CYCLE_NOW), cfg)
-    monkeypatch.setattr(cli_mod, "_make_runner", lambda: world.runner)
-    result = CliRunner().invoke(
-        issue_pipeline_group, ["claim-status", str(N), "--config", str(path)]
-    )
-    assert result.exit_code == 1 and result.output == "refused:store_missing\n"
-    assert world.runner.calls == []
-
-
-def test_a_repo_that_differs_from_the_configs_is_refused_before_any_call(
-    home, monkeypatch
-) -> None:
-    world = make_world(home).issue(N)
-    result = run_verb(world, monkeypatch, home)
-    cfg = world.config
-    inputs = claim_status.ClaimInputs(
-        "t", "a", frozenset(), frozenset(), "P", FIXED_NOW
-    )
-    monkeypatch.setattr(cli_mod, "_load_claim_inputs", lambda path: (inputs, cfg.repo))
-    calls = len(world.runner.calls)
-    again = CliRunner().invoke(
-        issue_pipeline_group,
-        ["claim-status", str(N), "--repo", "Other/Repo", "--config", "x.json"],
-    )
-    assert result.exit_code == 0
-    assert again.exit_code == 1 and again.output == "refused:repo-mismatch\n"
-    assert len(world.runner.calls) == calls
-
-
-def test_a_bad_repo_is_refused_before_any_call(monkeypatch) -> None:
-    result = CliRunner().invoke(
-        issue_pipeline_group, ["claim-status", str(N), "--repo", "a/b/c"]
-    )
-    assert result.exit_code == 1 and result.output == "refused:bad-repo\n"
-
-
-def test_claim_status_help_exits_zero() -> None:
-    result = CliRunner().invoke(issue_pipeline_group, ["claim-status", "--help"])
-    assert result.exit_code == 0
-    assert "--repo" in result.output and "--config" in result.output
-
-
-# --- read-only proof ---------------------------------------------------------------------
-
-
-def test_the_verb_only_reads_and_writes_nothing(home, monkeypatch) -> None:
-    world = make_world(home).issue(N)
-    before = sorted(p.name for p in home.rglob("*"))
-    result = run_verb(world, monkeypatch, home)
-    assert result.exit_code == 0, result.output
-    assert sorted(p.name for p in home.rglob("*")) == before
-    argvs = world.gh_argvs
-    assert argvs and all(a[0] == "gh" for a in argvs)
-    for argv in map(list, argvs):
-        text = " ".join(argv)
-        assert not re.search(
-            r"mutation|--method (POST|PUT|PATCH|DELETE)|-X |orca", text
-        )
-        if argv[:3] == ["gh", "api", "graphql"]:
-            assert next(a for a in argv if a.startswith("query=")).startswith(
-                "query=query("
-            )
-        elif argv[:3] != ["gh", "api", "user"]:
-            assert argv[2:4] == ["--method", "GET"], argv
-    assert not [c for c in world.runner.calls if c[0][0] != "gh"]
-
-
-def test_the_module_names_no_write_form() -> None:
-    source = Path(claim_status.__file__).read_text("utf-8")
-    assert not re.search(
-        r'"POST"|"PUT"|"PATCH"|"DELETE"|\bmutation\b|\bopen\(|write_|\.mkdir|subprocess',
-        source,
-    )
--- new file src/superclaude/cli/issue_pipeline/claim_status.py ---
diff --git a/src/superclaude/cli/issue_pipeline/claim_status.py b/src/superclaude/cli/issue_pipeline/claim_status.py
new file mode 100644
index 000000000..e49dd304c
--- /dev/null
+++ b/src/superclaude/cli/issue_pipeline/claim_status.py
@@ -0,0 +1,161 @@
+"""The read-only claim-time status of one issue (plan Task 12, design 14.8).
+
+``stage-status`` answers ``no-plan-reply`` when no coordinator plan reply exists, so it
+cannot confirm the claim-time approval at a level without a plan boundary or after an
+in-session go-ahead. This module composes the watcher's own reads and predicates the way
+``cycle._revalidate`` and the approval merge of ``cycle._events`` and ``cycle._approve``
+do, and reports five closed values: approval, assignee, labels, edits since the approval
+and the live Project Status. The first four gate; the Status is data and is never refused.
+
+It issues only read calls (``gh api`` GET and fixed read-only GraphQL queries) and writes
+nothing. Every printed word comes from a closed set; no GitHub text is echoed.
+"""
+
+from __future__ import annotations
+
+import re
+from collections.abc import Callable
+from dataclasses import dataclass
+from datetime import datetime
+
+from superclaude.cli.issue_watch import github as gh
+from superclaude.cli.issue_watch import predicates
+from superclaude.cli.issue_watch.runner import Runner
+
+ACCEPTED = "accepted"
+OTHER_STATUS = "other"
+NO_ITEM = "none"
+STATUS_WORDS = frozenset(
+    {
+        *predicates.ALLOWED_STATUSES,
+        *predicates.IMPLEMENT_SOURCE_STATUSES,
+        "Done",
+    }
+)
+"""The Status names printed as they are; any other live Status prints ``other``."""
+
+_REASON = re.compile(r"[a-z][a-z_]{0,39}")
+
+
+class ClaimRefused(Exception):
+    """A read or an input failed; ``reason`` is a closed word."""
+
+    def __init__(self, reason: str | None) -> None:
+        text = reason if reason and _REASON.fullmatch(reason) else "unreadable"
+        super().__init__(text)
+        self.reason = text
+
+
+@dataclass(frozen=True)
+class ClaimInputs:
+    """What the watcher cycle has and the verb needs: config keys and the store time."""
+
+    trigger_label: str
+    approval_label: str
+    approvers: frozenset[int]
+    excluded_ids: frozenset[int]
+    project_id: str
+    store_created_at: datetime
+
+
+@dataclass(frozen=True)
+class ClaimStatus:
+    issue: int
+    approval: str
+    assignee: str
+    labels: str
+    edited_since_approval: str
+    status: str
+
+    @property
+    def ok(self) -> bool:
+        """True when the four gates hold; the Status never decides."""
+        return (
+            self.approval == ACCEPTED
+            and self.assignee == "own"
+            and self.labels == "ok"
+            and self.edited_since_approval == "no"
+        )
+
+    def lines(self) -> list[str]:
+        return [
+            f"issue: {self.issue}",
+            f"approval: {self.approval}",
+            f"assignee: {self.assignee}",
+            f"labels: {self.labels}",
+            f"edited_since_approval: {self.edited_since_approval}",
+            f"status: {self.status}",
+        ]
+
+
+def _value(read: gh.Read) -> object:
+    if read.value is None:
+        raise ClaimRefused(read.reason)
+    return read.value
+
+
+def _labels_word(trigger_present: bool, approval_present: bool) -> str:
+    if trigger_present and approval_present:
+        return "ok"
+    if approval_present:
+        return "missing_trigger"
+    return "missing_approval" if trigger_present else "missing_both"
+
+
+def claim_status(
+    issue: int,
+    runner: Runner,
+    inputs: ClaimInputs,
+    repo: str,
+    timeout_for: Callable[[], float | None],
+) -> ClaimStatus:
+    """Read the issue and return its closed claim-time status; raises ``ClaimRefused``."""
+    budget = gh.CallBudget()
+    login = _value(gh.user(runner, timeout_for)).login  # type: ignore[attr-defined]
+    snap: predicates.IssueSnapshot = _value(  # type: ignore[assignment]
+        gh.reread(runner, budget, issue, timeout_for, repo=repo)
+    )
+    label_events = _value(gh.events(runner, budget, issue, timeout_for, repo=repo))
+    field_events = _value(
+        gh.approval_events(runner, budget, issue, timeout_for, repo=repo)
+    )
+    events = predicates.merge_approval_events(label_events, field_events)  # type: ignore[arg-type]
+    labels_now = predicates.with_approval_field(snap.labels, events)
+    approval = predicates.approval_of(
+        events,
+        labels_now=labels_now,
+        trigger_label=inputs.trigger_label,
+        approval_label=inputs.approval_label,
+        approvers=inputs.approvers,
+        store_created_at=inputs.store_created_at,
+        excluded_ids=inputs.excluded_ids,
+    )
+    owned, _ = predicates.is_intended_owner(snap.assignees, login)
+    edited = "n/a"
+    if approval.approved:
+        edits = _value(gh.edits(runner, budget, issue, timeout_for, repo=repo))
+        assert approval.approved_at is not None
+        changed = predicates.unchanged_since(
+            approval.approved_at,
+            edits,  # type: ignore[arg-type]
+            events,
+            own_login=login,
+        )
+        edited = "no" if changed is None else "yes"
+    items = _value(gh.project_items(runner, budget, issue, timeout_for, repo=repo))
+    item = predicates.live_item(items, inputs.project_id)  # type: ignore[arg-type]
+    if item is None or item.status_name is None:
+        status = NO_ITEM
+    else:
+        status = item.status_name if item.status_name in STATUS_WORDS else OTHER_STATUS
+    return ClaimStatus(
+        issue=issue,
+        approval=ACCEPTED if approval.approved else (approval.reason or "not_approved"),
+        assignee="own" if owned else "other",
+        labels=_labels_word(
+            inputs.trigger_label in snap.labels,
+            inputs.approval_label in labels_now,
+        ),
+        edited_since_approval=edited,
+        status=status,
+    )
--- new file tests/issue_pipeline/test_claim_status.py ---
diff --git a/tests/issue_pipeline/test_claim_status.py b/tests/issue_pipeline/test_claim_status.py
new file mode 100644
index 000000000..8790c6c7e
--- /dev/null
+++ b/tests/issue_pipeline/test_claim_status.py
@@ -0,0 +1,334 @@
+"""Plan Task 12: the read-only ``claim-status`` verb (design 14.8)."""
+
+from __future__ import annotations
+
+import json
+import re
+from datetime import timedelta
+from pathlib import Path
+
+import pytest
+from click.testing import CliRunner
+
+from superclaude.cli.issue_pipeline import claim_status
+from superclaude.cli.issue_pipeline import cli as cli_mod
+from superclaude.cli.issue_pipeline.cli import issue_pipeline_group
+from superclaude.cli.issue_watch import record
+from superclaude.cli.issue_watch.predicates import APPROVAL_FIELD_LABEL
+from tests.issue_watch.conftest import (
+    APPROVER_ID,
+    CYCLE_NOW,
+    FIXED_NOW,
+    OWN_LOGIN,
+    PROJECT_ID,
+    T_APPROVED,
+    FakeClock,
+    GhWorld,
+    default_events,
+    label_event,
+    make_config,
+)
+
+N = 9
+CANARY = "CANARY-claim-status-NO-LEAK"
+LATER = T_APPROVED + timedelta(minutes=1)
+CLOSED_APPROVAL = {
+    "accepted",
+    "not_approved",
+    "events_incomplete",
+    "approval_before_trigger",
+    "approval_before_init",
+}
+
+
+@pytest.fixture
+def home(tmp_path, monkeypatch) -> Path:
+    monkeypatch.setenv("HOME", str(tmp_path / "home"))
+    monkeypatch.setenv("XDG_STATE_HOME", str(tmp_path / "xdg"))
+    record.init_state(tmp_path / "state", FIXED_NOW)
+    return tmp_path
+
+
+def make_world(tmp_path: Path, **config_over: object) -> GhWorld:
+    return GhWorld(FakeClock(CYCLE_NOW), make_config(tmp_path, **config_over))
+
+
+def run_verb(world: GhWorld, monkeypatch, tmp_path: Path, *args: str):
+    """Run ``claim-status`` over the world's runner with the cycle's own config values."""
+    cfg = world.config
+    inputs = claim_status.ClaimInputs(
+        trigger_label=cfg.trigger_label,
+        approval_label=cfg.approval_label,
+        approvers=frozenset({APPROVER_ID}),
+        excluded_ids=cfg.approval_excluded_ids,
+        project_id=cfg.project_id,
+        store_created_at=record.FileStore(cfg.state_dir).load().created_at,
+    )
+    monkeypatch.setattr(cli_mod, "_make_runner", lambda: world.runner)
+    monkeypatch.setattr(cli_mod, "_load_claim_inputs", lambda path: (inputs, cfg.repo))
+    result = CliRunner().invoke(
+        issue_pipeline_group,
+        ["claim-status", str(N), "--repo", cfg.repo, "--config", "unused.json", *args],
+    )
+    assert not world.runner.unexpected, world.runner.unexpected
+    for seconds in world.runner.timeouts:
+        assert 5.0 <= seconds <= 20.0
+    return result
+
+
+def fields(output: str) -> dict[str, str]:
+    return dict(line.split(": ", 1) for line in output.splitlines())
+
+
+def check(world, monkeypatch, tmp_path, *, code: int) -> dict[str, str]:
+    result = run_verb(world, monkeypatch, tmp_path)
+    assert result.exit_code == code, result.output
+    return fields(result.output)
+
+
+# --- accepted ---------------------------------------------------------------------
+
+
+def test_approved_without_a_plan_reply_is_accepted(home, monkeypatch) -> None:
+    world = make_world(home).issue(N)
+    out = check(world, monkeypatch, home, code=0)
+    assert out == {
+        "issue": str(N),
+        "approval": "accepted",
+        "assignee": "own",
+        "labels": "ok",
+        "edited_since_approval": "no",
+        "status": "Research",
+    }
+
+
+def test_approved_through_the_project_field_is_accepted(home, monkeypatch) -> None:
+    world = make_world(home, approval_label=APPROVAL_FIELD_LABEL)
+    world.issue(N, labels=[world.config.trigger_label])  # the field is no REST label
+    out = check(world, monkeypatch, home, code=0)
+    assert out["approval"] == "accepted" and out["labels"] == "ok"
+
+
+def test_an_approved_issue_at_in_review_is_accepted_with_its_status(
+    home, monkeypatch
+) -> None:
+    world = make_world(home).issue(N, items=[{"status": "In review"}])
+    out = check(world, monkeypatch, home, code=0)
+    assert out["approval"] == "accepted" and out["status"] == "In review"
+
+
+@pytest.mark.parametrize(
+    ("items", "word"),
+    [
+        ([{"status": CANARY}], "other"),
+        ([{"status": None}], "none"),
+        ([], "none"),
+        ([{"archived": True}], "none"),
+        ([{"project_id": "PVT_elsewhere"}], "none"),
+        ([{"status": "Implement"}], "Implement"),
+    ],
+)
+def test_no_status_is_refused_and_unknown_text_is_not_echoed(
+    home, monkeypatch, items, word
+) -> None:
+    world = make_world(home).issue(N, items=items)
+    result = run_verb(world, monkeypatch, home)
+    assert result.exit_code == 0, result.output
+    assert fields(result.output)["status"] == word
+    assert CANARY not in result.output
+
+
+# --- refusals: each prints its closed word and exits non-zero ------------------------
+
+
+def test_a_revoked_approval(home, monkeypatch) -> None:
+    world = make_world(home)
+    off = label_event(
+        3, "unlabeled", world.config.approval_label, LATER, actor_id=APPROVER_ID
+    )
+    world.issue(N, events=[*default_events(world.config), off])
+    out = check(world, monkeypatch, home, code=1)
+    assert out["approval"] == "not_approved"
+    assert out["edited_since_approval"] == "n/a"
+
+
+def test_a_reassigned_issue(home, monkeypatch) -> None:
+    world = make_world(home).issue(N, assignees=["someone-else"])
+    out = check(world, monkeypatch, home, code=1)
+    assert out["assignee"] == "other" and out["approval"] == "accepted"
+
+
+def test_a_removed_trigger_label(home, monkeypatch) -> None:
+    world = make_world(home)
+    world.issue(N, labels=[world.config.approval_label])
+    out = check(world, monkeypatch, home, code=1)
+    assert out["labels"] == "missing_trigger" and out["approval"] == "accepted"
+
+
+def test_a_removed_approval_label(home, monkeypatch) -> None:
+    world = make_world(home, approval_label="plan-approved")
+    world.issue(N, labels=[world.config.trigger_label])
+    out = check(world, monkeypatch, home, code=1)
+    assert out["labels"] == "missing_approval" and out["approval"] == "not_approved"
+
+
+def test_an_edit_after_the_approval(home, monkeypatch) -> None:
+    world = make_world(home).issue(
+        N,
+        edits={
+            "comments": [
+                {"id": 77, "author": "a-person", "created_at": LATER, "edited_at": None}
+            ]
+        },
+    )
+    out = check(world, monkeypatch, home, code=1)
+    assert out["edited_since_approval"] == "yes" and out["approval"] == "accepted"
+
+
+def test_an_own_login_comment_after_the_approval_is_no_edit(home, monkeypatch) -> None:
+    world = make_world(home).issue(
+        N,
+        edits={
+            "comments": [
+                {"id": 77, "author": OWN_LOGIN, "created_at": LATER, "edited_at": None}
+            ]
+        },
+    )
+    out = check(world, monkeypatch, home, code=0)
+    assert out["edited_since_approval"] == "no"
+
+
+def test_an_unapproved_issue_prints_the_reason(home, monkeypatch) -> None:
+    world = make_world(home).issue(N, events=default_events(make_config(home))[:1])
+    out = check(world, monkeypatch, home, code=1)
+    assert out["approval"] in CLOSED_APPROVAL - {"accepted"}
+
+
+def test_a_failed_read_prints_a_closed_refusal_and_nothing_else(
+    home, monkeypatch
+) -> None:
+    world = make_world(home).issue(N)
+    world.fail("events", "failed", n=N)
+    result = run_verb(world, monkeypatch, home)
+    assert result.exit_code == 1
+    assert re.fullmatch(r"refused:[a-z_]+\n", result.output), result.output
+
+
+# --- the real loader --------------------------------------------------------------------
+
+
+def test_the_loader_reads_the_store_and_the_config_and_writes_nothing(
+    home, monkeypatch
+) -> None:
+    cfg = make_config(home)
+    path = home / "issue-watch.json"
+    path.write_text(
+        json.dumps(
+            {
+                "schema_version": 1,
+                "project_id": PROJECT_ID,
+                "worktree": str(cfg.worktree),
+                "approvers_file": str(cfg.approvers_file),
+                "state_dir": str(cfg.state_dir),
+                "approval_excluded_ids": [5],
+            }
+        )
+    )
+    before = sorted(p.name for p in home.rglob("*"))
+    inputs, repo = cli_mod._load_claim_inputs(path)
+    assert sorted(p.name for p in home.rglob("*")) == before
+    assert inputs.approvers == frozenset({APPROVER_ID})
+    assert inputs.excluded_ids == frozenset({5})
+    assert inputs.store_created_at == FIXED_NOW and inputs.project_id == PROJECT_ID
+    assert repo == cfg.repo
+
+
+def test_a_missing_store_is_a_closed_refusal_before_any_call(
+    tmp_path, monkeypatch
+) -> None:
+    cfg = make_config(tmp_path)  # no store was initialised
+    path = tmp_path / "issue-watch.json"
+    path.write_text(
+        json.dumps(
+            {
+                "schema_version": 1,
+                "project_id": PROJECT_ID,
+                "worktree": str(cfg.worktree),
+                "approvers_file": str(cfg.approvers_file),
+                "state_dir": str(cfg.state_dir),
+            }
+        )
+    )
+    world = GhWorld(FakeClock(CYCLE_NOW), cfg)
+    monkeypatch.setattr(cli_mod, "_make_runner", lambda: world.runner)
+    result = CliRunner().invoke(
+        issue_pipeline_group, ["claim-status", str(N), "--config", str(path)]
+    )
+    assert result.exit_code == 1 and result.output == "refused:store_missing\n"
+    assert world.runner.calls == []
+
+
+def test_a_repo_that_differs_from_the_configs_is_refused_before_any_call(
+    home, monkeypatch
+) -> None:
+    world = make_world(home).issue(N)
+    result = run_verb(world, monkeypatch, home)
+    cfg = world.config
+    inputs = claim_status.ClaimInputs(
+        "t", "a", frozenset(), frozenset(), "P", FIXED_NOW
+    )
+    monkeypatch.setattr(cli_mod, "_load_claim_inputs", lambda path: (inputs, cfg.repo))
+    calls = len(world.runner.calls)
+    again = CliRunner().invoke(
+        issue_pipeline_group,
+        ["claim-status", str(N), "--repo", "Other/Repo", "--config", "x.json"],
+    )
+    assert result.exit_code == 0
+    assert again.exit_code == 1 and again.output == "refused:repo-mismatch\n"
+    assert len(world.runner.calls) == calls
+
+
+def test_a_bad_repo_is_refused_before_any_call(monkeypatch) -> None:
+    result = CliRunner().invoke(
+        issue_pipeline_group, ["claim-status", str(N), "--repo", "a/b/c"]
+    )
+    assert result.exit_code == 1 and result.output == "refused:bad-repo\n"
+
+
+def test_claim_status_help_exits_zero() -> None:
+    result = CliRunner().invoke(issue_pipeline_group, ["claim-status", "--help"])
+    assert result.exit_code == 0
+    assert "--repo" in result.output and "--config" in result.output
+
+
+# --- read-only proof ---------------------------------------------------------------------
+
+
+def test_the_verb_only_reads_and_writes_nothing(home, monkeypatch) -> None:
+    world = make_world(home).issue(N)
+    before = sorted(p.name for p in home.rglob("*"))
+    result = run_verb(world, monkeypatch, home)
+    assert result.exit_code == 0, result.output
+    assert sorted(p.name for p in home.rglob("*")) == before
+    argvs = world.gh_argvs
+    assert argvs and all(a[0] == "gh" for a in argvs)
+    for argv in map(list, argvs):
+        text = " ".join(argv)
+        assert not re.search(
+            r"mutation|--method (POST|PUT|PATCH|DELETE)|-X |orca", text
+        )
+        if argv[:3] == ["gh", "api", "graphql"]:
+            assert next(a for a in argv if a.startswith("query=")).startswith(
+                "query=query("
+            )
+        elif argv[:3] != ["gh", "api", "user"]:
+            assert argv[2:4] == ["--method", "GET"], argv
+    assert not [c for c in world.runner.calls if c[0][0] != "gh"]
+
+
+def test_the_module_names_no_write_form() -> None:
+    source = Path(claim_status.__file__).read_text("utf-8")
+    assert not re.search(
+        r'"POST"|"PUT"|"PATCH"|"DELETE"|\bmutation\b|\bopen\(|write_|\.mkdir|subprocess',
+        source,
+    )

Codegraph context: index_state: fresh, checked_at: 2026-11-29T14:09:04Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-891, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-891. Call codegraph only when index_state: fresh, never to widen scope. Q2b: dependents listed in the Q2b section below, if any.
Q2b (Grep floor): the guard script has two copies (src/superclaude/hooks/scripts and plugins/superclaude/hooks/scripts), both in the diff and byte-identical per implementer; the .claude/ copies are gitignored sync output and not part of the diff. Implementer disclosure: the new tests are in tests/hooks/test_launch_level_guard_worker.py, next to the existing issue-pipeline complete TAMPER rows, not in tests/hooks/test_launch_level_guard.py as the plan names; judge whether the AC is met in substance and whether the placement is a breach of an instruction.
Delta diff from the previous reviewed tree (empty on the first review):
Earlier blocking findings of this start (empty on the first review):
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
