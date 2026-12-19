a90d2b41f6826053f8078ce539e954ce7584a594
N1 note: rollover.py:734,771 imported receipt ids count as mapped for the under-a-mapped-parent test; reasonable reading of design 9, no deviations line.
N2 note: rollover.py:795 a closed task under a mapped parent is offered close and comment (design 9 gives the closed test for the assignee reason only); recorded in deviations.md:67.
N3 medium (carry to task 20, consumer-unknown): test_handmade.py:239-244 the changes list is built inside the test, since no changes.json builder exists in C-1, so a later change that writes a hand-made task into changes.json is not caught here. The same check belongs in the preview tests. tmp_path at :208 is unused.
N4 note: rollover.py:711-712 stories and team_slug are keyword arguments beyond the plan six; with team_slug None any team recovery line counts as a match (safe side); recorded in deviations.md:61.
