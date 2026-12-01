c079273fff3c9d5be88199c1d7e171b6c74e1417
family transcript-glob-dotfiles
defect form: a transcript glob counts files that are not transcripts (dotfiles)
search: grep -n -E 'glob\(|startswith' tools/transcripts.py tools/test_transcripts.py
before:
tools/transcripts.py:96:    for p in sorted(projects.glob("*/*.jsonl")):
tools/transcripts.py:98:    for p in sorted(projects.glob("*/*/subagents/*.jsonl")):
tools/test_transcripts.py:167:    outputs = [p for p in root.rglob("*") if p.is_file()]
tools/test_transcripts.py:170:    assert all("local" in p.parts for p in outputs if p.name.startswith("transcript"))
coupled sites: transcript_files(), the file counts in scan(), the coverage numbers
after:
tools/transcripts.py:100:    for p in sorted(projects.glob("*/*.jsonl")):
tools/transcripts.py:101:        if not p.name.startswith("."):
tools/transcripts.py:103:    for p in sorted(projects.glob("*/*/subagents/*.jsonl")):
tools/transcripts.py:104:        if not p.name.startswith("."):
tools/test_transcripts.py:175:    outputs = [p for p in root.rglob("*") if p.is_file()]
tools/test_transcripts.py:178:    assert all("local" in p.parts for p in outputs if p.name.startswith("transcript"))
