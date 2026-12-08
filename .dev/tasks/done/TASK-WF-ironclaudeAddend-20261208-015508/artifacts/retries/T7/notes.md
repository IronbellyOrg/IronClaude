c5b2adfb9c2ce13e34dade5ba517e652d197a328
A1 r1-1 F1.1 note tests/skills/test_confirmation_channels.py:42 ac=scope n,n,n,n Line 42 (the new NEVER_COUNTS string, about 91 characters) and the def at line 132 may exceed 88 characters; form only. Checked: ruff check passes and ruff format --check passes on the file (E501 is ignored in pyproject.toml, line length is handled by ruff format).
