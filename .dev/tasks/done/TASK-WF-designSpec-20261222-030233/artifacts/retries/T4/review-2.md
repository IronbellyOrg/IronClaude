5779d0f4af7cb371fb651aec4023a70858587754 ee2213478921c2b11a92a8d8e4adf763fccea075
T4.AC1: met by reading. T4.AC1@tests/unit/test_ccsession_tag.py:2113,2121,2141-2143,2163-2164
T4.AC2: unmet. T4.AC2@tests/unit/test_ccsession_tag.py:2190-2194 findings F2.1, F2.2 (`_coord_repo` 2178, `_holder` 2212, `_fake_ps` 2221 have one-line docstrings; `_seed_repo_label` has five lines; no test uses the helpers yet, a clause that depends on Tasks 5 to 7)
T4.AC3: met. T4.AC3@tests/unit/test_ccsession_tag.py:2227-2231
T4.AC4: met. T4.AC4@tests/unit/test_ccsession_tag.py:2159,2165-2166
F1.1 resolved
F2.1 sev=blocking trigger=B1 ac=T4.AC2 at=tests/unit/test_ccsession_tag.py:2190 anchor=each have a one-line docstring chk=y,n,n,n family=docstring-one-line fix=cut the `_seed_repo_label` docstring to one line first=A1 origin=late: the `_seed_repo_label` docstring runs over five lines (2190-2194), against the AC wording.
F2.2 sev=blocking trigger=B4 ac=scope at=tests/unit/test_ccsession_tag.py:2222 anchor=for the modes exits-1, prints-nothing and prints-rows-without-own-pid chk=n,n,n,y family=fake-ps-mode-name fix=rename the dictionary key and the docstring text from `no-own-pid` to `prints-rows-without-own-pid` first=A1 origin=late: the third mode is keyed `no-own-pid` (2225), not the name the task gives; a later test written from the task text would raise KeyError.
F2.1 resolved
F2.2 resolved
