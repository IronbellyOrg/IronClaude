argv: git grep -nE 'run_create_stdout|InfraDocs' -- src tests
exit code: 0
result: pass
complete: yes
summary: kind=command kept=2 of=2 truncated=no
raw: .dev/evidence/TASK-WF-part12Source-20261228-005100/reference-search-before-20261228T005855Z-8b8a1600.log sha256=8b8a1600fac601f03ff4163315c9d941e2d7005522d90e35078f55f9f6dcf4ab bytes=186 lines=2 redactions=0
@@ raw 1-2 sha256=8b8a1600fac601f03ff4163315c9d941e2d7005522d90e35078f55f9f6dcf4ab
src/superclaude/hooks/auggie-projects.txt.example:1:/config/workspace/InfraDocs
tests/cli/test_install_hooks.py:117:        "/config/workspace/InfraDocs\n/config/workspace/IronClaude\n"
