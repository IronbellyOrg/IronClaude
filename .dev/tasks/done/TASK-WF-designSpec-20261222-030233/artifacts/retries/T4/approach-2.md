5779d0f4af7cb371fb651aec4023a70858587754
(implementer claims, not evidence)
Built: optional `cwd` on `_orca_tty`, optional keyword-only `cwd` and `check` on `_orca_no_tty` (check=False returns output, record or None, exit status), optional `folder` on `_tab_runs`, and the helpers `_repo_name`, `_coord_repo`, `_seed_repo_label`, `_holder`, `_fake_ps` in tests/unit/test_ccsession_tag.py.
Why: the holder check reads every process of the user, so each test needs its own repository name and, where it matters, its own seeded session id; the helpers keep the defaults of the existing callers.
Believed met: T4.AC1 (118 existing launcher tests pass), T4.AC3 (fake ps only under tmp_path/tools), T4.AC4 (a scratch run showed exit 75 with record None and no FileNotFoundError).
Believed met but judged otherwise: T4.AC2 (docstrings; the usage clause waits for Tasks 5 to 7).
