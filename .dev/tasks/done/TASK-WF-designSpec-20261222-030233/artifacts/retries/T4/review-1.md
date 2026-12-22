5779d0f4af7cb371fb651aec4023a70858587754 fc8dafbc1ad047fb92109bd84b2470afe789a548
T4.AC1: met. T4.AC1@tests/unit/test_ccsession_tag.py:2113,2121,2141-2143,2154,2163-2164,2613,2622
T4.AC2: met on what is checkable (the usage clause waits for Tasks 5 to 7). T4.AC2@tests/unit/test_ccsession_tag.py:2175-2219
T4.AC3: met. T4.AC3@tests/unit/test_ccsession_tag.py:2226-2230
T4.AC4: met. T4.AC4@tests/unit/test_ccsession_tag.py:2159,2162-2166
F1.1 sev=blocking trigger=B4 ac=scope at=tests/unit/test_ccsession_tag.py:2194 anchor=with `SESSION_ID` on line 1 chk=n,n,n,y family=seed-session-id fix=make the default session id the module constant SESSION_ID (keep the optional session argument and the return value) covers=Add `_seed_repo_label(tmp_path, cwd, name)`: ... with `SESSION_ID` on line 1 first=A1 origin=new: the helper writes a random uuid4 on line 1 of the label and as the transcript name, not SESSION_ID, and gained a fourth parameter and a return value the task text does not list.
