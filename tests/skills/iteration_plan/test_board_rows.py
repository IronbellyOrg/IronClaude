"""board_rows (wave 1): only the configured iteration field is the plan's Iteration, and a cut-off field list is never read as a partial item."""

import pytest
from lib import snapshot  # noqa: E402

CFG = {"iteration_field": "Iteration", "release": {"status_field": "Status"}}
REPOS = {"sample-org/web": "WEB"}


def node(kind, field, **value):
    return {"__typename": kind, "field": {"name": field}, **value}


def item(nodes, more=False):
    content = {
        "__typename": "Issue",
        "number": 5,
        "repository": {"nameWithOwner": "sample-org/web"},
    }
    return {
        "id": "ITEM1",
        "content": content,
        "fieldValues": {"pageInfo": {"hasNextPage": more}, "nodes": nodes},
    }


ITERATION = node("ProjectV2ItemFieldIterationValue", "Iteration", title="Iteration 4")
OTHER_CYCLE = node("ProjectV2ItemFieldIterationValue", "Roadmap Cycle", title="Q1")


@pytest.mark.parametrize("nodes", [[ITERATION, OTHER_CYCLE], [OTHER_CYCLE, ITERATION]])
def test_the_configured_iteration_field_wins_whatever_the_order_of_the_values(nodes):
    rows, _ = snapshot.board_rows([item(nodes)], CFG, REPOS)
    assert rows["WEB-5"]["iteration"] == "Iteration 4"


def test_an_item_with_only_another_iteration_field_has_no_iteration():
    rows, _ = snapshot.board_rows([item([OTHER_CYCLE])], CFG, REPOS)
    assert rows["WEB-5"]["iteration"] == ""


def test_status_is_still_read_beside_the_iteration():
    status = node("ProjectV2ItemFieldSingleSelectValue", "Status", name="Backlog")
    rows, fields = snapshot.board_rows([item([ITERATION, status])], CFG, REPOS)
    assert (
        rows["WEB-5"]["status"] == "Backlog"
        and {"key": "WEB-5", "field": "Status", "value": "Backlog"} in fields
    )


def test_a_field_list_that_has_a_next_page_is_an_error_and_never_a_partial_item():
    with pytest.raises(snapshot.SnapshotError) as err:
        snapshot.board_rows([item([ITERATION], more=True)], CFG, REPOS)
    assert (
        err.value.code == "E-ITER-GH-READ"
        and err.value.exit_code == 3
        and "WEB-5" in err.value.message
    )


def test_the_query_asks_for_the_widest_page_and_for_the_next_page_flag():
    assert "fieldValues(first:100){pageInfo{hasNextPage}" in snapshot.BOARD_QUERY
