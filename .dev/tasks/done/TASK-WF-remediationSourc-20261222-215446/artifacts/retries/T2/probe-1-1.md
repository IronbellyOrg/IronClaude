f15087bc0bb17aded26dc040f39a4fd100214d3b
# Family probes for review r1-1 of T2 (written before the first fix)

## family sidechain-test-nondiscriminating
defect form: a test whose docstring names a mutant that the test does not kill (here, the sidechain skip as relay source and as the record that showed the question).
command: grep -n -i -F -e sidechain -- tests/asks/test_decision_matching.py
before:
925:# ``isSidechain``, ``gitBranch``), never read from ``~/.claude/projects``. No test here builds a
1013:            "isSidechain": False,
1618:            "isSidechain": False,
1668:    def sidechain(self, record: dict) -> dict:
1669:        return {**record, "isSidechain": True}
1853:def test_sidechain_records_are_skipped_as_source_as_shown_record_and_as_boundary(world):
1854:    """Mutant: ignore ``isSidechain`` (a sidechain relay would count and a sidechain line cut)."""
1860:            tx.sidechain(tx.result(relay_msg(1))),
1863:            tx.sidechain(tx.person("a sidechain typed line")),  # not a boundary
1864:            tx.sidechain(
coupled sites: the other-session test (same three skips) at tests/asks/test_decision_matching.py:1878 keeps the same structure; its relay-source and shown-record cases are checked together with this family.
after: 1853:@pytest.mark.parametrize("skipped", ["sidechain", "other_session"]) / 1854:def test_sidechain_and_other_session_records_are_skipped_in_all_three_roles( (one parametrised test replaces both; each of the roles relay source, boundary and shown record is proved alone, and a fourth case shows a skipped text does not hide a real verbatim one)

## family contract-citation
defect form: a line number cited in the T2 contracts note that is off by one against the live source.
command: grep -n -E -e "line [0-9]+|:[0-9]+" -- .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/t2-contracts.md
before: lines 9, 10, 17, 19, 20, 27, 28, 29 and 30 cite source lines; line 10 cites relay.py "line 471" for the literal "ask-relay", which is on line 472 (checked: sed -n 470,473p src/superclaude/cli/asks/relay.py).
coupled sites: every other citation of that file (relay.py 424, 435-437, 458, 617; decision_commands.py 687, 776, 930, 952; decision_ingest.py 586, 635, 645, 661, 764, 856, 876; sweep/asks.py 108, 497, 578, 684, 722, 765; harvest.py 255, 427; decision_match.py 32-38, 109, 242-363) is re-checked in the same pass.
after: line 10 now cites relay.py "line 472" (checked: sed -n 470,473p shows the literal on 472); the other citations were re-checked against the live files by grep and agree.
