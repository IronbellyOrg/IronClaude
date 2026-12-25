# Raw records kept out of git

Generated records of more than 1,000 lines stay out of the repository (owner's rule). They are listed here with their sha256.

| Record | Lines | sha256 | Where it was when this list was written |
|---|---|---|---|
| Full log of the first `make test` run of Task 5 (normal environment; exit 2; 9 failed, 53,750 passed) | 2,065 | 62f2abafd7ff536955d079b166838565006ee19f54bacda6c3ceb4e00a76d966 | /tmp/ic1671/impl/make-test.log |
| Full log of the second `make test` run of Task 5 (43 session variables removed; exit 2; 10 failed, 53,749 passed) | 2,091 | 0618464b80fa768a212a443b3c409a2d2854a9e5bdb983f68f296759044de655 | /tmp/ic1671/impl/make-test-clean.log |

Both files are in a temporary folder of the worker's machine and are not kept for good. The outcome lines and the failing test names are in `t5-repo-checks.txt` beside this file.
