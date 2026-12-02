# Wonsol asserts (Task 7)

The shipped default panel template is named `wonsol`. Four asserts pin that name. Decisions made 2026-12-02:

| Assert | Decision | Reason |
|---|---|---|
| tests/review/test_review_default_template.py:41 (`... == name == "wonsol"`) | Relaxed to `== name` | The test is about the default pointer resolving to the template it names. The literal name is not its subject, and the plan (RP-4 section 6.5, card D5-A) asks for exactly this relaxation. |
| tests/review/test_review_default_template.py:74 (`load_panel()["template_id"] == "wonsol"` before the pointer is edited) | Kept | It is the before-state of a test that edits the pointer and then expects `classic`. It states which template ships. Relaxing it is outside the plan's required change and would grow the diff for no behaviour gain. |
| tests/review/test_review_panel.py:360 (baseline of the user, project, env and flag precedence chain) | Kept | It pins the shipped default as the bottom of the precedence chain. The later asserts in that test name other templates, so the literal is only the starting point. Outside the plan's required change. |
| tests/review/test_review_panel_live7.py:44 (`default["template_id"] == "wonsol"`) | Kept | The test is named `test_default_is_wonsol_...` and pins identity and size (3 slots) of the default together with classic (4) and live7 (7). It is deliberately about wonsol. |

If the default template is later replaced, the three kept asserts are the places to change in the same pull request.
