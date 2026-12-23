7fb262efd02a018364b4b330e7554b6aefe0ecde

family owner-approver-format (review r1-1): the approver check is weaker than the format the guide and the error message state.
search: grep -rnE 'OWNER_APPROVER|owner: <name>' scripts/ci_selection.py docs/developer-guide/test-suite-and-ci.md tests/ci_support/test_selection_ledger.py
before:
scripts/ci_selection.py:158:# "owner: <name>, <date>": a guard against mistakes, the tool cannot tell who typed it.
scripts/ci_selection.py:159:OWNER_APPROVER = re.compile(r"owner: \S.*\d{4}-\d{2}-\d{2}")
scripts/ci_selection.py:229:            isinstance(approver, str) and OWNER_APPROVER.match(approver)
scripts/ci_selection.py:233:                f"'owner: <name>, <YYYY-MM-DD>', not {approver!r}"
docs/developer-guide/test-suite-and-ci.md:99:`tests/ci_support/ledger.yaml` lists every test that is dropped, merged, moved, reduced or kept on purpose, so that a test that disappears from a lane is always explained. The five actions are `drop`, `merge`, `move`, `reduce` and `keep`. A row other than `keep` needs the protection lost, why the return on investment is too low, what still covers it, how to revert it, an approver, and the time saved (measured worker seconds and run links). The file starts with one `keep` row for every id that the big job and a swarm lane both collect today; the coordinator approved them on 2026-12-23 (approver `COORD-IronClaude, 2026-12-23`). On a `drop`, `merge`, `move` or `reduce` row the approver must read `owner: <name>, <date>`, and `ledger --validate` refuses anything else. That guards against mistakes only: the tool cannot tell who typed the text.
coupled: scripts/ci_selection.py error message; guide ledger paragraph; test_only_an_owner_approver_counts_on_a_row_that_changes_a_test
after:
scripts/ci_selection.py:158:# "owner: <name>, <date>": a guard against mistakes, the tool cannot tell who typed it.
scripts/ci_selection.py:159:OWNER_APPROVER = re.compile(r"owner: \S.*, \d{4}-\d{2}-\d{2}")
scripts/ci_selection.py:229:            isinstance(approver, str) and OWNER_APPROVER.fullmatch(approver)
scripts/ci_selection.py:233:                f"'owner: <name>, <YYYY-MM-DD>', not {approver!r}"
docs/developer-guide/test-suite-and-ci.md:99:`tests/ci_support/ledger.yaml` lists every test that is dropped, merged, moved, reduced or kept on purpose, so that a test that disappears from a lane is always explained. The five actions are `drop`, `merge`, `move`, `reduce` and `keep`. A row other than `keep` needs the protection lost, why the return on investment is too low, what still covers it, how to revert it, an approver, and the time saved (measured worker seconds and run links). The file starts with one `keep` row for every id that the big job and a swarm lane both collect today; the coordinator approved them on 2026-12-23 (approver `COORD-IronClaude, 2026-12-23`). On a `drop`, `merge`, `move` or `reduce` row the approver must read `owner: <name>, <date>`, and `ledger --validate` refuses anything else. That guards against mistakes only: the tool cannot tell who typed the text.
