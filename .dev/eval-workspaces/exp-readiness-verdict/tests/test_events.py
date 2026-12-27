import events
from made_up import HEAD, NEXT, at, checks, comment, pull, review, run, thread

SHA = HEAD


def record(data, head=HEAD):
    return events.commits(data)[head]


def of(data, kind, head=HEAD):
    return [e for e in record(data, head)["events"] if e["kind"] == kind]


def marker(status, sha=SHA):
    # GitHub's saved edits hold null here while a review runs.
    findings = "null" if status == "running" else "false"
    return (
        '<!-- codex-review-state:v1 {"code_review":{"commit_sha":"'
        + sha
        + f'","has_any_findings":{findings},"status":"'
        + status
        + '"}} -->'
    )


def test_one_start_and_one_answer_per_turn_of_the_review():
    states = ["running", "running", "completed", "completed", "running", "completed"]
    edits = [(m, marker(s)) for m, s in enumerate(states, start=2)]
    summary = comment(marker("completed"), 1, "chatgpt-codex-connector", edits=edits)
    data = pull(comments=[summary])
    assert [e["at"] for e in of(data, "review_started")] == [at(2), at(6)]
    assert [e["at"] for e in of(data, "review_answered")] == [at(4), at(7)]


def test_greptile_leaves_no_event_and_moves_no_time():
    data = pull(
        greptile=[run("Greptile", 30, 40)],
        threads=[thread("greptile-apps", 5)],
        reviews=[review("greptile-apps", 6)],
        comments=[comment("greptile says hi", 7, "greptile-apps")],
    )
    found = record(data)["events"]
    assert {e["kind"] for e in found} == {"push", "check", "merged"}
    assert [e["at"] for e in found if e["kind"] == "check"] == [at(1)]


def test_a_force_push_uses_the_push_time_not_the_commit_date():
    moved = {
        "__typename": "HeadRefForcePushedEvent",
        "createdAt": at(20),
        "beforeCommit": {"oid": HEAD},
        "afterCommit": {"oid": NEXT},
    }
    data = pull(
        events=[moved], extra={NEXT: {"checkSuites": checks(run(start=25, end=26))}}
    )
    assert of(data, "push", NEXT)[0]["at"] == at(20)
    assert record(data)["next_push"] == at(20)


def test_triggers_acknowledgements_and_answers():
    summary = comment(
        marker("completed"),
        1,
        "chatgpt-codex-connector",
        ident="sum",
        edits=[
            (3, marker("running")),
            (9, marker("completed")),
            (12, marker("completed")),
        ],
    )
    data = pull(comments=[comment("auggie review", 0.5), summary])
    started = {(e["reviewer"], e["at"]) for e in of(data, "review_started")}
    assert started == {("augment", at(0.5)), ("codex", at(3))}
    assert [(e["reviewer"], e["at"]) for e in of(data, "review_answered")] == [
        ("codex", at(9))
    ]


def test_a_clean_summary_answers_and_a_security_comment_does_not():
    clean = comment(
        f"Codex Review: Didn't find any major issues.\n\n**Reviewed commit:** `{SHA[:10]}`",
        4,
        "chatgpt-codex-connector",
    )
    security = comment(
        "### Codex Security Review\n<!-- codex-security-review:v1 "
        f'{{"status":"completed","headSha":"{SHA}"}} -->\n'
        f"**Reviewed commit:** `{SHA[:10]}`",
        6,
        "chatgpt-codex-connector",
    )
    data = pull(comments=[clean, security])
    assert [e["at"] for e in of(data, "review_answered")] == [at(4)]
    assert [e["at"] for e in of(data, "security_answered")] == [at(6)]
    assert {e["at"] for e in of(data, "review_started")} == {at(0)}


def test_a_later_request_does_not_hide_an_automatic_start():
    data = pull(
        reviews=[review("augmentcode", 15)], comments=[comment("auggie review", 30)]
    )
    assert [e["at"] for e in of(data, "review_started")] == [at(0), at(30)]


def test_an_edit_time_that_cannot_be_recovered_excludes_the_commit():
    summary = comment(
        marker("completed"), 1, "chatgpt-codex-connector", edits=[(3, "no marker")]
    )
    assert record(pull(comments=[summary]))["excluded"]
    assert record(pull())["excluded"] is None


def test_severity_labels_and_stable_order():
    data = pull(
        threads=[
            thread("augmentcode", 5, "low", number=2),
            thread("augmentcode", 5, "nonsense-free", number=1),
        ]
    )
    first, second = of(data, "bot_comment")
    assert (first["id"], second["id"]) == ("tc-1:bot_comment", "tc-2:bot_comment")
    assert second["severity"] == "Low" and second["data"]["explicit"]
    plain = thread("augmentcode", 5)
    plain["comments"]["nodes"][0]["body"] = "broken"
    (only,) = of(pull(threads=[plain]), "bot_comment")
    assert (only["severity"], only["data"]["explicit"]) == ("Medium", False)


def test_only_a_non_bot_reply_is_a_reply():
    asked = thread("augmentcode", 5, reply=8)
    assert [e["data"]["root"] for e in of(pull(threads=[asked]), "reply")] == [7]
    asked["comments"]["nodes"][1]["author"] = {"login": "github-actions"}
    assert of(pull(threads=[asked]), "reply") == []
