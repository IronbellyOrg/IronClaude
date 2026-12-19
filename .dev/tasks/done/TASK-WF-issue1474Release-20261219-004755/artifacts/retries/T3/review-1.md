33431d63a69b87601dec42346077cf7ede1a429d tree=807a77516269e516506ae85ff4b65f99134929a0
T3.AC1 met tests/release_prep/test_check.py:745,759 (both tests pass; both depend on w.run("edit", "6.2.0"))
T3.AC2 met tests/release_prep/conftest.py:231 and tests/release_prep/test_check.py:752 (only rp._origin is faked; real rp.main check)
T3.AC3 met tests/release_prep/conftest.py:174 (one fixture, no new test file)
T3.AC4 met tests/release_prep/ (392 passed)
F1.1 sev=blocking trigger=B4 ac=scope at=tests/release_prep/test_check.py:741 anchor="the bytes of the five paths" chk=n,n,n,y family=twice-run-record fix=record the bytes of [*rp.PREP_PATHS, rp._notes_path("6.2.0")] in _writer_state instead of rp.PREP_PATHS alone covers="record `git rev-parse HEAD`, `git status --porcelain` and the bytes of the five paths" first=A1 origin=new: _writer_state reads only the four rp.PREP_PATHS files. The brief's "five paths" are those four plus docs/releases/v6.2.0.md, which the writer's _prep_paths returns (scripts/release_prep_write.py:130-131). The notes file's bytes are never recorded. A change to it on the second run would show in git status --porcelain, which is compared, so the effect is small.
F1.1 resolved
