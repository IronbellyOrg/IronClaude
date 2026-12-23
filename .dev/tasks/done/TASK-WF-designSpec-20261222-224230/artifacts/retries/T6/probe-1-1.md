2768e1e6b58a4c5c6c03ec18616f8cdf5396ee87
family regex-dollar-anchor
defect form: a validation pattern ending in a dollar sign used with match, so a trailing newline passes
command: grep -n -E 'match\(|re.compile' src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py
before-output (05eff9912a43cc2450b4a5fc4d44a6f80585a469):
63:_MARKER_LINE = re.compile(r"^<!-- sc:precedent v1 pr=([0-9]+) issue=([0-9]+) -->$")
131:_REPO = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
132:_MERGE_COMMIT = re.compile(r"^[0-9a-f]{40}$")
133:_BASE = re.compile(r"^[A-Za-z0-9._/-]{1,100}$")
134:_KIND = re.compile(r"^[a-z][a-z0-9-]{1,39}$")
135:_DATE = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")
136:_SAFE_PATH = re.compile(r"^[A-Za-z0-9_][A-Za-z0-9._/-]{0,299}$")
138:    re.compile(r"(^|/)(tests?|__tests__)/"),
139:    re.compile(r"(^|/)test_[^/]*$"),
140:    re.compile(r"_test\.[a-z]+$"),
141:    re.compile(r"\.(test|spec)\.[a-z]+$"),
144:_PATH_TOKEN = re.compile(r"[A-Za-z0-9_./-]*(/|\.[A-Za-z0-9_])[A-Za-z0-9_./-]*")
145:_NAME_WORD = re.compile(
171:    if not isinstance(path, str) or not _SAFE_PATH.match(path):
243:    if not isinstance(entry["repo"], str) or not _REPO.match(entry["repo"]):
250:    if not isinstance(entry["merge_commit"], str) or not _MERGE_COMMIT.match(
254:    if not isinstance(entry["base"], str) or not _BASE.match(entry["base"]):
256:    if not isinstance(entry["kind"], str) or not _KIND.match(entry["kind"]):
282:    if not isinstance(closed, str) or not _DATE.match(closed):
309:    marker = _MARKER_LINE.match(lines[starts[0]].strip())
coupled sites: is_safe_path, validate_entry, parse_comment, tests refusing values in tests/skills/test_issue_precedent.py
after:
family gh-write-gate-gaps
defect form: a write-flag blacklist that misses a flag with its value attached
command: grep -n -E '_WRITE_FLAGS|startswith' src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py
before-output (05eff9912a43cc2450b4a5fc4d44a6f80585a469):
173:    if ".." in path.split("/") or "//" in path or path.startswith(".git/"):
305:    starts = [i for i, ln in enumerate(lines) if ln.startswith("<!-- sc:precedent")]
334:_WRITE_FLAGS = {"-X", "--method", "-f", "-F", "--field", "--raw-field", "--input"}
342:        if arg in _WRITE_FLAGS or arg.startswith(("--method=", "--field=", "-X")):
coupled sites: gh_args_are_read_only, run_gh, the refusal tests in tests/skills/test_issue_precedent.py
after:
63:_MARKER_LINE = re.compile(r"^<!-- sc:precedent v1 pr=([0-9]+) issue=([0-9]+) -->$")
131:_REPO = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
132:_MERGE_COMMIT = re.compile(r"^[0-9a-f]{40}$")
133:_BASE = re.compile(r"^[A-Za-z0-9._/-]{1,100}$")
134:_KIND = re.compile(r"^[a-z][a-z0-9-]{1,39}$")
135:_DATE = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")
136:_SAFE_PATH = re.compile(r"^[A-Za-z0-9_][A-Za-z0-9._/-]{0,299}$")
138:    re.compile(r"(^|/)(tests?|__tests__)/"),
139:    re.compile(r"(^|/)test_[^/]*$"),
140:    re.compile(r"_test\.[a-z]+$"),
141:    re.compile(r"\.(test|spec)\.[a-z]+$"),
144:_PATH_TOKEN = re.compile(r"[A-Za-z0-9_./-]*(/|\.[A-Za-z0-9_])[A-Za-z0-9_./-]*")
145:_NAME_WORD = re.compile(
after (gate):
173:    if ".." in path.split("/") or "//" in path or path.startswith(".git/"):
305:    starts = [i for i, ln in enumerate(lines) if ln.startswith("<!-- sc:precedent")]
336:_FLAG_ALONE = {"--paginate"}
337:_FLAG_WITH_VALUE = {"--jq", "--json", "--repo"}
349:        if arg in _FLAG_WITH_VALUE:
356:        if arg in _FLAG_ALONE:
359:        if arg.startswith("-"):
