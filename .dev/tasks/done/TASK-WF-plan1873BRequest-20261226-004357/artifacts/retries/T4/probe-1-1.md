b7a7021a233bcf65477112302fbfbd0f93770f94
family: secret-test-cannot-fail
defect form: a secret row whose value the scan of the stored line already finds, so the row cannot show what the scan of the decoded line adds
command: grep -n -F -e KEY_LINE -e ASSIGNMENT -e 'secret_value()' -- .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py
before (the same search over the file of the reviewed tree r1-1):
9:KEY_LINE = "-----BEGIN " + "PRIVATE KEY-----"  # in two parts, so that no file holds the text
10:ASSIGNMENT = "pass" + "word" + ' = "' + "Zx9q" * 3 + '"'
163:        holder[last] = text.replace("VALUE", sample.secret_value())
169:    records[-1][sample.secret_value()] = 1
174:    records[-1]["note"] = sample.secret_value()
179:    records[-1]["note"] = sample.secret_value()
184:    "value in the header's stored line": (None, {**sample.HEADER, "origin": sample.secret_value()}, ["secret"]),
186:    "double-quoted assignment in wrong_result": (set_in("defect", "wrong_result", ASSIGNMENT), sample.HEADER, ["secret"]),
187:    "key on the second line of original_lines": (set_in("defect", "original_lines", "one\n" + KEY_LINE), sample.HEADER, ["secret"]),
205:    records[1]["note"] = sample.secret_value()  # the second record is on line 3 of the list
213:    value = sample.secret_value()
coupled sites: the rows of SECRETS in .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py: the assignment row already fails without the decoded scan (the review ran that trial); the other rows are asked for by the acceptance criterion as written and stay; the constant KEY_LINE is no longer used after the fix and is removed
family: sentence-assertion
defect form: a test asserts on the wording of a sentence that is not one of the three assertions the plan allows
command: grep -n -F -e .sentence -- .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py
before (the same search over the file of the reviewed tree r1-1):
208:    assert found.sentence.startswith("case-list.jsonl line 3 ")
217:    texts = [text for refusal in found for text in (refusal.case, refusal.sentence)]
286:    assert "4" in found.sentence and "5" in found.sentence and "too few" not in found.sentence
coupled sites: the two other hits are allowed assertions (file name and line number of a secret refusal; no part of an unchecked identifier) and stay
family: stale-docstring
defect form: the module text names one return form for every rule, and the list rules return another
command: grep -n -F -e '(code, sentence)' -e 'Refusal(' -- .dev/eval-workspaces/exp-find-then-disprove/ftd/casecheck.py
before (the same search over the file of the reviewed tree r1-1):
4:its refusals as (code, sentence) pairs. A sentence is made of fixed words, file names of
27:class Refusal(NamedTuple):
193:    return [Refusal(code, record["id"], sentence) for code, sentence in found]
267:        Refusal("secret", names[number], f"case-list.jsonl line {number} matches a secret pattern")
274:    found = [] if cases else [Refusal("header-only", "-", "the case list holds no case record")]
279:            found.append(Refusal("bad-id", "-", f"the record on line {number} of case-list.jsonl has no valid identifier"))
281:            found.append(Refusal("repeated-id", name, f"the record on line {number} of case-list.jsonl repeats an identifier"))
292:            found.append(Refusal("same-task", name, f"{where} has the package and task of an earlier record"))
297:                found.append(Refusal("package-over-limit", name, f"{where} is the third scored case of its package, or a later one"))
299:                found.append(Refusal("second-package-no-note", name, f"{where} is the second scored case of its package and has no note"))
307:    found = [Refusal("no-folder", name, f"{sub}/{name} is not a folder") for sub, name in owned if entries[sub].get(name) != "dir"]
311:                found.append(Refusal("extra-file", "-", f"{sub}/ holds an entry{_named(name)} that is not a folder"))
313:                found.append(Refusal("no-record", "-", f"a folder{_named(name)} under {sub}/ belongs to no record"))
316:            found.append(Refusal("extra-file", "-", "the cases folder holds an entry that does not belong to the layout"))
325:        found.append(Refusal("scored-count", "-", "the full set needs 30 scored cases: 15 planted and 15 clean"))
328:        found.append(Refusal("pilot-mix", "-", "the full set needs one clean pilot, one planted pilot and one planted spare pilot"))
331:        found.append(Refusal("safety-count", "-", f"{safety} scored planted cases are security or data loss; the full set needs exactly 5"))
coupled sites: .dev/eval-workspaces/exp-find-then-disprove/ftd/casecheck.py:3-5 (the module text); no code changes
family: helper-docstring
defect form: the text of a test helper says something its code does not do
command: grep -n -F -e '"""' -- .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py
before (the same search over the file of the reviewed tree r1-1):
1:"""The check of the case list and of the full set (`ftd/casecheck.py`, `check_list`)."""
24:    """Records in list order: p1, p2, p3, c01 (planted), c02 (clean)."""
31:    """p1 to p3, then c01 to c15 planted (c01 to c05 security or data loss), then c16 to c30 clean."""
48:    """Row: the last record (c02) gets another `id`; its folder is removed."""
156:    """Secret row: put the built value into the last record (c02) at the keys given."""
coupled sites: every other helper text of the file was read against its code and is right; only set_in changes
after (family secret-test-cannot-fail):
9:ASSIGNMENT = "pass" + "word" + ' = "' + "Zx9q" * 3 + '"'
162:        holder[last] = text.replace("VALUE", sample.secret_value())
168:    records[-1][sample.secret_value()] = 1
173:    records[-1]["note"] = sample.secret_value()
178:    records[-1]["note"] = sample.secret_value()
183:    "value in the header's stored line": (None, {**sample.HEADER, "origin": sample.secret_value()}, ["secret"]),
185:    "double-quoted assignment in wrong_result": (set_in("defect", "wrong_result", ASSIGNMENT), sample.HEADER, ["secret"]),
205:    records[1]["note"] = sample.secret_value()  # the second record is on line 3 of the list
213:    value = sample.secret_value()
after (family sentence-assertion):
208:    assert found.sentence.startswith("case-list.jsonl line 3 ")
217:    texts = [text for refusal in found for text in (refusal.case, refusal.sentence)]
after (family stale-docstring):
4:its refusals: a rule of one case as (code, sentence) pairs, a rule of the list as `Refusal`
28:class Refusal(NamedTuple):
194:    return [Refusal(code, record["id"], sentence) for code, sentence in found]
268:        Refusal("secret", names[number], f"case-list.jsonl line {number} matches a secret pattern")
275:    found = [] if cases else [Refusal("header-only", "-", "the case list holds no case record")]
280:            found.append(Refusal("bad-id", "-", f"the record on line {number} of case-list.jsonl has no valid identifier"))
282:            found.append(Refusal("repeated-id", name, f"the record on line {number} of case-list.jsonl repeats an identifier"))
293:            found.append(Refusal("same-task", name, f"{where} has the package and task of an earlier record"))
298:                found.append(Refusal("package-over-limit", name, f"{where} is the third scored case of its package, or a later one"))
300:                found.append(Refusal("second-package-no-note", name, f"{where} is the second scored case of its package and has no note"))
308:    found = [Refusal("no-folder", name, f"{sub}/{name} is not a folder") for sub, name in owned if entries[sub].get(name) != "dir"]
312:                found.append(Refusal("extra-file", "-", f"{sub}/ holds an entry{_named(name)} that is not a folder"))
314:                found.append(Refusal("no-record", "-", f"a folder{_named(name)} under {sub}/ belongs to no record"))
317:            found.append(Refusal("extra-file", "-", "the cases folder holds an entry that does not belong to the layout"))
326:        found.append(Refusal("scored-count", "-", "the full set needs 30 scored cases: 15 planted and 15 clean"))
329:        found.append(Refusal("pilot-mix", "-", "the full set needs one clean pilot, one planted pilot and one planted spare pilot"))
332:        found.append(Refusal("safety-count", "-", f"{safety} scored planted cases are security or data loss; the full set needs exactly 5"))
after (family helper-docstring):
1:"""The check of the case list and of the full set (`ftd/casecheck.py`, `check_list`)."""
23:    """Records in list order: p1, p2, p3, c01 (planted), c02 (clean)."""
30:    """p1 to p3, then c01 to c15 planted (c01 to c05 security or data loss), then c16 to c30 clean."""
47:    """Row: the last record (c02) gets another `id`; its folder is removed."""
155:    """Secret row: put the built value at the keys given, into c01 when the keys start with defect, else into c02."""
