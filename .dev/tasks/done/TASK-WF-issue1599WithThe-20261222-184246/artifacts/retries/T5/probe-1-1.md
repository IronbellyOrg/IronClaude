3c4fddfbac592898c1ecf87b187afc2e94052aa0
note: written after the one-line fix edit was already applied (the order of the family probe rule was not kept); the before-output below is read from the pinned reviewed tree r1-1 (tree 9da43700cf7cf68ded5c976abcfa0c0b1b0a32a8), the after-output from the fixed worktree.

family: progress-normalisation
defect form: a value of detail.dimensions.progress other than exactly "quiet" is kept as its own text instead of reading as "advancing"
command: grep -n -E -e "PROGRESS_QUIET|PROGRESS_ADVANCING|isinstance\(value, str\)" -- src/superclaude/cli/coord_watch/observation.py
before (tree r1-1):
- observation.py: import block holds PROGRESS_ADVANCING only; _progress_of ends `return value if isinstance(value, str) and value else PROGRESS_ADVANCING`; Row default and _stored default use PROGRESS_ADVANCING
coupled sites: Row.progress default, _stored default in diff_fields, the module docstring paragraph, the comment above the "progress" key in _parse_row, the FINGERPRINT_FIELDS pin in tests/coord_watch/test_observation.py (all in the one file or its test; no other source file reads dims "progress")
after: see the lines appended below after the fix
after:
40:    PROGRESS_ADVANCING,
41:    PROGRESS_QUIET,
100:        if name.startswith("NOTE_ORIGIN_") and isinstance(value, str)
142:    progress: str = PROGRESS_ADVANCING
205:    return value is None or isinstance(value, str)
210:    return PROGRESS_QUIET if value == PROGRESS_QUIET else PROGRESS_ADVANCING
511:        return record.get(name, PROGRESS_ADVANCING)
