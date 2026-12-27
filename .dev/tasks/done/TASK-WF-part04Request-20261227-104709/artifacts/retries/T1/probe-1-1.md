7148357c475d4d3814c36173d9c4e6e42d65a086
families=standin-reason-word
defect form: the reason word depends on the token ratio when the stand-in condition fails
search: grep -n -E 'incomplete|standins_fit' .dev/eval-workspaces/exp-find-then-disprove/ftd/passrule.py
34:    standins_fit = n["standins_b"] <= rule["standin_max"] and not n["standin_missing"]
39:        ("3", cheap and standins_fit, ("TA", "TB", "standins_b", "standin_missing")),
48:        failed.append(("2", "incomplete" if no_miss else None))
49:    if not (cheap and standins_fit):
50:        failed.append(("3", "incomplete" if cheap else None))
52:        failed.append(("4", "incomplete"))
60:    elif words == {"incomplete"} or (len(failed) == 1 and failed[0][1]):
coupled: .dev/eval-workspaces/exp-find-then-disprove/tests/test_passrule.py
