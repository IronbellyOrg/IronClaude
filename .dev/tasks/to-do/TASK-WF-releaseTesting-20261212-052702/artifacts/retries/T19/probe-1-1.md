32e3dd4753f6f5e4ff451b69c64deb200290acc2
family: origin-url-scrub
defect form: the URL scrub removes only the user part before the first at sign so a credential tail stays
command: grep -n -E 'norm_url|s#\^|origin=|user name or password' docs/testing/release/e2e-install.sh docs/testing/release/README.md tests/skills/test_release_testing_e2e_install.py
before:
e2e-install.sh:72 e2e-install.sh:73 e2e-install.sh:81 e2e-install.sh:84 e2e-install.sh:115 README.md:110 
coupled sites: the ssh and scp forms of norm_url, the origin= echo, the pipx source line, the README contract line and the script comment, the credential tests
after: origin-url-scrub: e2e-install.sh:72 e2e-install.sh:73 e2e-install.sh:81 e2e-install.sh:84 e2e-install.sh:115 README.md:110 test_release_testing_e2e_install.py:339 (sed at line 81 now strips through the last at sign of the authority part)
