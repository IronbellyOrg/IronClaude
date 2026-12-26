54ee152cccf2a1e6f825dd0d07cee258a111d7c9
family: unnormalized-pattern-match
defect form: the pattern test matches the rendered name as text, while resume matches the path inside the folder after ./ and /../ parts are resolved, so a template with such a part escapes the test
command: grep -n -e 'fullmatch(name)' -e 'def record_name' -e 'confine_path(root' src/superclaude/cli/swarm/preflight.py
before:
1767:    def record_name(index: int, model_slug: str) -> str:
1781:    if len({confine_path(root / name, root) for name in plain}) != count:
1793:                if any(pattern.fullmatch(name) for pattern in patterns[other]):
coupled sites: src/superclaude/cli/swarm/preflight.py line 1781 (the same-file test resolves the names on its own; with resolved names it compares them directly) and the documentation text of check_filename_template; tests/swarm/test_preflight.py test_bad_filename_template_is_refused (gets the ./ case)
after:
1769:    def record_name(index: int, model_slug: str) -> str:
1774:        resolved = confine_path(root / f"{base}.meta.json", root)
1796:                    if any(pattern.fullmatch(name) for pattern in patterns[other]):
tests/swarm/test_preflight.py:514:        "./{lens}-{model_slug}-{index:02d}.md",  # the same files, written with ./
