"""The verbs end to end on the stateful fake ClickUp and the fake GitHub reader."""

import json

import pytest

from . import planrun, world
from .kit import TOKEN, Flow, fill_texts, iterclick
from .loader import load_lib

REPO = planrun.REPO_NAME


def link(n):
    return f"https://github.com/{REPO}/issues/{n}"


def handoff(tmp_path, numbers=(1, 2)):
    folder = tmp_path / "handoff"
    folder.mkdir()
    rows = [
        {"key": n, "repo": REPO, "num": n, "owner": "Ceri", "title": f"story {n}"}
        for n in numbers
    ]
    (folder / "stories.json").write_text(json.dumps(rows), encoding="utf-8")
    return folder


def old_world(w):
    """The previous iteration as people made it by hand: a feature item and one task item that links issues 1 and 2."""
    feature = w.add("Old feature")
    task = w.add(
        "Ceri: old work (2 issues)",
        parent=feature,
        assignees=[9000201],
        description=f"GitHub issues (2):\n- web #1: story 1 - {link(1)}\n- web #2: story 2 - {link(2)}",
    )
    stray = w.add("A stray task", assignees=[9000202])
    return feature, task, stray


def posts(w, task_id):
    return [r for r in w.writes() if r["path"] == f"/task/{task_id}/comment"]


def test_intake_to_preview_reads_only_and_waits_for_the_approver(tmp_path, monkeypatch):
    f = Flow(tmp_path, monkeypatch)
    preview = f.to_preview()
    assert (
        "ITERCLICK preview wait" in preview.text
        and "outcome: awaiting-approval" in preview.text
    )
    assert f.world.writes() == [] and all(r["has_auth"] for r in f.world.requests)
    text = (f.run_dir / "preview.md").read_text(encoding="utf-8")
    assert (
        f"approved {f.code()} create" in text
        and "Ceri: iteration 4, Alpha work (2 issues)" in text
    )


def test_the_approved_line_creates_the_items_with_parent_assignee_and_due_date_and_reads_each_back(
    tmp_path, monkeypatch
):
    f = Flow(tmp_path, monkeypatch)
    f.to_preview()
    done = f.apply("create")
    assert (
        done.code == 0
        and "outcome: complete" in done.text
        and "created=5/5" in done.text
    )
    by_name = {t["name"]: t for t in f.world.tasks.values()}
    feature = by_name["Sample iteration 4: Alpha work"]
    task = by_name["Ceri: iteration 4, Alpha work (2 issues)"]
    assert task["parent"] == feature["id"] and feature["parent"] is None
    assert [a["id"] for a in task["assignees"]] == [9000201] and feature[
        "assignees"
    ] == []
    assert (
        task["due_date"] == feature["due_date"] == str(f.load("items.json")["due_ms"])
    )
    assert (
        sum(
            r["method"] == "GET" and r["path"] == f"/task/{task['id']}"
            for r in f.world.requests
        )
        >= 1
    )
    states = [
        json.loads(ln)["state"]
        for ln in (f.run_dir / "record.jsonl").read_text().splitlines()
    ]
    assert states == ["creating", "created"] * 5


def test_a_task_that_does_not_read_back_as_planned_is_reported_not_called_a_success(
    tmp_path, monkeypatch
):
    f = Flow(tmp_path, monkeypatch)
    f.to_preview()
    real = f.world._view
    f.world._view = lambda t: (
        {**real(t), "assignees": []}
        if t["name"].startswith("Rhea: iteration 4, Beta")
        else real(t)
    )
    done = f.apply("create")
    assert done.code == 1 and "ITERCLICK apply stop" in done.text
    assert (
        "outcome: partial" in done.text
        and "did not match the plan: assignee" in done.text
    )
    assert "partial" in (f.run_dir / "result.md").read_text(encoding="utf-8")


def test_a_lost_reply_is_found_by_name_on_the_rerun_and_nothing_is_created_twice(
    tmp_path, monkeypatch
):
    f = Flow(tmp_path, monkeypatch)
    f.to_preview()
    f.world.lose_next_create = True
    first = f.apply("create")
    assert first.code == 1 and "E-CLK-WRITE-FAILED" in first.text
    second = f.apply("create")
    assert second.code == 0 and "created=5/5" in second.text
    assert len(f.world.tasks) == 5 and len(set(f.world.names())) == 5


def test_an_uncertain_create_that_is_not_in_the_list_is_not_sent_again_unless_the_person_says_so(
    tmp_path, monkeypatch
):
    f = Flow(tmp_path, monkeypatch)
    f.to_preview()
    f.world.lose_next_create = True
    f.apply("create")
    f.world.tasks.clear()  # the create never happened after all
    posts_before = len(f.world.writes())
    stop = f.apply("create")
    assert (
        stop.code == 1
        and "E-CLK-UNCERTAIN" in stop.text
        and len(f.world.writes()) == posts_before
    )
    key = json.dumps(["feature", "alpha"])
    assert f"item key {key}" in stop.text  # the stop prints the key to give back
    assert "E-CLK-RESEND" in f.apply("create", extra=("--resend", "nonsense")).text
    again = f.apply("create", extra=("--resend", "create:" + key))
    assert again.code == 0 and len(f.world.tasks) == 5


@pytest.mark.parametrize("line_change", ["stale", "word", "person"])
def test_a_line_that_is_not_exact_or_not_from_the_approver_writes_nothing(
    tmp_path, monkeypatch, line_change
):
    f = Flow(tmp_path, monkeypatch)
    f.to_preview()
    if line_change == "stale":
        done = f.main(
            "apply",
            "--run",
            str(f.run_dir),
            "--approved",
            "approved 000000000000 create",
            "--by",
            "ceri",
        )
        assert "E-CLK-APPROVAL-STALE" in done.text
    elif line_change == "word":
        done = f.main(
            "apply",
            "--run",
            str(f.run_dir),
            "--approved",
            f"approved {f.code()} create everything",
            "--by",
            "ceri",
        )
        assert "E-CLK-APPROVAL-REFUSED" in done.text
    else:
        done = f.apply("create", by="rhea")
        assert "E-CLK-APPROVAL-REFUSED" in done.text
    assert done.code == 1 and f.world.writes() == []


def test_a_dry_run_lists_every_call_and_sends_no_write(tmp_path, monkeypatch):
    f = Flow(tmp_path, monkeypatch)
    f.to_preview()
    done = f.apply("create", dry=True)
    assert (
        done.code == 0 and "writes_sent=0" in done.text and "POST /list/" in done.text
    )
    assert f.world.writes() == [] and not (f.run_dir / "record.jsonl").exists()
    assert len((f.run_dir / "dry-run.txt").read_text().splitlines()) == 5


def test_a_second_apply_at_the_same_time_is_refused_and_writes_nothing(
    tmp_path, monkeypatch
):
    import fcntl

    f = Flow(tmp_path, monkeypatch)
    f.to_preview()
    with open(f.run_dir / "apply.lock", "a") as held:
        fcntl.flock(held, fcntl.LOCK_EX | fcntl.LOCK_NB)  # another apply holds the run
        busy = f.apply("create")
    assert busy.code == 1 and "E-CLK-BUSY" in busy.text and f.world.writes() == []
    assert not (
        f.run_dir / "approval.json"
    ).exists()  # the refused call changed nothing
    assert f.apply("create").code == 0  # the lock is gone when that apply ends


def test_old_items_are_settled_as_approved_with_the_comment_before_the_close_and_time_untouched(
    tmp_path, monkeypatch
):
    w = world.World()
    feature, task, stray = old_world(w)
    f = Flow(tmp_path, monkeypatch, w=w, gh=world.Gh(closed={f"{REPO}#1": "completed"}))
    f.to_preview(previous=handoff(tmp_path))
    shown = (f.run_dir / "preview.md").read_text(encoding="utf-8")
    assert (
        "newly-planned" in shown
        and "rolled-over-unchanged" in shown
        and "s-01" in shown
    )
    done = f.apply("create", "settle")
    assert done.code == 0 and "outcome: complete" in done.text
    order = [r["method"] + " " + r["path"] for r in w.writes() if task in r["path"]]
    assert order == [f"POST /task/{task}/comment", f"PUT /task/{task}"]
    assert (
        w.tasks[task]["status"]["status"] == "done"
        and w.tasks[feature]["status"]["status"] == "done"
    )
    comment = w.comments[task][0]["comment_text"]
    assert (
        "continues in Iteration 4" in comment
        and "https://app.example.test/t/" in comment
    )
    assert "Sync record: iter-four close " + task in comment
    assert not any(r["method"] == "DELETE" or "time" in r["path"] for r in w.requests)
    again = f.apply("create", "settle")
    assert again.code == 0 and len(posts(w, task)) == 1


def test_a_settle_line_after_a_create_line_still_links_the_new_tasks(
    tmp_path, monkeypatch
):
    w = world.World()
    feature, task, stray = old_world(w)
    f = Flow(tmp_path, monkeypatch, w=w, gh=world.Gh(closed={f"{REPO}#1": "completed"}))
    f.to_preview(previous=handoff(tmp_path))
    assert f.apply("create").code == 0
    done = f.apply("settle")
    assert done.code == 0 and "outcome: complete" in done.text
    assert "https://app.example.test/t/" in w.comments[task][0]["comment_text"]


def test_a_settle_that_does_not_read_back_is_checked_again_on_the_rerun(
    tmp_path, monkeypatch
):
    w = world.World()
    feature, task, stray = old_world(w)
    f = Flow(tmp_path, monkeypatch, w=w, gh=world.Gh(closed={f"{REPO}#1": "completed"}))
    f.to_preview(previous=handoff(tmp_path))
    w.ignore_status_change = True
    first = f.apply("create", "settle")
    assert (
        "outcome: partial" in first.text and w.tasks[task]["status"]["status"] != "done"
    )
    w.ignore_status_change = False
    again = f.apply("create", "settle")
    assert (
        "outcome: complete" in again.text
        and w.tasks[task]["status"]["status"] == "done"
    )


def test_a_refreshed_run_does_not_take_a_new_action_for_a_finished_one(
    tmp_path, monkeypatch
):
    w = world.World()
    feature = w.add("Old feature")
    first, second = (
        w.add(
            f"Ceri: old {n} (1 issue)",
            parent=feature,
            assignees=[9000201],
            description=f"GitHub issues (1):\n- web #{n}: story {n} - {link(n)}",
        )
        for n in (1, 2)
    )
    gh = world.Gh(closed={f"{REPO}#1": "completed"}, failing={f"{REPO}#2"})
    f = Flow(tmp_path, monkeypatch, w=w, gh=gh)
    f.to_preview(previous=handoff(tmp_path))
    assert f.apply("create", "settle").code == 0
    assert w.tasks[first]["status"]["status"] == "done"
    assert w.tasks[second]["status"]["status"] != "done"  # its story could not be read
    gh.failing.clear()  # the person fixes the read and refreshes the same run
    for step in (("read",), ("derive",), ("texts", "--prepare")):
        assert f.verb(*step).code == 0, step
    fill_texts(f.run_dir)
    assert f.verb("texts", "--check").code == 0 and f.verb("preview").code == 5
    assert f.apply("settle").code == 0
    assert w.tasks[second]["status"]["status"] == "done"


def test_a_stale_second_preview_adopts_the_items_the_first_one_made(
    tmp_path, monkeypatch
):
    f = Flow(tmp_path, monkeypatch)
    f.to_preview()
    first = f.run_dir
    f.to_preview()  # a second run folder previews the same iteration before anything is made
    assert f.apply("create").code == 0
    f.run_dir = first
    assert f.apply("create").code == 0
    assert len(f.world.tasks) == 5 and len(set(f.world.names())) == 5


def test_a_new_text_stub_must_be_checked_again_before_the_preview(
    tmp_path, monkeypatch
):
    f = Flow(tmp_path, monkeypatch)
    f.to_preview()
    assert f.verb("texts", "--prepare").code == 0  # a fresh stub, not yet filled
    stopped = f.verb("preview")
    assert stopped.code == 1 and "E-CLK-STEP-ORDER" in stopped.text


def test_a_task_with_the_planned_name_but_other_text_is_not_adopted(
    tmp_path, monkeypatch
):
    f = Flow(tmp_path, monkeypatch)
    f.to_preview()
    name = f.load("preview.json")["rows"][0]["body"]["name"]
    f.world.add(name, description="made by hand, other text")
    done = f.apply("create")
    assert "outcome: partial" in done.text and "other text" in done.text
    assert sum(1 for t in f.world.tasks.values() if t["name"] == name) == 1


class _LateChild(world.World):
    """A world where somebody adds a subtask to the old feature while the first close is being made."""

    feature = None

    def __call__(self, req, timeout=None):
        answer = super().__call__(req, timeout)
        if req.get_method() == "PUT" and self.feature and not getattr(self, "added", 0):
            self.added = self.add("Added during the settle", parent=self.feature)
        return answer


def test_a_subtask_added_while_the_settle_runs_keeps_its_parent_open(
    tmp_path, monkeypatch
):
    w = _LateChild()
    feature, task, stray = old_world(w)
    w.feature = feature
    f = Flow(tmp_path, monkeypatch, w=w, gh=world.Gh(closed={f"{REPO}#1": "completed"}))
    f.to_preview(previous=handoff(tmp_path))
    done = f.apply("create", "settle")
    assert "outcome: partial" in done.text and "still open" in done.text
    assert w.tasks[feature]["status"]["status"] != "done"


def test_a_reopened_task_is_settled_again_after_a_refresh(tmp_path, monkeypatch):
    w = world.World()
    feature, task, stray = old_world(w)
    f = Flow(tmp_path, monkeypatch, w=w, gh=world.Gh(closed={f"{REPO}#1": "completed"}))
    f.to_preview(previous=handoff(tmp_path))
    assert f.apply("create", "settle").code == 0
    w.tasks[task]["status"] = {"status": "to do", "type": "open"}  # somebody reopens it
    for step in (("read",), ("derive",), ("texts", "--prepare")):
        assert f.verb(*step).code == 0, step
    assert f.verb("texts", "--check").code == 0 and f.verb("preview").code == 5
    assert f.apply("settle").code == 0
    assert w.tasks[task]["status"]["status"] == "done" and len(posts(w, task)) == 1


def test_a_parent_is_not_closed_over_a_subtask_added_after_the_preview(
    tmp_path, monkeypatch
):
    w = world.World()
    feature, task, stray = old_world(w)
    f = Flow(tmp_path, monkeypatch, w=w, gh=world.Gh(closed={f"{REPO}#1": "completed"}))
    f.to_preview(previous=handoff(tmp_path))
    late = w.add("Added later", parent=feature)
    done = f.apply("create", "settle")
    assert "outcome: partial" in done.text and "still open" in done.text
    assert w.tasks[task]["status"]["status"] == "done"
    assert w.tasks[feature]["status"]["status"] != "done"
    assert w.tasks[late]["status"]["status"] != "done"


def test_a_hand_made_task_is_listed_and_changed_only_when_its_id_is_in_the_line(
    tmp_path, monkeypatch
):
    w = world.World()
    feature, task, stray = old_world(w)
    f = Flow(tmp_path, monkeypatch, w=w)
    f.to_preview(previous=handoff(tmp_path))
    offers = {
        o["kind"]: o["id"]
        for o in f.load("preview.json")["handmade"]
        if o["task_id"] == stray
    }
    assert set(offers) == {"comment", "close"}
    f.apply("create")
    assert posts(w, stray) == []
    f.apply(offers["comment"])
    assert len(posts(w, stray)) == 1 and w.tasks[stray]["status"]["status"] == "to do"


def test_the_previous_iteration_is_never_skipped_silently(tmp_path, monkeypatch):
    f = Flow(tmp_path, monkeypatch)
    stop = f.intake(previous=None)
    assert stop.code == 1 and "E-CLK-PREVIOUS" in stop.text
    f.to_preview()
    f.apply("create")
    # a new run in the same state folder takes the finished run as its previous iteration
    follow = f.main(
        "intake",
        "--plan-run",
        str(f.plan_run),
        "--iteration",
        planrun.ITERATION["id"],
        "--config",
        str(f.team_path),
    )
    assert follow.code == 0 and "earlier run" in follow.text


def test_the_newest_earlier_run_is_found_by_its_time_stamp_not_by_its_iteration_id(
    tmp_path, monkeypatch
):
    for name in ("iteration-9-20261201T100000", "iteration-10-20261215T100000"):
        run = tmp_path / name
        run.mkdir()
        (run / "state.json").write_text('{"steps": ["apply"]}')
        (run / "plan.json").write_text(json.dumps({"title": name}))
    monkeypatch.setattr(
        iterclick.plan_lib, "previous_from_plan", lambda e: {"stories": []}
    )
    _, where = iterclick._previous(None, tmp_path, "iteration-11-x", None)
    assert where == "earlier run iteration-10-20261215T100000"


def test_resume_says_which_steps_ended_and_which_verb_is_next(tmp_path, monkeypatch):
    f = Flow(tmp_path, monkeypatch)
    f.intake()
    f.verb("read")
    done = f.main("resume", "--run-id", f.run_dir.name, "--config", str(f.team_path))
    assert "done=intake,read" in done.text and "next=derive" in done.text
    assert "E-CLK-STEP-ORDER" in f.verb("preview").text


def test_the_token_is_never_printed_or_written(tmp_path, monkeypatch):
    w = world.World()
    old_world(w)
    f = Flow(tmp_path, monkeypatch, w=w)
    out = [
        f.to_preview(previous=handoff(tmp_path)).text,
        f.apply("create", "settle").text,
    ]
    out.append(
        f.main(
            "apply",
            "--run",
            str(f.run_dir),
            "--approved",
            "approved nope",
            "--by",
            "ceri",
        ).text
    )
    blob = "".join(out) + "".join(
        p.read_text(errors="ignore") for p in f.run_dir.rglob("*") if p.is_file()
    )
    assert TOKEN not in blob


def test_a_story_list_of_the_planning_skills_shape_reaches_preview_and_settles_old_items(
    tmp_path, monkeypatch
):
    w = world.World()
    old_world(w)
    folder = tmp_path / "handoff-now"
    folder.mkdir()
    rows = [
        {"key": f"web-{n}", "repo": REPO, "number": n, "owner": "ceri"} for n in (1, 2)
    ]
    (folder / "stories.json").write_text(json.dumps(rows), encoding="utf-8")
    f = Flow(tmp_path, monkeypatch, w=w)
    f.to_preview(previous=folder)
    assert f.load("previous.json")["warnings"] == []
    assert f.load("preview.json")["settle"]


def reformatted(w):
    """The fake ClickUp answers descriptions the way a service may rewrite them."""
    real = w._view

    def view(task):
        seen = real(task)
        text = seen.get("markdown_description") or ""
        text = text.replace("- ", "*   ").replace(".", "\\.").replace("_", "\\_")
        text = text.replace("\n", "\n\n")
        return {**seen, "markdown_description": text}

    w._view = view


def rerun(f, tmp_path):
    """A second run of the same plan against the same ClickUp list."""
    f.clock += 100
    assert f.intake().code == 0 and f.verb("read").code == 0
    done = f.verb("derive")
    assert done.code == 0, done.text
    return done


def test_the_skills_own_items_are_still_recognised_after_clickup_rewrites_their_text(
    tmp_path, monkeypatch
):
    f = Flow(tmp_path, monkeypatch)
    f.to_preview()
    assert f.apply("create").code == 0
    reformatted(f.world)
    assert rerun(f, tmp_path).field("creates") == "0"


def test_a_lost_reply_is_adopted_although_clickup_rewrote_the_text(
    tmp_path, monkeypatch
):
    f = Flow(tmp_path, monkeypatch)
    f.to_preview()
    f.world.lose_next_create = True
    assert f.apply("create").code == 1
    reformatted(f.world)
    again = f.apply("create")
    assert "E-CLK-UNCERTAIN" not in again.text and "created=5/5" in again.text
    assert len(f.world.tasks) == 5


def test_a_hand_made_task_of_a_wanted_name_is_not_taken_and_its_subtasks_are_left_alone(
    tmp_path, monkeypatch
):
    w = world.World()
    mine = w.add("Sample iteration 4: Alpha work", description="made by hand")
    under = w.add(
        "Ceri: by hand", parent=mine, description=f"- {link(1)}", assignees=[9000201]
    )
    deeper = w.add("deeper", parent=under, description=f"- {link(2)}")
    f = Flow(tmp_path, monkeypatch, w=w)
    f.to_preview(previous=handoff(tmp_path))
    items = f.load("items.json")["items"]
    assert not any(i["live"] for i in items)
    preview = f.load("preview.json")
    offered = {a["task_id"] for a in preview["settle"] + preview["handmade"]}
    assert not offered & {mine, under, deeper}
    findings = " ".join(f.load("review.json")["findings"])
    assert "with other text" in findings and "2 tasks under it" in findings
    done = f.apply("create")
    assert not any(t["parent"] == mine and t["id"] != under for t in w.tasks.values())
    assert "other text" in done.text


def test_a_feature_is_still_adopted_after_an_issue_is_added_to_it(
    tmp_path, monkeypatch
):
    f = Flow(tmp_path, monkeypatch)
    f.to_preview()
    assert f.apply("create").code == 0
    for task in f.world.tasks.values():
        task["markdown_description"] = task["markdown_description"].replace(
            "GitHub issues in this feature", "GitHub issues, one more, in this feature"
        )
    rerun(f, tmp_path)
    items = f.load("items.json")["items"]
    assert all(i["live"] for i in items if i["kind"] == "feature")


def test_a_saved_live_read_without_the_ownership_result_asks_for_read_again(
    tmp_path, monkeypatch
):
    w = world.World()
    w.add("anything")
    f = Flow(tmp_path, monkeypatch, w=w)
    assert f.intake().code == 0 and f.verb("read").code == 0
    live = f.load("live.json")
    for row in live["tasks"]:
        del row["own"]
    (f.run_dir / "live.json").write_text(json.dumps(live), encoding="utf-8")
    done = f.verb("derive")
    assert done.code == 1 and "E-CLK-STEP-ORDER" in done.text


def test_an_uncertain_create_beside_a_same_name_task_of_other_text_adopts_nothing(
    tmp_path, monkeypatch
):
    f = Flow(tmp_path, monkeypatch)
    f.to_preview()
    f.world.lose_next_create = True
    assert f.apply("create").code == 1
    for task in f.world.tasks.values():
        task["markdown_description"] = "made by hand"
    again = f.apply("create")
    assert "E-CLK-UNCERTAIN" in again.text and "rename or remove" in again.text
    assert len(f.world.tasks) == 1


def stopped_apply(tmp_path, monkeypatch):
    f = Flow(tmp_path, monkeypatch)
    f.to_preview()
    f.world.lose_next_create = True
    assert f.apply("create").code == 1
    return f, f.run_dir / "record.jsonl"


def test_a_half_written_last_record_line_is_cut_off_and_nothing_is_made_twice(
    tmp_path, monkeypatch
):
    f, record = stopped_apply(tmp_path, monkeypatch)
    lines = record.read_text(encoding="utf-8").splitlines(keepends=True)
    record.write_text("".join(lines) + lines[-1][:20], encoding="utf-8")
    again = f.apply("create")
    assert again.code == 0 and "outcome: complete" in again.text
    assert "half written" in again.text and len(f.world.tasks) == 5


def test_a_last_record_line_that_lost_its_newline_is_kept(tmp_path, monkeypatch):
    f, record = stopped_apply(tmp_path, monkeypatch)
    record.write_text(record.read_text(encoding="utf-8").rstrip("\n"), encoding="utf-8")
    assert f.apply("create").code == 0
    for line in record.read_text(encoding="utf-8").splitlines():
        json.loads(line)


def test_a_damaged_record_line_in_the_middle_still_stops(tmp_path, monkeypatch):
    f, record = stopped_apply(tmp_path, monkeypatch)
    record.write_text("{cut\n" + record.read_text(encoding="utf-8"), encoding="utf-8")
    again = f.apply("create")
    assert again.code == 1 and "E-CLK-STATE" in again.text


def test_a_create_answer_with_no_id_is_never_recorded_as_created(tmp_path, monkeypatch):
    f = Flow(tmp_path, monkeypatch)
    f.to_preview()
    real = f.world._create

    def no_id(req, body):
        real(req, body)
        f.world._create = real
        return world._Resp({})

    f.world._create = no_id
    first = f.apply("create")
    assert first.code == 1 and "no task id" in first.text
    rows = [
        json.loads(ln) for ln in (f.run_dir / "record.jsonl").read_text().splitlines()
    ]
    assert [r["state"] for r in rows] == ["creating", "unknown"]
    second = f.apply("create")
    assert second.code == 0 and len(f.world.tasks) == 5


def test_a_refused_settle_write_is_a_stop_and_not_ok(tmp_path, monkeypatch):
    w = world.World()
    old_world(w)
    w.ignore_status_change = True
    f = Flow(tmp_path, monkeypatch, w=w)
    f.to_preview(previous=handoff(tmp_path))
    done = f.apply("create", "settle")
    assert done.code == 1 and "ITERCLICK apply ok" not in done.text
    assert "ITERCLICK apply stop" in done.text and "outcome: partial" in done.text
    assert "outcome: partial" in (f.run_dir / "result.md").read_text(encoding="utf-8")


def test_preparing_the_texts_again_keeps_what_was_written(tmp_path, monkeypatch):
    f = Flow(tmp_path, monkeypatch)
    assert f.intake().code == 0
    for verb in ("read", "derive"):
        assert f.verb(verb).code == 0
    assert f.verb("texts", "--prepare").code == 0
    fill_texts(f.run_dir)
    assert f.verb("texts", "--check").code == 0
    path = f.run_dir / "texts.md"
    written = path.read_text(encoding="utf-8").split("\n## ")
    # one block is gone, as for an item that is new in the second run
    path.write_text("\n## ".join(written[:-1]), encoding="utf-8")
    assert f.verb("texts", "--prepare").code == 0
    again = path.read_text(encoding="utf-8")
    assert again.startswith("Status: incomplete")
    blocks = again.split("\n## ")
    assert [b.strip() for b in blocks[1:-1]] == [b.strip() for b in written[1:-1]]
    assert "{{FILL}}" in blocks[-1] and "{{FILL}}" not in "".join(blocks[1:-1])


def test_an_escaped_underscore_is_the_same_text():
    items_lib = load_lib("items")
    assert items_lib.same_text("*   snake\\_case stays", "- snake_case stays")


def test_a_feature_item_with_a_changed_fixed_line_keeps_its_subtasks_from_being_closed(
    tmp_path, monkeypatch
):
    f = Flow(tmp_path, monkeypatch)
    f.to_preview()
    assert f.apply("create").code == 0
    features = {t["id"] for t in f.world.tasks.values() if t["parent"] is None}
    under = {t["id"] for t in f.world.tasks.values() if t["parent"] in features}
    for tid in features:
        task = f.world.tasks[tid]
        task["markdown_description"] = task["markdown_description"].replace(
            "Every task below is closed", "Edited by hand"
        )
    f.clock += 100
    f.to_preview(previous=handoff(tmp_path))
    preview = f.load("preview.json")
    offered = {a["task_id"] for a in preview["settle"] + preview["handmade"]}
    assert under and not offered & (under | features)


def test_a_hand_made_feature_beside_ours_is_reported_and_its_subtasks_are_left_alone(
    tmp_path, monkeypatch
):
    w = world.World()
    f = Flow(tmp_path, monkeypatch, w=w)
    f.to_preview()
    assert f.apply("create").code == 0
    mine = w.add("Sample iteration 4: Alpha work", description="made by hand")
    under = w.add("Ceri: by hand", parent=mine, description=f"- {link(1)}")
    f.clock += 100
    f.to_preview(previous=handoff(tmp_path))
    preview = f.load("preview.json")
    offered = {a["task_id"] for a in preview["settle"] + preview["handmade"]}
    assert not offered & {mine, under}
    assert "with other text" in " ".join(f.load("review.json")["findings"])


def test_subtasks_of_a_hand_made_person_task_are_not_offered(tmp_path, monkeypatch):
    f = Flow(tmp_path, monkeypatch)
    f.to_preview()
    assert f.apply("create").code == 0
    by_name = {t["name"]: t for t in f.world.tasks.values()}
    ours = by_name["Ceri: iteration 4, Alpha work (2 issues)"]
    mine = f.world.add(ours["name"], parent=ours["parent"], description="made by hand")
    under = f.world.add("by hand", parent=mine, description=f"- {link(1)}")
    deeper = f.world.add("deeper", parent=under, description=f"- {link(2)}")
    f.clock += 100
    f.to_preview(previous=handoff(tmp_path))
    preview = f.load("preview.json")
    offered = {a["task_id"] for a in preview["settle"] + preview["handmade"]}
    assert not offered & {mine, under, deeper}
