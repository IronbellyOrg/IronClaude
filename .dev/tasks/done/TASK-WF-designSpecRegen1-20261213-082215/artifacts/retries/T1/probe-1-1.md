a28734e1a8bdb6ef144f4728c1bce073a28a898b
family=ac3-dropped-facts
defect form: a fact the old route tests asserted (still true under rows R1 to R9) is no longer asserted by any new route test
command: grep -n -E "owner_order|forced" tests/skills/test_workflow_remediation.py
before: forced and owner_order appear only in rows row08, row09, row15b, row15c, row17, row18, row19, row20 and the invariants loop (lines 58-160, 262-264, 380-402); no first-review row has forced regenerate, forced surgical with five blockers, forced none under an owner order, or an owner order with no forced route
coupled sites: _ROWS (test_route_rows) at tests/skills/test_workflow_remediation.py:39-168; the new legacy-facts test sits next to it
after: legacy facts now asserted in test_route_kept_facts_of_the_old_tests (forced regenerate, forced surgical B5, forced none with an owner order, owner order without a forced route, six and seven blocker boundary):
58:        {**F, "forced": "surgical"},
60:        id="row08-R5-forced-surgical-clamped",
64:        {**F, "forced": "none"},
66:        id="row08b-R5-forced-none-clamped",
70:        {**F, "forced": "surgical", "owner_order": True},
101:        _later(2, used=True, forced="regenerate", owner_order=True),
103:        id="row15b-R1-beats-forced-and-owner-order",
107:        _later(2, forced="surgical", owner_order=True),
116:        _later(1, forced="regenerate"),
118:        id="row17a-R2-R9-forced-regenerate-dropped",
122:        _later(1, forced="regenerate", owner_order=True),
124:        id="row17b-R2-R9-forced-regenerate-dropped-owner-order",
