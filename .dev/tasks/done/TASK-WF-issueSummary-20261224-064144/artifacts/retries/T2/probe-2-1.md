a68827ca05ef70f2d929a4850fdfcaf9979fab45
family=attachment-ismeta-ignored
defect form: a flag that the saved conversation writes inside the attachment object is read only at the top level of the record
search: grep -n -E isMeta src/superclaude/cli/asks/decide_worker.py
coupled sites: _content() in the same file (it reads the attachment's prompt) and the docstring of prompt_text()
before: 105:    if any(record.get(k) for k in ("isMeta", "isCompactSummary", "isSidechain")):
after: 105:    (comment) ; 109:        h.get(k) for h in holders for k in ("isMeta", "isCompactSummary", "isSidechain")
