07771d21496cdfb1ec9c9fbec086ba1329543795
family: rule-returns-no-refusal
defect form: a refusal is built inside check_case instead of in a rule function that takes loaded data and returns refusals
command: grep -n -e 'found.append((' -e 'found += \[' -- .dev/eval-workspaces/exp-find-then-disprove/ftd/casecheck.py
before (the same search over the file of the reviewed tree r2-1):
43:        found.append(("extra-file", f"the case folder holds {extra} entries besides task.md and change.diff"))
66:        found.append(("over-lines", f"the case has {lines} lines; the limit is {MAX_LINES}"))
68:        found.append(("over-bytes", f"the case has {size} bytes; the limit is {MAX_BYTES}"))
112:        found.append(("ruling-not-confirmed", "the ruling's verdict is not confirmed"))
127:            found.append(("place-outside-diff", f"accepted place {position} is not on lines the diff shows"))
129:            found.append(("place-no-added-line", f"accepted place {position} holds no line the change added"))
157:            found.append(("not-utf8", f"{name} is not valid UTF-8"))
168:        found.append(("no-criterion", "task.md holds no acceptance criterion"))
173:        found += [("secret", f"{name} line {number} matches a secret pattern") for number in secret_lines(texts[name])]
coupled sites: .dev/eval-workspaces/exp-find-then-disprove/ftd/casecheck.py:3-4 (the module text says every rule returns its refusals); the hits inside rule functions (the ruling rule and the place rule) are the wanted form and stay; the hits inside check_case are the defect: not-utf8 (a sibling the review did not name), no-criterion and secret
after:
43:        found.append(("extra-file", f"the case folder holds {extra} entries besides task.md and change.diff"))
66:        found.append(("over-lines", f"the case has {lines} lines; the limit is {MAX_LINES}"))
68:        found.append(("over-bytes", f"the case has {size} bytes; the limit is {MAX_BYTES}"))
116:        found.append(("ruling-not-confirmed", "the ruling's verdict is not confirmed"))
131:            found.append(("place-outside-diff", f"accepted place {position} is not on lines the diff shows"))
133:            found.append(("place-no-added-line", f"accepted place {position} holds no line the change added"))
163:            found.append(("not-utf8", f"{name} is not valid UTF-8"))
