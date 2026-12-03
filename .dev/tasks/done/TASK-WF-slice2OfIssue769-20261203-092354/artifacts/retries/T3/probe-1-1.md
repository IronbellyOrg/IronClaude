673799e31a84e3a2d0d2c63b5e5e7c971b491cd8
family=ac3-message
defect form: an assert of a new test, or of a helper a new test calls, has no message or a message without the issue 769 owner's yes
command: grep -nE '^ *assert ' tests/core/test_project_claude_md_absolute_rules.py
coupled sites: asserts inside _archived_part_hashes, test_archive_holds_every_removed_part_verbatim, test_archive_check_detects_an_altered_or_missing_part, test_removed_part_heading_is_gone_from_claude_md
before:
59:    assert text.count(heading) == 1, f"heading missing or repeated: {heading}"
69:    assert _sha256(_section(heading)) == _SECTION_SHA256[heading], (
76:    assert phrase in _section(heading), (
84:    assert _sha256(_section(_WORKTREE, text)) != _sha256(_section(_WORKTREE, edited))
99:    assert not _over_ceiling(size), (
106:    assert not _over_ceiling(_MAX_CLAUDE_MD_BYTES)
107:    assert _over_ceiling(_MAX_CLAUDE_MD_BYTES + 1)
127:    assert archive.count(_ARCHIVE_HEADING) == 1, "archive section missing or repeated"
140:    assert not missing, (
148:    assert _missing_parts(archive) == []
152:    assert altered != archive
153:    assert _missing_parts(altered) == ["## 📊 Package Information"]
154:    assert (
167:    assert heading not in lines, (
after:
59:    assert text.count(heading) == 1, f"heading missing or repeated: {heading}"
69:    assert _sha256(_section(heading)) == _SECTION_SHA256[heading], (
76:    assert phrase in _section(heading), (
84:    assert _sha256(_section(_WORKTREE, text)) != _sha256(_section(_WORKTREE, edited))
99:    assert not _over_ceiling(size), (
106:    assert not _over_ceiling(_MAX_CLAUDE_MD_BYTES)
107:    assert _over_ceiling(_MAX_CLAUDE_MD_BYTES + 1)
127:    assert archive.count(_ARCHIVE_HEADING) == 1, (
142:    assert not missing, (
150:    assert _missing_parts(archive) == [], f"archive already lacks a part; {_OWNER_YES}"
154:    assert altered != archive, f"the byte edit found nothing to alter; {_OWNER_YES}"
155:    assert _missing_parts(altered) == ["## 📊 Package Information"], (
159:    assert len(_missing_parts(unfenced)) == 1, (
167:    assert heading not in lines, (
