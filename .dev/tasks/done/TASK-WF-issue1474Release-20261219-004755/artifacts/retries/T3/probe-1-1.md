33431d63a69b87601dec42346077cf7ede1a429d
family: twice-run-record
defect form: the twice-run record lists only four of the five prep paths
command: grep -nE "PREP_PATHS|v6.2.0.md" tests/release_prep/test_check.py
before:
364:    prep(world, **{"docs/releases/v6.2.0.md": notes})
663:    prep(world, **{"docs/releases/v6.2.0.md": f"# 6.2.0\n{line}\n"})
666:    assert f"docs/releases/v6.2.0.md:2: {line.strip()}" in out
683:    prep(world, **{"docs/releases/v6.2.0.md": f"# 6.2.0\n{line}\n"})
701:    prep(world, **{"docs/releases/v6.2.0.md": path.read_text(encoding="utf-8")})
707:    prep(world, **{"docs/releases/v6.2.0.md": TEMPLATE.read_text(encoding="utf-8")})
723:        prep(world, **{"docs/releases/v6.2.0.md": f"# 6.2.0\n{line}\n"})
733:    w.put("docs/releases/v6.2.0.md", "Notes for 6.2.0\n")
741:        [(w.repo / path).read_bytes() for path in rp.PREP_PATHS],
751:        changelog.count("Read the [6.2.0 release notes](docs/releases/v6.2.0.md).") == 1
762:    w.put("docs/releases/v6.2.0.md", "Notes for 6.2.0\n")
767:    assert committed == {*rp.PREP_PATHS, "docs/releases/v6.2.0.md"}
coupled sites: tests/release_prep/test_check.py _writer_state (the record) and test_writer_prep_commit_stays_in_scope (its expected set already names the notes path)
after:
364:    prep(world, **{"docs/releases/v6.2.0.md": notes})
663:    prep(world, **{"docs/releases/v6.2.0.md": f"# 6.2.0\n{line}\n"})
666:    assert f"docs/releases/v6.2.0.md:2: {line.strip()}" in out
683:    prep(world, **{"docs/releases/v6.2.0.md": f"# 6.2.0\n{line}\n"})
701:    prep(world, **{"docs/releases/v6.2.0.md": path.read_text(encoding="utf-8")})
707:    prep(world, **{"docs/releases/v6.2.0.md": TEMPLATE.read_text(encoding="utf-8")})
723:        prep(world, **{"docs/releases/v6.2.0.md": f"# 6.2.0\n{line}\n"})
733:    w.put("docs/releases/v6.2.0.md", "Notes for 6.2.0\n")
743:            for path in (*rp.PREP_PATHS, rp._notes_path("6.2.0"))
754:        changelog.count("Read the [6.2.0 release notes](docs/releases/v6.2.0.md).") == 1
765:    w.put("docs/releases/v6.2.0.md", "Notes for 6.2.0\n")
770:    assert committed == {*rp.PREP_PATHS, "docs/releases/v6.2.0.md"}
