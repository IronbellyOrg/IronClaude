32e3dd4753f6f5e4ff451b69c64deb200290acc2
A1 r1-1 F1.2 note docs/testing/release/e2e-install.sh:17 ac=scope amiss:n,false:n,harm:n,constraint:n the comment says every command runs under env -i but the local helper commands under the root do not
A1 r1-1 F1.3 note docs/testing/release/e2e-install.sh:391 ac=scope amiss:n,false:n,harm:n,constraint:n GREEN of A3 can carry the outcome wrote through the link; the XC entry says so
A1 r1-1 F1.4 minor tests/skills/test_release_testing_e2e_install.py:1146 ac=scope amiss:n,false:n,harm:n,constraint:n 10 of 24 mutants survive the tests (env -i removed from run, root refusal dropped, cleanup guard dropped, A1 A2 hooks checks replaced by true, A3 read-only check removed); follow-up candidate for the owner
A1 r1-1 F1.5 note docs/testing/release/e2e-install.sh:472 ac=scope amiss:n,false:n,harm:n,constraint:n a dry-run line still begins with the real form RESULT: GREEN
A2 r2-1 F2.1 minor tests/skills/test_release_testing_e2e_install.py:887 ac=scope amiss:n,false:n,harm:n,constraint:n only 1 of the 8 new scrub cases separates the old expression from the new; two more cases would pin it
A2 r2-1 F2.2 note docs/testing/release/e2e-install.sh:81 ac=scope amiss:n,false:n,harm:n,constraint:n an unencoded slash inside a password is not stripped; git cannot use such a remote
