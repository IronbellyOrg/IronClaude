32e3dd4753f6f5e4ff451b69c64deb200290acc2 tree=e272c126ef5b99bc2532d03ab1d7467792bd158a
T19.AC1 met @tests/skills/test_release_testing_e2e_install.py:660
T19.AC2 met @docs/testing/release/e2e-install.sh:3
F1.1 sev=blocking trigger=B2 ac=scope at=docs/testing/release/e2e-install.sh:81 anchor=docs/testing/release/README.md:110 chk=n,y,n,n family=origin-url-scrub fix=change the sed to strip through the last @ of the authority part (s#^\(https://\)[^/]*@#\1#) and add tests for user:pw@, user:p@ss@, a bare token@ and no credentials first=A1 origin=new: the README and the script comment say any user name or password is removed, but a password holding an unencoded @ leaves its tail (https://user:p@ss@github.com/O/R.git becomes https://ss@github.com/O/R), which is printed on the origin= line and passed to pipx (orchestrator read back by running the script sed on the counterexample)
F1.2 sev=note ac=scope at=docs/testing/release/e2e-install.sh:17 chk=n,n,n,n family=env-i-wording: the comment says every command runs under env -i but local helper commands under the root do not
F1.3 sev=note ac=scope at=docs/testing/release/e2e-install.sh:391 chk=n,n,n,n family=a3-symlink-verdict: GREEN can carry the outcome wrote through the link; the XC entry says so
F1.4 sev=minor ac=scope at=tests/skills/test_release_testing_e2e_install.py:1146 chk=n,n,n,n family=test-survivors: 10 of 24 mutants survive (env -i removed from run, root refusal dropped, cleanup_root guard dropped, A1 and A2 and hooks checks replaced by true, A3 read-only check removed)
F1.5 sev=note ac=scope at=docs/testing/release/e2e-install.sh:472 chk=n,n,n,n family=dry-run-marking: a dry run line still starts with the real form RESULT: GREEN
F1.1 resolved
