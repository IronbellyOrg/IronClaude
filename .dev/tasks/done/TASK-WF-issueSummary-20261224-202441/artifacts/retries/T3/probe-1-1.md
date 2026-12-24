bf9f04ca8a01769426ea37a89a466f5b6db4cebc
family new-flag-places: newness is judged per whole text, so a new place inside an already held text is not seen
search: grep -n 'old.kinds_found' .dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/compare.py
before:
57:        held_old = [bool(old.kinds_found(text)) for _, text in texts]
66:            if hit and "assignment" not in old.kinds_found(text)
coupled: the fresh count in the log line and the verdict totals
after:
62:        matched = old._COMPILED["assignment"]
66:            if new._added_assignment(matched.sub(lambda m: " " * len(m[0]), text))
rerun: t3-compare.log rewritten; texts_with_a_new_place is 0 in all three views; a planted new place inside a held text is counted (scratch check, made-up values)
