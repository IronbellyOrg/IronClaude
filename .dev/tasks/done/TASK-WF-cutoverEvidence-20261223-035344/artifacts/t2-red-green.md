# Task 2: new guide test, before and after the edit

Command both times: `uv run pytest tests/engine/test_runbook.py -q -p no:cacheprovider`

- Before the guide edit (test written, guide untouched), `./t2-red.log`: 1 failed (`test_each_guide_line_on_the_unseeded_day_also_says_it_has_since_seeded`), 31 passed.
- After the guide edit, `./t2-green.log`: 32 passed.
- The search of the second acceptance line prints nothing (`./t2-rg.log`, exit 1 means no match).
