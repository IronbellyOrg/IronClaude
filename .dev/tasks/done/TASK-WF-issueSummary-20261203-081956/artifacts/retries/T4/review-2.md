8ef03820507c2d9ba6ee1404e8e040f288149cf4 tree=599984a4d1e8af1cc21e2c7282ff3392cf60ed2a
F4.1 resolved
F4.2 resolved
F4.3 resolved
T4.AC1 met ./artifacts/t4-test.log:9 (13 tests pass); tests/skills/test_coordinator_startup_contract.py:143,173,189,234 (the four required mutation cases)
T4.AC2 met ./artifacts/t4-skills-suite.log:4; ./artifacts/t4-test.log:11,28
F4.4 sev=blocking trigger=B4 ac=scope at=tests/skills/test_coordinator_startup_contract.py:224 anchor="each mutation case copies that directory with `shutil.copytree` into `tmp_path`" chk=n,n,n,y family=mutation-arrangement fix=Copy the skill directory with _copy(tmp_path) and pass that copy to check_precedence alongside the temporary contract first=A2 origin=fix-induced: The new contract-label mutation still passes SKILL_DIR directly, so it does not follow the required arrangement.
F4.1 resolved
F4.2 resolved
F4.3 resolved
F4.4 resolved
