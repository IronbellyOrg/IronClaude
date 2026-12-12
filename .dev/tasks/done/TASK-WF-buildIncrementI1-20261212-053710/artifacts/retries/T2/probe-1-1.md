7a947332af3cf15f36dc73b927443043929647cc
## review r1-1 (A1): blocking family task-id-collision-other-case (F1.1)
defect form: a rule of Task 2's list has a refusal test only for the listed-feature form, not the fixed-other form
command: grep -n -E 'other-b|"other"' tests/skills/iteration_plan/test_config.py
before-output:
196:    refused(lambda c: c["features"][0].update(id="other"), "features[0].id")
coupled sites: config.py task-id loop (feature_ids + other); test_colliding_task_ids_are_refused
after:
196:    refused(lambda c: c["features"][0].update(id="other"), "features[0].id")
215:        # the fixed Other feature takes part: feature other-b with person c and Other with person b-c both give other-b-c
216:        c["features"] = [{"id": "other-b", "name": "OB", "meaning": "m", "themes": []}]
221:    assert "other-b-c" in err.message
224:        c["features"] = [{"id": "other-b", "name": "OB", "meaning": "m", "themes": []}]
