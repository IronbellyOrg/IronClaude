start sha: 8ae1a4f93466972c6a58e2b5254675f84927f5ec
review 1-1 (prompt-1-1.md): all six AC met (T2.AC1 to T2.AC6). Blocking findings F1.1 and F1.2 (family real-record-rerun); F1.3 is a minor (catch-all code in `code_of`), fixed with the same pass.

F1.1 ac=scope at=tests/skills/test_release_protocol.py:104 chk=n,n,n,y family=real-record-rerun: the fake gh ignored `-q .login`, so the real record.sh could never reach RECORD ok.
F1.2 ac=scope at=tests/skills/test_release_protocol.py:175 chk=n,n,n,y family=real-record-rerun: with RELEASE_TEST_RECORD_SH set, four stub-steered record tests failed.
F1.3 (minor): `code_of` catch-all printed ORIGIN for an unknown check name.

Fix pass 1 (one pass): `project()` in the fake gh; `Scratch.seed_real_record`; new test `test_real_record_script_reaches_record_ok_through_the_helper`; `use_stub` for `test_record_*`; catch-all now prints UNKNOWN_CHECK. Stub run: 53 passed, 1 skipped. Real-script run (RELEASE_TEST_RECORD_SH set): 54 passed.
