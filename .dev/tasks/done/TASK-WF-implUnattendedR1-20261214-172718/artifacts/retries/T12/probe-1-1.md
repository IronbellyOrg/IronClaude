f04c4d8301fccc5deafd45473e306a87f0ba2ab5
family: full-suite-not-green (F1.1)
defect form: the project .venv lacks the pinned dev dependency ruff, so two tests that run python -m ruff fail
command: grep -n -E -e 'ruff' pyproject.toml
before:
50:    # Pinned exactly: `ruff format` output is version-sensitive, so an
51:    # unpinned floor let CI install newer ruffs whose reformatting drifted
52:    # `ruff format --check` red against the committed tree. Pin so CI and
54:    "ruff==0.15.20",
coupled sites: .venv package set only; no repository file is edited
