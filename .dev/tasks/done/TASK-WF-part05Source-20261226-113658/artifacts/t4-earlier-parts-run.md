argv: uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME=/tmp/tmp.1QyqrSPsd5 PYTHONDONTWRITEBYTECODE=1 pytest tests/cli/test_install_skill_safety.py tests/cli/test_install_user_setup.py tests/cli/test_install_retired_files.py tests/cli/test_install_failures.py tests/cli/test_update_command.py tests/cli/test_install_keep.py tests/cli/test_init_lite.py -q -p no:cacheprovider --deselect tests/cli/test_install_failures.py::test_install_into_read_only_claude_folder_fails_without_traceback
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=1 of=12 truncated=no
raw: .dev/evidence/TASK-WF-part05Source-20261226-113658/t4-earlier-parts-run-20261226T131649Z-5e642737.log sha256=5e6427373e0b9899f6537c552dba158de4182934c68bf7e71ada867234e6c4d6 bytes=1028 lines=12 redactions=0
@@ raw 12-12 sha256=acf268c650d78ccc32ffbb946e670df2f023a1b53dde909abe9d98d3f0c74e52
306 passed, 1 deselected, 1 warning in 16.59s
