2bad1fb8cfa68bec29581c2b9e3505e9a39e1fd8
# probe for review r1-1 (written after the fix was drafted; the before-output is taken from the reviewer's cited lines, not re-run)

## family stop-list-incomplete
defect form: a word the AC names is missing from the stop list
command: grep -n -E "plan test issue related" src/superclaude/skills/sc-issue-protocol/scripts/candidate_overlap.py
before: no match (lines 42-46 held 'plan related issues' only)
coupled sites: none (single stop list)
after: 44:    "criteria priority approach plan test issue related issues affected "

## family unreadable-input-traceback
defect form: one handler reads attributes UnicodeDecodeError lacks
command: grep -n -E "except|err.filename" src/superclaude/skills/sc-issue-protocol/scripts/candidate_overlap.py
before: line 95 'except (OSError, UnicodeDecodeError)' and line 96 reads err.filename
coupled sites: the JSONDecodeError handler (separate, unaffected)
after:
96:    except UnicodeDecodeError:
98:    except OSError as err:
99:        _fail(f"cannot read {err.filename or 'input'}: {err.strerror or err}")
100:    except json.JSONDecodeError as err:
