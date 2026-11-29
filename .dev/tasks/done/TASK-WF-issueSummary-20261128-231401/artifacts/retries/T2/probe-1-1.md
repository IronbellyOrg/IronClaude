9779e58d3fd65c56cb20a6a12b77de5602c045d8
## family=unpinned-l2-cap
Defect form: The authority-reference is pinned, but deleting the authoritative numeric L2 cap still passes positive rule checks.
Search command: git grep -n -F -e '1 per incident, 2 per lineage' -e 'liveness-api-error-routing' -e 'api-error-accounting' -e 'test_api_error_check_fails' -- src/superclaude/core/WORKER-CONTRACT.md tests/skills/test_worker_contract.py
Before-output:
src/superclaude/core/WORKER-CONTRACT.md:156:| L2 nudge | Typed with `--wait-submit`; the S6 variant is an interrupt plus a handoff request | L1 confirms S3, S9 or S6 at an identified prompt | 1 per incident, 2 per lineage; a nudge with no turn start still counts |
tests/skills/test_worker_contract.py:223:    "liveness-api-error-routing": (
tests/skills/test_worker_contract.py:269:    "api-error-accounting": (
tests/skills/test_worker_contract.py:1183:def test_api_error_check_fails_when_individual_clause_removed(
tests/skills/test_worker_contract.py:1217:    _check_rule(text, "api-error-accounting")
tests/skills/test_worker_contract.py:1220:        _check_rule(_contract(), "api-error-accounting")
Coupled sites: L2 authoritative row remains unchanged. Add a line-scoped numeric-cap pin beside the new routing pins and one mutation beside the new API-error mutation tests; keep the subsection accounting reference and existing callers unchanged. Only the matching test file needs repair.
after: src/superclaude/core/WORKER-CONTRACT.md:156: authoritative numeric cap unchanged.
after: tests/skills/test_worker_contract.py:225: ["1 per incident, 2 per lineage; a nudge with no turn start still counts"],
after: tests/skills/test_worker_contract.py:227: "liveness-api-error-routing": (
after: tests/skills/test_worker_contract.py:273: "api-error-accounting": (
after: tests/skills/test_worker_contract.py:1178: def test_api_error_check_fails_when_authoritative_cap_removed(tmp_path, monkeypatch):
after: tests/skills/test_worker_contract.py:1201: def test_api_error_check_fails_when_individual_clause_removed(
after: tests/skills/test_worker_contract.py:1235: _check_rule(text, "api-error-accounting")
after: tests/skills/test_worker_contract.py:1238: _check_rule(_contract(), "api-error-accounting")
