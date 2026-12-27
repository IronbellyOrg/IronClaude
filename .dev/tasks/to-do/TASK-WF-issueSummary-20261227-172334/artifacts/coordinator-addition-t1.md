# Addition to task 1 (added on the coordinator's word, 2026-12-27, message msg_8e782be091f9)

Coordinator's words: "close the uv gap. My reviewer confirmed with uv 0.11.8, offline, that uv lock runs package build code through a find-links folder (pyproject.toml or uv.toml), a local package index (flat or simple) and a local index-url. Refuse local or file: values in find-links, index-url, extra-index-url and [[tool.uv.index]] url (remote indexes stay allowed), and refuse any uv.toml beside pyproject.toml (needs a file check in step 5 of refs/conflict-mechanical.md, the check function only gets the pyproject text). One failing-first test each."

It is a tightening; the reviewed plan text is left unchanged so its review digest still holds. The uv behaviour is the coordinator's reviewer's observation, not re-tested here.
