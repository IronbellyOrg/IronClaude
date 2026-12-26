8239170d82d1de0c7e095f238a2f979096a9f366
family: bracket-line
defect form: a test row puts the line of brackets after more than one record, so it is not the second line that the criterion and the helper's description name
command: grep -n -F -e 'brackets(' -e 'second line' -e 'many(40)' -- .dev/eval-workspaces/exp-find-then-disprove/tests/test_prepare_cases_command.py
before (the same search over the file of the reviewed tree r1-1):
76:    result = draw_command(tmp_path, first, many(40))
79:    assert draw_command(tmp_path, second, many(40)).returncode == 0
87:    assert draw_command(tmp_path, base, many(40)).returncode == 0
90:    results = [draw_command(tmp_path, out, many(40), "--rejections", rejections) for out in (first, second)]
106:def brackets(path):
107:    """Row: a second line of 100,000 opening square brackets, too deep for the JSON reader."""
119:    "the candidate file": lambda c, r, out: [brackets(c), "--seed", 7, "--candidates", c, "--out", out][1:],
120:    "the rejections file": lambda c, r, out: [brackets(r), "--seed", 7, "--candidates", c, "--rejections", r, "--out", out][1:],
125:    found, out = saved(tmp_path / "candidates.jsonl", many(40)), tmp_path / "out.jsonl"
126:    rejections = saved(tmp_path / "rejections.jsonl", [reject(many(40)[0])], "ftd-rejection/1")
coupled sites: .dev/eval-workspaces/exp-find-then-disprove/tests/test_prepare_cases_command.py refused_draw (it saves 40 candidate records before the row changes the file) and the two rows of TOO_DEEP
after:
76:    result = draw_command(tmp_path, first, many(40))
79:    assert draw_command(tmp_path, second, many(40)).returncode == 0
87:    assert draw_command(tmp_path, base, many(40)).returncode == 0
90:    results = [draw_command(tmp_path, out, many(40), "--rejections", rejections) for out in (first, second)]
106:def brackets(path):
107:    """Row: the file keeps its first line; its second line becomes 100,000 opening square brackets, too deep for the JSON reader."""
120:    "the candidate file": lambda c, r, out: [brackets(c), "--seed", 7, "--candidates", c, "--out", out][1:],
121:    "the rejections file": lambda c, r, out: [brackets(r), "--seed", 7, "--candidates", c, "--rejections", r, "--out", out][1:],
126:    found, out = saved(tmp_path / "candidates.jsonl", many(40)), tmp_path / "out.jsonl"
127:    rejections = saved(tmp_path / "rejections.jsonl", [reject(many(40)[0])], "ftd-rejection/1")
family: empty-path
defect form: an optional file argument is tested for truth, so an empty value counts as not given and the file is not read
command: grep -n -e 'if options\.' -e 'add_argument("--rejections"' -- .dev/eval-workspaces/exp-find-then-disprove/prepare_cases.py
before (the same search over the file of the reviewed tree r1-1):
39:    rejections = formats.read_records(options.rejections, "ftd-rejection/1") if options.rejections else []
59:    command.add_argument("--rejections")
coupled sites: .dev/eval-workspaces/exp-find-then-disprove/tests/test_prepare_cases_command.py DRAW_EXIT_2 (it gets a row with an empty --rejections value); no other option of prepare_cases.py is tested for truth
after:
40:    rejections = formats.read_records(options.rejections, "ftd-rejection/1") if options.rejections is not None else []
60:    command.add_argument("--rejections")
