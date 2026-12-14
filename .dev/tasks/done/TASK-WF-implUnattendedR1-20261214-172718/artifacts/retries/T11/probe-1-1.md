efed62954871889d4e4d5dddef1d61839bcbda4c
family: merge-base-staleness (F1.1)
defect form: a staleness test requires old edit prefixes to be present in the merge base, which fails once the branch is merged
command: grep -n -E -e '_EDITS|cannot go stale|_base_text|merge_base' tests/skills/test_implement_unattended.py
before:
796:_EDITS = {
822:_EDITS["plugins/superclaude/commands/implement.md"] = _EDITS[
825:_EDITS["plugins/superclaude/skills/sc-implement-protocol/SKILL.md"] = _EDITS[
845:def _merge_base():
855:def _base_text(base: str, rel: str):
862:    found = _merge_base()
892:    allowed = [list(e) for e in _EDITS.get(rel, ())]
911:    old = _base_text(base, f"src/superclaude/skills/sc-implement-protocol/{rel}")
927:@pytest.mark.parametrize("rel", sorted(_EDITS))
929:    old = _base_text(base, rel)
936:    old = _base_text(base, rel)
942:    """Every allowed edit matches a real base line, so the list cannot go stale."""
943:    for rel, edits in _EDITS.items():
944:        old = [ln.strip() for ln in _base_text(base, rel).splitlines()]
coupled sites: the _EDITS table, test_the_allowed_removals_are_exactly_the_edited_lines, the base fixture and _check_pre_change in tests/skills/test_implement_unattended.py
