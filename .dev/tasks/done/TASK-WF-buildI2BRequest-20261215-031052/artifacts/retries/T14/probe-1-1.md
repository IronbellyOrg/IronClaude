73e8d37b4febb213f486514d9d9cc10f545f25d9
family copied-values-route
defect form: a kind of copied value (route, level, Status word) the check does not compare
command: grep -n -F -- 'launch_routes' tests/skills/test_iteration_plan_protocol.py
before:

coupled sites: check_copied_values and its negatives
after:
448:    assert set(routes) == set(pieces["launch_routes"]), (
449:        f"the routes {routes} are not launch_routes of the data"
1334:    with pytest.raises(AssertionError, match="are not launch_routes"):
